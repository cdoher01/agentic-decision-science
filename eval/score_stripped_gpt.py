"""
score_format_stripped_v0.3_gpt.py — GPT-5 paired-sample format-stripping check
for Rubric v0.3 (Rule 3 / V1_PLAN.md §4.3-equivalent for the cross-lab rater).

DESIGN
------
Fork of score_format_stripped_v0.3.py (Claude paired-sample rater). Identical
paired-sample methodology — same stripping rules, same pair-building, same
adjacency-safe shuffle, same output schema — with two differences:

  1. Rater is OpenAI GPT-5 (or whatever `GPT_MODEL` is set to), not Claude.
  2. Output files are rater_gpt_v0.3_stripping.json and the matching report.

V1_PLAN.md §4.3 upgrades the paired-sample format-stripping pass from
"primary rater only" to "both raters." Running this on V1 gives us paired-
sample deltas from both Claude and GPT on the same stripped corpus, which is
a stronger defense against the v0.2 rater-drift confound than v0.3 re-pilot
shipped with.

To keep the stripping rules and pair-corpus IDs identical across raters,
this script imports strip_markdown, build_pair_corpus, generate_stripped,
discover_responses, and aggregate from score_format_stripped_v0.3.py. That
sibling is loaded via importlib because its filename has a dot in the stem.

Usage:
    export OPENAI_API_KEY=sk-...
    pip install openai
    python score_format_stripped_v0.3_gpt.py --dry-run
    python score_format_stripped_v0.3_gpt.py
    python score_format_stripped_v0.3_gpt.py --seed 7  # must match the Claude seed if comparing
    python score_format_stripped_v0.3_gpt.py --responses-dir responses_v1  # V1 corpus

Writes:
    responses_stripped/                              shared with the Claude pass
    responses_stripped_blinded/                      shared with the Claude pass
    rater_gpt_v0.3_stripping.json                    GPT paired scores + deltas
    rater_gpt_v0.3_stripping_report.md               pass/fail table per dimension
"""

from __future__ import annotations

import argparse
import importlib.util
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

# ---------------------------------------------------------------------------
# Sibling import: reuse stripping + pair-corpus machinery verbatim so the
# two raters see *identical* corpora. Do NOT re-implement strip_markdown
# or build_pair_corpus here — divergence would silently contaminate the
# cross-rater comparison.
# ---------------------------------------------------------------------------

_SCRIPT_DIR = Path(__file__).resolve().parent
_sibling = _SCRIPT_DIR / "score_format_stripped_v0.3.py"
_spec = importlib.util.spec_from_file_location("_score_strip_claude", _sibling)
_mod = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_mod)

discover_responses = _mod.discover_responses
generate_stripped = _mod.generate_stripped
build_pair_corpus = _mod.build_pair_corpus
aggregate = _mod.aggregate
DIMENSIONS = _mod.DIMENSIONS
RULE3_THRESHOLD = _mod.RULE3_THRESHOLD

# NOTE: STRIPPED_DIR and PAIR_BLIND_DIR are module-level globals on the sibling.
# When --responses-dir is used for V1, we override all three to V1-scoped
# paths so V1 runs do not overwrite v0.3 re-pilot strip/pair artifacts. See
# _set_corpus_dirs() below.

# The Claude primary rater also exposes the v0.3 rubric path and prompt-text
# loader; re-use those so we score against the same rubric file and the same
# prompt briefs the Claude cross-lab rater used.
_primary_path = _SCRIPT_DIR / "score_responses_v0.3.py"
_prim_spec = importlib.util.spec_from_file_location("_score_responses_v03", _primary_path)
_prim = importlib.util.module_from_spec(_prim_spec)
assert _prim_spec.loader is not None
_prim_spec.loader.exec_module(_prim)
RUBRIC_PATH = _prim.RUBRIC_PATH
load_prompt_text = _prim.load_prompt_text

DATA_DIR = _SCRIPT_DIR
OUTPUT_PATH = DATA_DIR / "rater_gpt_v0.3_stripping.json"
REPORT_PATH = DATA_DIR / "rater_gpt_v0.3_stripping_report.md"


# ---------------------------------------------------------------------------
# GPT rater system instructions — identical to score_with_gpt_v0.3.py so the
# cross-lab rater sees the same instrument in both the formatted-corpus pass
# and the paired-sample stripping pass.
# ---------------------------------------------------------------------------

RATER_INSTRUCTIONS = """You are a blinded rater scoring a Principal-band PM interview response under Rubric v0.3.

You will receive:
- The v0.3 rubric (full text).
- A brief description of the interview prompt.
- The blinded candidate response (you do NOT know whether it came from a baseline / chain-of-thought / workflow condition, nor whether this response retains or has had its markdown formatting removed — do not try to infer).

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


def _extract_json(text: str) -> dict:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"No JSON object found: {text[:200]}")
    return json.loads(text[start : end + 1])


def score_one(client, rater_model: str, rubric_body: str, pair_entry: dict) -> dict:
    prompt_id = pair_entry["prompt_id"]
    prompt_text = load_prompt_text(prompt_id)
    response_body = pair_entry["path"].read_text()

    system_content = f"{RATER_INSTRUCTIONS}\n\n---\n\n# RUBRIC v0.3\n\n{rubric_body}"
    user_content = (
        f"## Interview prompt\n\n{prompt_text}\n\n"
        f"## Candidate response (pair id: {pair_entry['pair_id']}, prompt: {prompt_id})\n\n"
        f"{response_body}\n\n---\n\nScore the candidate response. Return only the JSON object."
    )

    last_err: Exception | None = None
    for param_set in [
        {"temperature": 0, "response_format": {"type": "json_object"}},
        {"response_format": {"type": "json_object"}},
        {"temperature": 0},
        {},
    ]:
        try:
            t0 = time.time()
            completion = client.chat.completions.create(
                model=rater_model,
                messages=[
                    {"role": "system", "content": system_content},
                    {"role": "user", "content": user_content},
                ],
                **param_set,
            )
            elapsed = time.time() - t0
            raw_text = completion.choices[0].message.content
            try:
                scores = _extract_json(raw_text)
            except Exception as e:
                scores = {"error": str(e), "raw": raw_text}
            return {
                "pair_id": pair_entry["pair_id"],
                "prompt_id": prompt_id,
                "scores": scores,
                "rater_model": rater_model,
                "elapsed_s": round(elapsed, 2),
            }
        except Exception as e:
            last_err = e
            continue
    raise RuntimeError(f"All parameter sets failed. Last error: {last_err}")


# ---------------------------------------------------------------------------
# Report writer — reuses the Claude report template for consistency.
# ---------------------------------------------------------------------------


def write_report(agg: dict, rater_model: str) -> None:
    per_dim = agg["per_dim"]
    totals = agg["totals"]
    lines = [
        "# Format-stripping paired-sample report — Rubric v0.3 Rule 3 (GPT cross-lab)",
        "",
        f"**Rater model:** {rater_model}",
        f"**Paired pairs scored:** {totals['n_pairs_complete']}  "
        f"(incomplete: {totals['n_pairs_incomplete']})",
        f"**Flag threshold:** mean |Δ| > {totals['threshold']}",
        "",
        "## Per-dimension deltas (formatted − stripped)",
        "",
        "| Dim | n | mean Δ | mean \\|Δ\\| | Flag |",
        "|-----|--:|-------:|------------:|:-----|",
    ]
    for d in DIMENSIONS:
        r = per_dim[d]
        flag = "🚩 FAIL" if r["flagged"] else "pass"
        lines.append(
            f"| {d} | {r['n_pairs']} | {r['mean_delta']:+.2f} | "
            f"{r['mean_abs_delta']:.2f} | {flag} |"
        )

    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    any_flag = any(r["flagged"] for r in per_dim.values())
    if any_flag:
        flagged_dims = [d for d, r in per_dim.items() if r["flagged"]]
        lines.append(
            f"**Flagged dimensions (GPT rater):** {', '.join(flagged_dims)}. "
            "Per Rule 3, these dimensions must be reported with uncertainty bounds "
            "rather than point estimates in the V1 findings. Compare against the Claude "
            "paired-sample deltas — a dimension flagged by both raters is a structural "
            "issue; a dimension flagged by only one is rater-specific and should be "
            "reported as such."
        )
    else:
        lines.append(
            "**All dimensions clear under GPT rater.** Combined with the Claude "
            "paired-sample report, this means V1_PLAN.md Gate V1-C is cleared by both "
            "raters independently."
        )
    lines.append("")
    lines.append(f"See `{OUTPUT_PATH.name}` for per-pair scores and full deltas.")
    REPORT_PATH.write_text("\n".join(lines))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(
        description="v0.3 paired-sample format-stripping harness — GPT-5 cross-lab rater",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Strip, blind, print plan — no API calls",
    )
    parser.add_argument(
        "--rater-model",
        default=os.environ.get("GPT_MODEL", "gpt-5"),
        help="OpenAI rater model (default: $GPT_MODEL or gpt-5)",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Shuffle seed for pair ordering. Use the SAME seed the Claude stripping "
             "run used if you want the two raters to see identical pair sequences. "
             "(They don't have to — paired-sample deltas are per-source-file, not "
             "per-pair-id — but matching seeds makes the two reports directly "
             "line-up-able.)",
    )
    parser.add_argument(
        "--responses-dir",
        default=None,
        help="Directory of source responses to strip. Default: the sibling "
             "Claude harness's RESPONSES_DIR. For V1, pass --responses-dir responses_v1",
    )
    args = parser.parse_args()

    # Override the sibling's RESPONSES_DIR / STRIPPED_DIR / PAIR_BLIND_DIR so
    # a V1 run writes to V1-scoped directories instead of clobbering the
    # v0.3 re-pilot artifacts.
    global OUTPUT_PATH, REPORT_PATH
    if args.responses_dir:
        resp_name = args.responses_dir.rstrip("/")
        _mod.RESPONSES_DIR = DATA_DIR / resp_name
        _mod.STRIPPED_DIR = DATA_DIR / f"{resp_name}_stripped"
        _mod.PAIR_BLIND_DIR = DATA_DIR / f"{resp_name}_stripped_blinded"
        OUTPUT_PATH = DATA_DIR / f"rater_gpt_v0.3_stripping_{resp_name}.json"
        REPORT_PATH = DATA_DIR / f"rater_gpt_v0.3_stripping_{resp_name}_report.md"

    # The sibling's RESPONSE_FILE_PATTERN only matches P1-P9 filenames; V1
    # files are V1-P01 .. V1-P30, so broaden the regex when running V1.
    if args.responses_dir:
        _mod.RESPONSE_FILE_PATTERN = re.compile(
            r"^((?:V\d+-)?P\d{1,2})_"
            r"(baseline|chain_of_thought|workflow_rendered|workflow)\.(md|txt)$"
        )

    responses = discover_responses()
    if not responses:
        sys.exit(f"ERROR: no response files found in {_mod.RESPONSES_DIR}")
    print(f"Discovered {len(responses)} source responses in {_mod.RESPONSES_DIR.name}.")

    responses = generate_stripped(responses)
    print(f"Stripped → {_mod.STRIPPED_DIR}")

    pair_entries, mapping = build_pair_corpus(responses, seed=args.seed)
    print(f"Paired corpus ({len(pair_entries)} items) → {_mod.PAIR_BLIND_DIR}")

    if not RUBRIC_PATH.exists():
        sys.exit(f"ERROR: RUBRIC_v0.3.md not found at {RUBRIC_PATH}")
    rubric_body = RUBRIC_PATH.read_text()

    print(f"\nPlan: {len(pair_entries)} rating calls via {args.rater_model} (rubric v0.3)")

    if args.dry_run:
        for p in pair_entries:
            m = mapping[p["pair_id"]]
            print(f"  {p['pair_id']}  prompt={p['prompt_id']}  "
                  f"variant={m['variant']}  source={m['source_name']}")
        print("\n--dry-run: exiting without API calls.")
        return

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        sys.exit("ERROR: OPENAI_API_KEY not set.")
    # 120 s per-request cap — default is 600 s, which hangs the whole run
    # when the network drops. Failed calls show up as error entries and
    # the checkpoint survives.
    client = OpenAI(api_key=api_key, timeout=120.0)

    # Resume-from-checkpoint: if OUTPUT_PATH already exists, load its
    # results, keep the successfully-scored pair_ids, and skip them below.
    # Pair IDs are deterministic for a given --seed, so re-running with
    # the same seed lets us pick up exactly where we left off.
    done_ok = set()
    results = []
    if OUTPUT_PATH.exists():
        try:
            prior = json.loads(OUTPUT_PATH.read_text())
            for r in prior.get("results", []):
                # 'error' at top level OR inside 'scores' means retry.
                if "error" in r:
                    continue
                if isinstance(r.get("scores"), dict) and "error" in r["scores"]:
                    continue
                done_ok.add(r["pair_id"])
                results.append(r)
            print(f"Resuming: {len(done_ok)} pairs already scored in {OUTPUT_PATH.name}",
                  flush=True)
        except Exception as e:
            print(f"Could not load checkpoint ({e}); starting fresh", flush=True)
            done_ok = set()
            results = []

    def _checkpoint():
        agg_live = aggregate(results, mapping)
        OUTPUT_PATH.write_text(json.dumps(
            {
                "rater_model": args.rater_model,
                "rater_family": "openai",
                "rubric_version": "0.3",
                "rule": "Rule 3 (paired-sample format-stripping), cross-lab rater",
                "seed": args.seed,
                "responses_dir": str(_mod.RESPONSES_DIR.relative_to(DATA_DIR)),
                "mapping": mapping,
                "results": results,
                "aggregate": agg_live,
            },
            indent=2,
        ))

    for p in pair_entries:
        if p["pair_id"] in done_ok:
            continue
        m = mapping[p["pair_id"]]
        print(f"  scoring {p['pair_id']} ({p['prompt_id']}, {m['variant']})...",
              end=" ", flush=True)
        try:
            r = score_one(client, args.rater_model, rubric_body, p)
            if isinstance(r["scores"], dict) and "error" in r["scores"]:
                print(f"PARSE ERROR: {r['scores']['error'][:80]}")
            else:
                total = sum(int(r["scores"][d]) for d in DIMENSIONS
                            if d in r["scores"])
                print(f"total={total} ({r['elapsed_s']}s)")
            results.append(r)
        except Exception as e:
            print(f"API ERROR: {e}")
            results.append({"pair_id": p["pair_id"], "prompt_id": p["prompt_id"],
                            "error": str(e)})
        _checkpoint()
        time.sleep(0.3)

    agg = aggregate(results, mapping)
    write_report(agg, args.rater_model)

    print(f"\nRaw scores + deltas → {OUTPUT_PATH}")
    print(f"Report              → {REPORT_PATH}")
    print("\nPer-dimension mean |Δ| (GPT rater):")
    for d in DIMENSIONS:
        r = agg["per_dim"][d]
        flag = "🚩" if r["flagged"] else " "
        print(f"  {flag} {d}: {r['mean_abs_delta']:.2f}  "
              f"(signed Δ {r['mean_delta']:+.2f}, n={r['n_pairs']})")


if __name__ == "__main__":
    main()
