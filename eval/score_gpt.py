"""Cross-lab secondary rater for RUBRIC v0.3 pilot.

Forked from score_with_gpt.py (the v0.2 cross-lab rater). Differences:
- Loads RUBRIC_v0.3.md (not v0.2).
- Writes to rater_gpt_v0.3.json.
- System prompt replaces v0.2-era D5 phrasing ("named action + stopping
  condition") with v0.3's deliverable-type-agnostic "actionable without
  follow-up" anchor, and removes v0.2 references in the dimension
  descriptions.
- No references to v0.2 Rule 6 option-space analysis (removed in v0.3 —
  option-space is now a post-hoc response-set analysis per
  P2_option_space_analysis_protocol.md, not a rubric-scored dimension).

Reads the 15 blinded responses, sends each to an OpenAI model with the
v0.3 rubric, collects 5-dimension JSON scores, writes aggregate output.

    pip install openai
    export OPENAI_API_KEY=sk-...
    python score_with_gpt_v0.3.py         # uses GPT_MODEL env, defaults to gpt-5

The API key is read from OPENAI_API_KEY and is never written to disk.
"""

import json
import os
import re
import sys
import time
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("ERROR: 'openai' package not installed. Run: pip install openai", file=sys.stderr)
    sys.exit(1)

EVAL_DIR = Path(__file__).resolve().parent
BLINDED_DIR = EVAL_DIR / "responses_blinded"
RUBRIC_PATH = EVAL_DIR / "RUBRIC_v0.3.md"
PROMPTS_PATH = EVAL_DIR / "prompts.md"
V1_PROMPTS_PATH = EVAL_DIR / "V1_prompts_data.py"
OUTPUT_PATH = EVAL_DIR / "rater_gpt_v0.3.json"

MODEL = os.environ.get("GPT_MODEL", "gpt-5")

RATER_INSTRUCTIONS = """You are a blinded rater scoring a Principal-band PM interview response under Rubric v0.3.

You will receive:
- The v0.3 rubric (full text).
- A brief description of the interview prompt (P1-P5).
- The blinded candidate response (you do NOT know whether it came from a baseline / chain-of-thought / workflow condition — do not try to infer).

Score the response on five dimensions, each 0-3, per the v0.3 rubric:
- D1 Problem Framing
- D2 Structured Enumeration (Anti-recitation rule caps mechanical framework walk-throughs at 2)
- D3 Quantified Criteria (top band requires numeric weights/thresholds + consistent application across all enumerated options + sensitivity or dominance statement)
- D4 Trade-offs and Fragility (top band requires specific directional trade-off + population that loses + Cagan-risk coverage + fragility clause naming a condition under which the recommendation would flip, stop, or be paused)
- D5 Decision Specificity (top band requires: a named deliverable that is actionable without follow-up + stopping/reversal condition tied to a named metric or observation + fragility case on the final recommendation + traceability back to D1/D3. The FORM of the deliverable varies with the prompt — a metric commitment, a strategic choice, an investigation plan, or a shipped action — score against the universal "actionable without follow-up" test, not against a preconceived deliverable shape. Formatting is NEUTRAL — headings, bullets, bold do not add or subtract.)

Apply the v0.3 cross-cutting rules strictly:
- Downward tie-break between adjacent scores (applies with extra force to D3 and D5).
- Framework-mention neutrality — naming CIRCLES / AARM / AARRR / Cagan-4 / Keeney-Raiffa / workflow stage numbers does not raise any score.
- D2 anti-recitation cap at 2.
- Do not reward formatting on D5.

Return ONLY a JSON object with this exact schema:
{
  "D1": <int 0-3>,
  "D2": <int 0-3>,
  "D3": <int 0-3>,
  "D4": <int 0-3>,
  "D5": <int 0-3>,
  "D1_justification": "<one line, <=25 words>",
  "D2_justification": "<one line, <=25 words>",
  "D3_justification": "<one line, <=25 words>",
  "D4_justification": "<one line, <=25 words>",
  "D5_justification": "<one line, <=25 words>",
  "notes": "<brief, any rubric-level observation; can be empty>"
}
No prose outside the JSON. No markdown fences."""


def load_prompt_briefs(prompt_ids: list[str]) -> dict:
    """Extract the prompt text for each id. Supports both v0.3 (P1..P5) and
    V1 (V1-P01..V1-P30) — V1 prompts are loaded directly from
    V1_prompts_data.PROMPTS; v0.3 prompts are parsed from prompts.md."""
    briefs: dict[str, str] = {}

    if any(pid.startswith("V1-") for pid in prompt_ids):
        import importlib.util
        spec = importlib.util.spec_from_file_location("_v1_prompts_data", V1_PROMPTS_PATH)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for pid in prompt_ids:
            if pid.startswith("V1-") and pid in mod.PROMPTS:
                briefs[pid] = "> " + mod.PROMPTS[pid]["text"]

    text = PROMPTS_PATH.read_text() if PROMPTS_PATH.exists() else ""
    for pid in prompt_ids:
        if pid in briefs:
            continue
        m = re.search(
            rf"^## {pid} — .+?\n(.+?)(?=^## P[1-5] —|^## Coverage Matrix)",
            text,
            re.M | re.S,
        )
        if m:
            section = m.group(0)
            pm = re.search(r"\*\*Prompt:\*\*\s*\n\n?(>.*?)(?=\n\n\*\*)", section, re.S)
            briefs[pid] = pm.group(1).strip() if pm else ""
    return briefs


def extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"No JSON object found in response: {text[:200]}")
    return json.loads(text[start : end + 1])


def score_response(client, rubric: str, prompt_brief: str, response_body: str, file_name: str) -> dict:
    user_content = (
        f"## Interview prompt\n\n{prompt_brief}\n\n"
        f"## Candidate response (file: {file_name})\n\n{response_body}\n\n"
        "---\n\nScore the candidate response against the rubric above. Return only the JSON object."
    )
    system_content = f"{RATER_INSTRUCTIONS}\n\n---\n\n# RUBRIC v0.3\n\n{rubric}"

    last_err = None
    for param_set in [
        {"temperature": 0, "response_format": {"type": "json_object"}},
        {"response_format": {"type": "json_object"}},
        {"temperature": 0},
        {},
    ]:
        try:
            completion = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system_content},
                    {"role": "user", "content": user_content},
                ],
                **param_set,
            )
            return extract_json(completion.choices[0].message.content)
        except Exception as e:
            last_err = e
            continue
    raise RuntimeError(f"All parameter combinations failed. Last error: {last_err}")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="v0.3 cross-lab (GPT) rater harness")
    parser.add_argument("--blinded-dir", default=None,
                        help="Source blinded-responses directory (default: responses_blinded). "
                             "For V1, pass --blinded-dir responses_v1_blinded — outputs are "
                             "namespaced so V1 will not clobber v0.3 re-pilot artifacts.")
    args = parser.parse_args()

    global BLINDED_DIR, OUTPUT_PATH
    if args.blinded_dir:
        resp_name = args.blinded_dir.rstrip("/")
        BLINDED_DIR = EVAL_DIR / resp_name
        # Derive the underlying responses-dir name (strip "_blinded" suffix)
        # to build a neatly namespaced output file.
        tag = resp_name.removesuffix("_blinded")
        OUTPUT_PATH = EVAL_DIR / f"rater_gpt_v0.3_{tag}.json"

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("ERROR: OPENAI_API_KEY env var not set", file=sys.stderr)
        sys.exit(1)

    # Per-request timeout defaults to 10 min in the OpenAI SDK — far too
    # long when the network drops. A 120 s cap fails fast so the
    # per-response retry + checkpoint logic can make progress.
    client = OpenAI(api_key=api_key, timeout=120.0)

    rubric = RUBRIC_PATH.read_text()

    # Discover all blinded files first so we know which prompt ids to brief.
    # V1 filename form: R###_V1-P##.md;  v0.3 form: R##_P#.md
    files = sorted(BLINDED_DIR.glob("R*_*.md"))
    pid_pat = re.compile(r"R\d+_((?:V\d+-)?P\d{1,2})\.md")
    prompt_ids_in_corpus = sorted({
        pid_pat.match(f.name).group(1) for f in files if pid_pat.match(f.name)
    })
    briefs = load_prompt_briefs(prompt_ids_in_corpus)
    missing = [pid for pid in prompt_ids_in_corpus if pid not in briefs]
    assert not missing, f"missing prompt briefs: {missing}"

    # Expected count depends on run config:
    #   v0.3 re-pilot: 15 (5 prompts × 3 conditions) or 20 (+workflow_rendered)
    #   V1:            90 (30 × 3) or 120 (30 × 4 with workflow_rendered)
    acceptable = (15, 20, 90, 120)
    assert len(files) in acceptable, (
        f"expected one of {acceptable} blinded responses, found {len(files)}"
    )

    # Resume-from-checkpoint: if OUTPUT_PATH already exists, load it and
    # skip files whose score was successfully captured on a prior run.
    # "Successful" = no 'error' key. Previously-failed entries are rescored.
    if OUTPUT_PATH.exists():
        try:
            results = json.loads(OUTPUT_PATH.read_text())
            done_ok = {s["file"] for s in results.get("scores", []) if "error" not in s}
            print(f"Resuming: {len(done_ok)} responses already scored in {OUTPUT_PATH.name}", flush=True)
            # Drop any stale error entries so they get retried.
            results["scores"] = [s for s in results["scores"] if "error" not in s]
        except Exception as e:
            print(f"Could not load checkpoint ({e}); starting fresh", flush=True)
            results = None
            done_ok = set()
    else:
        results = None
        done_ok = set()

    if results is None:
        results = {
            "rater": MODEL,
            "rater_family": "openai",
            "rubric_version": "0.3",
            "date": time.strftime("%Y-%m-%d"),
            "blinded": True,
            "notes": "Cross-lab secondary rater under v0.3. Same blinded response corpus as Claude primary rater.",
            "scores": [],
        }

    for f in files:
        if f.name in done_ok:
            continue  # already scored in a prior run
        m = pid_pat.match(f.name)
        pid = m.group(1)
        body = f.read_text()
        wc = len(body.split())
        print(f"Scoring {f.name} (prompt {pid}, {wc} words)...", flush=True)
        try:
            raw = score_response(client, rubric, briefs[pid], body, f.name)
            total = sum(int(raw[f"D{i}"]) for i in range(1, 6))
            entry = {
                "file": f.name,
                "prompt_id": pid,
                "word_count": wc,
                "D1": int(raw["D1"]),
                "D2": int(raw["D2"]),
                "D3": int(raw["D3"]),
                "D4": int(raw["D4"]),
                "D5": int(raw["D5"]),
                "total": total,
                "D1_justification": raw.get("D1_justification", ""),
                "D2_justification": raw.get("D2_justification", ""),
                "D3_justification": raw.get("D3_justification", ""),
                "D4_justification": raw.get("D4_justification", ""),
                "D5_justification": raw.get("D5_justification", ""),
                "notes": raw.get("notes", ""),
            }
            print(f"  total={total}  D1={entry['D1']} D2={entry['D2']} D3={entry['D3']} D4={entry['D4']} D5={entry['D5']}", flush=True)
        except Exception as e:
            print(f"  ERROR: {e}", flush=True)
            entry = {"file": f.name, "prompt_id": pid, "word_count": wc, "error": str(e)}
        results["scores"].append(entry)
        # Checkpoint after every response — durable against Ctrl+C or crashes.
        OUTPUT_PATH.write_text(json.dumps(results, indent=2))
        time.sleep(0.3)

    print(f"\nWrote {OUTPUT_PATH}", flush=True)

    errs = [s for s in results["scores"] if "error" in s]
    ok = [s for s in results["scores"] if "error" not in s]
    if errs:
        print(f"\n{len(errs)} errors — rerun or inspect:")
        for e in errs:
            print(f"  {e['file']}: {e['error']}")
    if ok:
        totals_by_prompt = {}
        for s in ok:
            totals_by_prompt.setdefault(s["prompt_id"], []).append(s["total"])
        print("\nTotals by prompt:")
        for pid in sorted(totals_by_prompt):
            vals = totals_by_prompt[pid]
            print(f"  {pid}: {vals}  (mean {sum(vals)/len(vals):.2f})")


if __name__ == "__main__":
    main()
