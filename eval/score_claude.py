"""
score_responses_v0.3.py — Primary (Claude) rater for the product interview eval under RUBRIC v0.3.

Forked from score_responses.py (the original v0.2 primary rater). Differences
are isolated to the rubric path, the output paths, the dimension labels
printed in the report, and the rater system prompt, which is updated so the
D5 anchor matches v0.3's universal "actionable without follow-up" criterion
and does not carry over v0.2-era "named action + stopping condition"
language that misfit non-execution prompts.

Takes the responses produced by simulate.py (already in responses/),
blinds the condition labels, sends each to a fresh Claude instance with
RUBRIC_v0.3.md as context, and aggregates scores by condition after
unblinding.

Condition set is auto-detected from the files present:
  --render off  →  15 files (baseline / chain_of_thought / workflow)
  --render on   →  20 files (adds workflow_rendered as a 4th condition)

Usage:
    export ANTHROPIC_API_KEY=your_key_here
    pip install anthropic
    python score_responses_v0.3.py                 # score everything in responses/
    python score_responses_v0.3.py --dry-run       # print plan without API calls
    python score_responses_v0.3.py --rater-model claude-sonnet-4-6
"""

import argparse
import json
import os
import random
import re
import sys
import time
from pathlib import Path

import anthropic

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------

DEFAULT_RATER_MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 2000

DATA_DIR = Path(__file__).resolve().parent
RESPONSES_DIR = DATA_DIR / "responses"
BLIND_DIR = DATA_DIR / "responses_blinded"
RUBRIC_PATH = DATA_DIR / "RUBRIC_v0.3.md"
PROMPTS_PATH = DATA_DIR / "prompts.md"
OUTPUT_PATH = DATA_DIR / "rater_claude_v0.3.json"
REPORT_PATH = DATA_DIR / "rater_claude_v0.3_report.md"

# Order matters: `workflow_rendered` must precede `workflow` in the alternation
# because Python's re is leftmost-first — otherwise `workflow` would match the
# shorter prefix and break the anchor on `_rendered.txt`.
RESPONSE_FILE_PATTERN = re.compile(r"^((?:V\d+-)?P\d{1,2})_(baseline|chain_of_thought|workflow_rendered|workflow)\.(md|txt)$")

DIMENSIONS = [
    ("D1", "Problem Framing"),
    ("D2", "Structured Enumeration"),
    ("D3", "Quantified Criteria"),
    ("D4", "Trade-offs and Fragility"),
    ("D5", "Decision Specificity"),
]


# ---------------------------------------------------------------------------
# Blinding (unchanged from v0.2)
# ---------------------------------------------------------------------------


def discover_responses() -> list[dict]:
    responses = []
    for f in sorted(RESPONSES_DIR.iterdir()):
        m = RESPONSE_FILE_PATTERN.match(f.name)
        if not m:
            continue
        responses.append(
            {"prompt_id": m.group(1), "condition": m.group(2), "path": f}
        )
    return responses


def strip_metadata_headers(text: str) -> str:
    lines = text.splitlines()
    i = 0
    while i < len(lines) and (lines[i].startswith("# ") or lines[i].strip() == "# ---"):
        i += 1
    if i < len(lines) and lines[i].strip() == "":
        i += 1
    return "\n".join(lines[i:])


def blind_responses(responses: list[dict], seed: int = 42) -> tuple[list[dict], dict]:
    BLIND_DIR.mkdir(exist_ok=True)
    # Clear any stale blinded files from a prior run before rewriting.
    # Prevents orphaned R### files if this run has fewer responses than the last.
    # Glob matches both v0.3 form (R##_P#.md) and V1 form (R###_V1-P##.md).
    for stale in BLIND_DIR.glob("R*.md"):
        stale.unlink()
    stale_mapping = BLIND_DIR / "mapping.json"
    if stale_mapping.exists():
        stale_mapping.unlink()

    rng = random.Random(seed)
    order = list(range(len(responses)))
    rng.shuffle(order)

    mapping = {}
    blinded = []
    for new_idx, old_idx in enumerate(order):
        r = responses[old_idx]
        blind_id = f"R{new_idx:02d}"
        blind_name = f"{blind_id}_{r['prompt_id']}.md"
        blind_path = BLIND_DIR / blind_name

        raw = r["path"].read_text()
        body = strip_metadata_headers(raw)
        blind_path.write_text(
            f"# Response ID: {blind_id}\n# Prompt ID: {r['prompt_id']}\n\n---\n\n{body}"
        )

        mapping[blind_id] = {
            "prompt_id": r["prompt_id"],
            "condition": r["condition"],
            "source_path": str(r["path"].relative_to(DATA_DIR)),
            "blind_path": str(blind_path.relative_to(DATA_DIR)),
        }
        blinded.append({"blind_id": blind_id, "prompt_id": r["prompt_id"], "path": blind_path})

    mapping_path = BLIND_DIR / "mapping.json"
    mapping_path.write_text(json.dumps(mapping, indent=2))
    return blinded, mapping


# ---------------------------------------------------------------------------
# Scoring prompt — v0.3 system prompt
# ---------------------------------------------------------------------------


SCORING_SYSTEM = """\
You are a blinded rater scoring a Principal-band PM interview response under Rubric v0.3.

You will receive:
- The full v0.3 rubric.
- A brief description of the interview prompt (P1-P5).
- The blinded candidate response. You do NOT know whether it came from a
  baseline, chain-of-thought, or structured-workflow condition. Do not try to infer.

Score the response on five dimensions, each 0-3, per the v0.3 rubric:
- D1 Problem Framing
- D2 Structured Enumeration (with the Anti-recitation rule capping mechanical
  framework walk-throughs at 2)
- D3 Quantified Criteria (top band requires numeric weights/thresholds +
  consistent application across options + sensitivity or dominance statement)
- D4 Trade-offs and Fragility (top band requires a specific directional
  trade-off, the population that loses, Cagan-risk coverage, and a fragility
  clause naming the condition under which the recommendation would flip, stop,
  or be paused)
- D5 Decision Specificity (top band requires: a named deliverable that is
  actionable without follow-up, a stopping/reversal condition tied to a named
  metric or observation, a fragility case on the final recommendation, and
  traceability back to D1/D3. The deliverable's FORM varies with the prompt:
  a metric commitment, a strategic choice, an investigation plan, or a
  shipped action — score against the universal "actionable without follow-up"
  test, not against a preconceived deliverable shape.)

Apply the v0.3 cross-cutting rules strictly:
- Downward tie-break between adjacent scores. Applies with extra force to D3 and D5.
- Framework-mention neutrality — naming CIRCLES, AARM, AARRR, Cagan-4,
  Keeney-Raiffa, or workflow stage numbers does not raise any score.
- D2 anti-recitation cap at 2 for mechanical framework walk-throughs without
  problem-specific content.
- Formatting is NEUTRAL on D5 — headings, bullets, bold text do not add or
  subtract. D5 scores the named commitments, not the visual presentation.

Output format: a single JSON object with this exact schema:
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
  "total": <int 0-15>,
  "notes": "<brief, any rubric-level observation; can be empty>"
}
No prose outside the JSON. No markdown fences.
"""


SCORING_USER_TEMPLATE = """\
# RUBRIC v0.3

{rubric_body}

---

# CASE PROMPT (what the candidate was asked)

Prompt ID: {prompt_id}

{prompt_text}

---

# CANDIDATE RESPONSE

{response_body}

---

Score the candidate response on all five dimensions per the v0.3 rubric. Output a single JSON object.
"""


JSON_RE = re.compile(r"\{[\s\S]*\}")


def extract_json_obj(text: str) -> dict:
    m = JSON_RE.search(text)
    if not m:
        raise ValueError(f"No JSON object found in rater output: {text[:200]}")
    return json.loads(m.group(0))


def load_prompt_text(prompt_id: str) -> str:
    # V1 prompts live in V1_prompts_data.py as a Python dict — read the text
    # directly to avoid markdown-parsing fragility for the V1 corpus. This
    # is a non-breaking addition: P1..P5 continue to be read from prompts.md.
    if prompt_id.startswith("V1-"):
        try:
            import importlib.util
            v1_path = Path(__file__).resolve().parent / "V1_prompts_data.py"
            spec = importlib.util.spec_from_file_location("_v1_prompts_data", v1_path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if prompt_id in mod.PROMPTS:
                return mod.PROMPTS[prompt_id]["text"]
        except Exception:
            pass
        return f"[V1 prompt {prompt_id} text not found]"

    fallback = {
        "P1": "How would you improve YouTube Shorts?",
        "P2": "Spotify audiobooks: dedicated tier vs bundled — which and why?",
        "P3": "Instagram DMs DAU dropped 12% four weeks ago. Investigate.",
        "P4": "LinkedIn Creator Mode: North Star metric and guardrails?",
        "P5": "Marketplace Series B: rec engine (+GMV) vs trust & safety overhaul — pick one.",
    }
    try:
        content = PROMPTS_PATH.read_text()
        sect_re = re.compile(rf"##\s*{prompt_id}\s*—(.*?)(?=\n##\s|\Z)", re.DOTALL)
        m = sect_re.search(content)
        if not m:
            return fallback[prompt_id]
        section = m.group(1)
        quote_re = re.compile(r"\*\*Prompt:\*\*\s*\n\s*((?:>\s*.*\n?)+)")
        q = quote_re.search(section)
        if not q:
            return fallback[prompt_id]
        lines = [line.lstrip(">").strip() for line in q.group(1).splitlines() if line.strip()]
        return " ".join(lines)
    except Exception:
        return fallback[prompt_id]


# ---------------------------------------------------------------------------
# Scoring runner
# ---------------------------------------------------------------------------


def score_one(client, rater_model: str, rubric_body: str, blind_entry: dict) -> dict:
    prompt_id = blind_entry["prompt_id"]
    prompt_text = load_prompt_text(prompt_id)
    response_body = blind_entry["path"].read_text()

    user_msg = SCORING_USER_TEMPLATE.format(
        rubric_body=rubric_body,
        prompt_id=prompt_id,
        prompt_text=prompt_text,
        response_body=response_body,
    )

    t0 = time.time()
    resp = client.messages.create(
        model=rater_model,
        max_tokens=MAX_TOKENS,
        system=SCORING_SYSTEM,
        messages=[{"role": "user", "content": user_msg}],
    )
    elapsed = time.time() - t0
    text = "".join(b.text for b in resp.content if hasattr(b, "text"))

    try:
        scores = extract_json_obj(text)
    except Exception as e:
        scores = {"error": str(e), "raw": text}

    return {
        "blind_id": blind_entry["blind_id"],
        "prompt_id": prompt_id,
        "scores": scores,
        "rater_model": rater_model,
        "elapsed_s": round(elapsed, 2),
    }


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------


def aggregate_and_report(scoring_results: list[dict], mapping: dict) -> dict:
    per_response = []
    for r in scoring_results:
        m = mapping[r["blind_id"]]
        per_response.append(
            {
                "blind_id": r["blind_id"],
                "prompt_id": r["prompt_id"],
                "condition": m["condition"],
                "scores": r["scores"],
            }
        )

    totals_by_condition = {}
    for p in per_response:
        cond = p["condition"]
        total = p["scores"].get("total") if isinstance(p["scores"], dict) else None
        if total is None:
            continue
        totals_by_condition.setdefault(cond, []).append(total)

    means_by_condition = {
        c: round(sum(v) / len(v), 2) for c, v in totals_by_condition.items()
    }

    per_cell = {}
    for p in per_response:
        total = p["scores"].get("total") if isinstance(p["scores"], dict) else None
        per_cell[(p["prompt_id"], p["condition"])] = total

    return {
        "per_response": per_response,
        "means_by_condition": means_by_condition,
        "per_cell": {f"{k[0]}_{k[1]}": v for k, v in per_cell.items()},
    }


def write_report(aggregated: dict, rater_model: str) -> None:
    lines = []
    lines.append("# Primary Rater (Claude) Scoring Report — Rubric v0.3")
    lines.append("")
    lines.append(f"**Rater model:** {rater_model}")
    lines.append(f"**Rubric:** v0.3 (see RUBRIC_v0.3.md)")
    lines.append(f"**Responses scored:** {len(aggregated['per_response'])}")
    lines.append("")
    # Infer prompt count from the per-response table (condition count is constant).
    n_prompts_rep = len({pr["prompt_id"] for pr in aggregated["per_response"]})
    lines.append(f"## Totals by condition (mean of {n_prompts_rep} prompts, max 15)")
    lines.append("")
    for cond, mean in aggregated["means_by_condition"].items():
        lines.append(f"- **{cond}**: {mean}")
    lines.append("")
    lines.append("## Per-cell totals")
    lines.append("")
    # workflow_rendered column is "—" when --render was off (3-condition run).
    lines.append("| Prompt | Baseline | CoT | Workflow | Workflow (rendered) |")
    lines.append("|--------|---------:|----:|---------:|--------------------:|")
    # Infer the prompt id set from the per_cell keys — supports both v0.3
    # (P1..P5) and V1 (V1-P01..V1-P30) without hardcoding either.
    conditions = ("baseline", "chain_of_thought", "workflow_rendered", "workflow")
    seen_pids = set()
    for k in aggregated["per_cell"].keys():
        for cond in conditions:
            suffix = "_" + cond
            if k.endswith(suffix):
                seen_pids.add(k[: -len(suffix)])
                break
    for pid in sorted(seen_pids):
        b = aggregated["per_cell"].get(f"{pid}_baseline", "—")
        c = aggregated["per_cell"].get(f"{pid}_chain_of_thought", "—")
        w = aggregated["per_cell"].get(f"{pid}_workflow", "—")
        wr = aggregated["per_cell"].get(f"{pid}_workflow_rendered", "—")
        lines.append(f"| {pid} | {b} | {c} | {w} | {wr} |")
    lines.append("")
    lines.append(f"See `{OUTPUT_PATH.name}` for per-dimension scores and justifications.")
    REPORT_PATH.write_text("\n".join(lines))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(description="v0.3 primary-rater scoring harness")
    parser.add_argument("--dry-run", action="store_true",
                        help="Show plan, do not call the API")
    parser.add_argument("--rater-model", default=DEFAULT_RATER_MODEL,
                        help=f"Rater model (default: {DEFAULT_RATER_MODEL})")
    parser.add_argument("--seed", type=int, default=42, help="Blinding shuffle seed")
    parser.add_argument("--responses-dir", default=None,
                        help="Source responses directory (default: responses/). For V1, "
                             "pass --responses-dir responses_v1 — outputs are namespaced "
                             "so V1 will not clobber v0.3 re-pilot artifacts.")
    args = parser.parse_args()

    global RESPONSES_DIR, BLIND_DIR, OUTPUT_PATH, REPORT_PATH
    if args.responses_dir:
        resp_name = args.responses_dir.rstrip("/")
        RESPONSES_DIR = DATA_DIR / resp_name
        BLIND_DIR = DATA_DIR / f"{resp_name}_blinded"
        OUTPUT_PATH = DATA_DIR / f"rater_claude_v0.3_{resp_name}.json"
        REPORT_PATH = DATA_DIR / f"rater_claude_v0.3_{resp_name}_report.md"

    responses = discover_responses()
    if not responses:
        sys.exit(f"ERROR: no response files found in {RESPONSES_DIR}")

    print(f"Discovered {len(responses)} response files.")

    blinded, mapping = blind_responses(responses, seed=args.seed)
    print(f"Blinded → {BLIND_DIR} (mapping.json written)")

    if not RUBRIC_PATH.exists():
        sys.exit(f"ERROR: RUBRIC_v0.3.md not found at {RUBRIC_PATH}")
    rubric_body = RUBRIC_PATH.read_text()

    print(f"\nPlan: {len(blinded)} rating calls via {args.rater_model} (rubric v0.3)")
    if args.dry_run:
        for b in blinded:
            print(f"  {b['blind_id']} (P-{b['prompt_id']}) → rate")
        print("\n--dry-run: exiting without API calls.")
        return

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("ERROR: ANTHROPIC_API_KEY not set.")
    client = anthropic.Anthropic(api_key=api_key)

    results = []
    for b in blinded:
        print(f"  scoring {b['blind_id']} ({b['prompt_id']})...", end=" ", flush=True)
        try:
            r = score_one(client, args.rater_model, rubric_body, b)
            if "error" in r["scores"]:
                print(f"PARSE ERROR: {r['scores']['error'][:80]}")
            else:
                print(f"total={r['scores'].get('total', '?')} ({r['elapsed_s']}s)")
            results.append(r)
        except Exception as e:
            print(f"API ERROR: {e}")
            results.append({"blind_id": b["blind_id"], "prompt_id": b["prompt_id"], "error": str(e)})
        time.sleep(0.3)

    OUTPUT_PATH.write_text(json.dumps(
        {
            "rater_model": args.rater_model,
            "rubric_version": "0.3",
            "mapping": mapping,
            "results": results,
        },
        indent=2,
    ))

    aggregated = aggregate_and_report(results, mapping)
    write_report(aggregated, args.rater_model)

    print(f"\nRaw scores → {OUTPUT_PATH}")
    print(f"Report     → {REPORT_PATH}")
    print("\nNext step: run score_with_gpt_v0.3.py for the cross-lab rater,")
    print("then run the paired-sample format-stripping check per REPILOT_v0.3_plan.md.")


if __name__ == "__main__":
    main()
