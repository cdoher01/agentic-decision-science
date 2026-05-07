"""
score_format_stripped_v0.3.py — Paired-sample format-stripping check
for Rubric v0.3 (Rule 3 / REPILOT_v0.3_plan.md Gates B and C).

DESIGN
------
For each of the N responses in responses/, produces a stripped version
(markdown → plain prose while preserving every content word), then scores
BOTH the formatted and stripped versions with the same Claude rater in a
single session. The combined 2N call sequence is randomized so formatted
and stripped versions of the same response are never adjacent — this is
the v0.2 → v0.3 methodology upgrade that eliminates rater-drift confound
from the ablation.

Outputs per-dimension mean Δ and mean |Δ| under stripping. Rule 3 flag
threshold: any dimension with mean |Δ| > 0.3 is flagged as formatting-
contaminated and must be reported with uncertainty bounds, not as a
point estimate.

The rater system prompt and user template are imported verbatim from
score_responses_v0.3.py so the instrument is identical to the primary
rater pass — the ONLY variable is whether the response is formatted or
stripped.

Usage:
    export ANTHROPIC_API_KEY=your_key_here
    python score_format_stripped_v0.3.py --dry-run
    python score_format_stripped_v0.3.py
    python score_format_stripped_v0.3.py --seed 7

Writes:
    responses_stripped/                          markdown-stripped copies
    responses_stripped_blinded/                  blinded pair corpus (fresh IDs)
    rater_claude_v0.3_stripping.json             raw paired scores + deltas
    rater_claude_v0.3_stripping_report.md        pass/fail table per dimension
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import random
import re
import sys
import time
from pathlib import Path

import anthropic

# The primary rater's filename has a dot in the stem (score_responses_v0.3.py)
# which is not a valid Python module name for `import`. Load it via importlib
# under a synthetic name so we can reuse its system prompt verbatim — the
# instrument has to be identical for the paired comparison to be clean.
_SCRIPT_DIR = Path(__file__).resolve().parent
_primary_path = _SCRIPT_DIR / "score_responses_v0.3.py"
_spec = importlib.util.spec_from_file_location("_score_responses_v03", _primary_path)
_primary = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_primary)

SCORING_SYSTEM = _primary.SCORING_SYSTEM
SCORING_USER_TEMPLATE = _primary.SCORING_USER_TEMPLATE
extract_json_obj = _primary.extract_json_obj
load_prompt_text = _primary.load_prompt_text
strip_metadata_headers = _primary.strip_metadata_headers
DEFAULT_RATER_MODEL = _primary.DEFAULT_RATER_MODEL
MAX_TOKENS = _primary.MAX_TOKENS
RUBRIC_PATH = _primary.RUBRIC_PATH
RESPONSES_DIR = _primary.RESPONSES_DIR


DATA_DIR = Path(__file__).resolve().parent
STRIPPED_DIR = DATA_DIR / "responses_stripped"
PAIR_BLIND_DIR = DATA_DIR / "responses_stripped_blinded"
OUTPUT_PATH = DATA_DIR / "rater_claude_v0.3_stripping.json"
REPORT_PATH = DATA_DIR / "rater_claude_v0.3_stripping_report.md"

RESPONSE_FILE_PATTERN = re.compile(
    r"^((?:V\d+-)?P\d{1,2})_(baseline|chain_of_thought|workflow_rendered|workflow)\.(md|txt)$"
)

DIMENSIONS = ["D1", "D2", "D3", "D4", "D5"]
RULE3_THRESHOLD = 0.3


# ---------------------------------------------------------------------------
# Markdown stripping
# ---------------------------------------------------------------------------


_BOLD_ITALIC_RE = re.compile(r"(\*{1,3}|_{1,3})(.+?)\1")
_INLINE_CODE_RE = re.compile(r"`([^`]+)`")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_HEADER_RE = re.compile(r"^\s{0,3}#{1,6}\s+")
_BLOCKQUOTE_RE = re.compile(r"^\s*>\s?")
_BULLET_RE = re.compile(r"^\s*([-*+])\s+")
_NUMBERED_RE = re.compile(r"^\s*\d+\.\s+")
_HRULE_RE = re.compile(r"^\s*(?:-{3,}|\*{3,}|_{3,})\s*$")
_FENCE_RE = re.compile(r"^\s*```")
_TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")


def strip_markdown(text: str) -> str:
    """Strip markdown formatting (headings, bullets, bold, italic, tables,
    blockquotes, horizontal rules, code fences, link wrappers) while
    preserving every content word. Whitespace is normalized.

    This is a structural strip, not a paraphrase — the rater should see
    exactly the same words in the same order, just without visual
    scaffolding.
    """
    out_lines = []
    in_code_fence = False
    prev_blank = False
    for raw in text.splitlines():
        # Code fence toggle — drop the fence lines, keep their contents.
        if _FENCE_RE.match(raw):
            in_code_fence = not in_code_fence
            continue

        line = raw

        # Drop horizontal rules and table separator rows entirely.
        if _HRULE_RE.match(line) or _TABLE_SEP_RE.match(line):
            continue

        # Strip leading markdown line-level markers.
        line = _HEADER_RE.sub("", line)
        line = _BLOCKQUOTE_RE.sub("", line)
        line = _BULLET_RE.sub("", line)
        line = _NUMBERED_RE.sub("", line)

        # Tables: drop cell-boundary pipes but keep cell contents as
        # space-separated text on the same line. Leading/trailing pipes
        # are removed; interior pipes become a space.
        if "|" in line and not in_code_fence:
            # Only treat as a table row if the line has multiple pipes —
            # single-pipe prose like "A | B options" is a judgment call,
            # but multi-pipe is almost always a markdown table.
            if line.count("|") >= 2:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                line = "  ".join(c for c in cells if c)

        # Strip inline markers (bold, italic, inline code, links).
        line = _LINK_RE.sub(r"\1", line)
        line = _INLINE_CODE_RE.sub(r"\1", line)
        # Bold/italic may be nested; iterate until stable.
        prev = None
        while prev != line:
            prev = line
            line = _BOLD_ITALIC_RE.sub(r"\2", line)

        line = line.rstrip()

        # Collapse runs of blank lines.
        if not line.strip():
            if prev_blank:
                continue
            prev_blank = True
            out_lines.append("")
        else:
            prev_blank = False
            out_lines.append(line)

    # Trim leading/trailing blank lines.
    while out_lines and not out_lines[0].strip():
        out_lines.pop(0)
    while out_lines and not out_lines[-1].strip():
        out_lines.pop()

    return "\n".join(out_lines) + "\n"


# ---------------------------------------------------------------------------
# Corpus discovery and stripped generation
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


def generate_stripped(responses: list[dict]) -> list[dict]:
    """For each response, produce a stripped twin in responses_stripped/.
    Returns the same list with a 'stripped_path' key added per entry.
    """
    STRIPPED_DIR.mkdir(exist_ok=True)
    # Globs match both v0.3 form (P#_*.{txt,md}) and V1 form (V1-P##_*.{txt,md}).
    for stale in list(STRIPPED_DIR.glob("P*_*.txt")) + list(STRIPPED_DIR.glob("V*-P*_*.txt")):
        stale.unlink()
    for stale in list(STRIPPED_DIR.glob("P*_*.md")) + list(STRIPPED_DIR.glob("V*-P*_*.md")):
        stale.unlink()

    for r in responses:
        raw = r["path"].read_text()
        body = strip_metadata_headers(raw)
        stripped = strip_markdown(body)
        out_path = STRIPPED_DIR / r["path"].name
        out_path.write_text(stripped)
        r["stripped_path"] = out_path
    return responses


# ---------------------------------------------------------------------------
# Paired-sample blinding
# ---------------------------------------------------------------------------


def build_pair_corpus(responses: list[dict], seed: int = 42) -> tuple[list[dict], dict]:
    """Build the combined 2N-item corpus with fresh blinded IDs and a
    randomized order that guarantees the formatted and stripped copies
    of the same source response are never adjacent.
    """
    PAIR_BLIND_DIR.mkdir(exist_ok=True)
    # Glob matches both v0.3 form (C##_P#.md) and V1 form (C###_V1-P##.md).
    for stale in PAIR_BLIND_DIR.glob("C*.md"):
        stale.unlink()
    stale_map = PAIR_BLIND_DIR / "mapping.json"
    if stale_map.exists():
        stale_map.unlink()

    # Assemble 2N items, each tagged with variant ∈ {formatted, stripped}.
    items = []
    for r in responses:
        items.append(
            {
                "variant": "formatted",
                "source_name": r["path"].name,
                "prompt_id": r["prompt_id"],
                "condition": r["condition"],
                "source_path": str(r["path"].relative_to(DATA_DIR)),
            }
        )
        items.append(
            {
                "variant": "stripped",
                "source_name": r["path"].name,
                "prompt_id": r["prompt_id"],
                "condition": r["condition"],
                "source_path": str(r["stripped_path"].relative_to(DATA_DIR)),
            }
        )

    rng = random.Random(seed)

    # Shuffle with adjacency constraint: never place formatted + stripped
    # of the same source back-to-back. Retry until satisfied.
    for attempt in range(50):
        order = list(range(len(items)))
        rng.shuffle(order)
        ok = True
        for i in range(1, len(order)):
            a = items[order[i - 1]]
            b = items[order[i]]
            if a["source_name"] == b["source_name"]:
                ok = False
                break
        if ok:
            break
    else:
        sys.exit("ERROR: could not find an adjacency-safe shuffle in 50 tries")

    mapping = {}
    pair_entries = []
    for new_idx, old_idx in enumerate(order):
        it = items[old_idx]
        pair_id = f"C{new_idx:02d}"
        pair_name = f"{pair_id}_{it['prompt_id']}.md"
        pair_path = PAIR_BLIND_DIR / pair_name

        source_path = DATA_DIR / it["source_path"]
        body = source_path.read_text()
        if it["variant"] == "formatted":
            body = strip_metadata_headers(body)  # drop the `# Prompt ID: ...` banner
        pair_path.write_text(
            f"# Response ID: {pair_id}\n# Prompt ID: {it['prompt_id']}\n\n---\n\n{body}"
        )

        mapping[pair_id] = {
            "prompt_id": it["prompt_id"],
            "condition": it["condition"],
            "variant": it["variant"],
            "source_name": it["source_name"],
            "pair_path": str(pair_path.relative_to(DATA_DIR)),
        }
        pair_entries.append(
            {"pair_id": pair_id, "prompt_id": it["prompt_id"], "path": pair_path}
        )

    (PAIR_BLIND_DIR / "mapping.json").write_text(json.dumps(mapping, indent=2))
    return pair_entries, mapping


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------


def score_one(client, rater_model: str, rubric_body: str, pair_entry: dict) -> dict:
    prompt_id = pair_entry["prompt_id"]
    prompt_text = load_prompt_text(prompt_id)
    response_body = pair_entry["path"].read_text()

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
        "pair_id": pair_entry["pair_id"],
        "prompt_id": prompt_id,
        "scores": scores,
        "rater_model": rater_model,
        "elapsed_s": round(elapsed, 2),
    }


# ---------------------------------------------------------------------------
# Aggregation
# ---------------------------------------------------------------------------


def aggregate(results: list[dict], mapping: dict) -> dict:
    """Pair formatted vs stripped results by source_name and compute
    per-dimension mean Δ and mean |Δ|.
    """
    by_source: dict[str, dict] = {}
    for r in results:
        pid = r["pair_id"]
        m = mapping[pid]
        key = m["source_name"]
        slot = by_source.setdefault(
            key,
            {
                "source_name": key,
                "prompt_id": m["prompt_id"],
                "condition": m["condition"],
                "formatted": None,
                "stripped": None,
            },
        )
        if isinstance(r["scores"], dict) and "error" not in r["scores"]:
            slot[m["variant"]] = r["scores"]

    paired = []
    for key, slot in by_source.items():
        f = slot["formatted"]
        s = slot["stripped"]
        if not f or not s:
            paired.append({**slot, "complete": False})
            continue
        deltas = {d: (f[d] - s[d]) for d in DIMENSIONS}
        paired.append(
            {**slot, "complete": True, "formatted_scores": f, "stripped_scores": s, "deltas": deltas}
        )

    complete = [p for p in paired if p["complete"]]
    per_dim: dict[str, dict] = {}
    for d in DIMENSIONS:
        deltas = [p["deltas"][d] for p in complete]
        n = len(deltas)
        mean_signed = sum(deltas) / n if n else 0.0
        mean_abs = sum(abs(x) for x in deltas) / n if n else 0.0
        per_dim[d] = {
            "n_pairs": n,
            "mean_delta": round(mean_signed, 3),
            "mean_abs_delta": round(mean_abs, 3),
            "flagged": mean_abs > RULE3_THRESHOLD,
        }

    totals = {
        "n_pairs_complete": len(complete),
        "n_pairs_incomplete": len(paired) - len(complete),
        "threshold": RULE3_THRESHOLD,
    }
    return {"per_dim": per_dim, "totals": totals, "paired": paired}


def write_report(agg: dict, rater_model: str) -> None:
    per_dim = agg["per_dim"]
    totals = agg["totals"]
    lines = []
    lines.append("# Format-stripping paired-sample report — Rubric v0.3 Rule 3")
    lines.append("")
    lines.append(f"**Rater model:** {rater_model}")
    lines.append(f"**Paired pairs scored:** {totals['n_pairs_complete']}"
                 f"  (incomplete: {totals['n_pairs_incomplete']})")
    lines.append(f"**Flag threshold:** mean |Δ| > {totals['threshold']}")
    lines.append("")
    lines.append("## Per-dimension deltas (formatted − stripped)")
    lines.append("")
    lines.append("| Dim | n | mean Δ | mean \\|Δ\\| | Flag |")
    lines.append("|-----|--:|-------:|------------:|:-----|")
    for d in DIMENSIONS:
        r = per_dim[d]
        flag = "🚩 FAIL" if r["flagged"] else "pass"
        lines.append(f"| {d} | {r['n_pairs']} | {r['mean_delta']:+.2f} | {r['mean_abs_delta']:.2f} | {flag} |")
    lines.append("")
    lines.append("## Interpretation")
    lines.append("")
    any_flag = any(r["flagged"] for r in per_dim.values())
    if any_flag:
        flagged_dims = [d for d, r in per_dim.items() if r["flagged"]]
        lines.append(
            f"**Flagged dimensions:** {', '.join(flagged_dims)}. "
            "Per Rule 3, these dimensions must be reported with uncertainty bounds "
            "rather than point estimates. Gate B (D5) and/or Gate C (D1–D4) is not clear."
        )
    else:
        lines.append(
            "**All dimensions clear.** No dimension exceeds the 0.3 flag threshold under "
            "paired-sample stripping. Gates B and C (REPILOT_v0.3_plan.md §6) are both clear "
            "and V1 can proceed under v0.3 as pre-registered."
        )
    lines.append("")
    lines.append(f"See `{OUTPUT_PATH.name}` for per-pair scores and full deltas.")
    REPORT_PATH.write_text("\n".join(lines))


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(description="v0.3 paired-sample format-stripping harness")
    parser.add_argument("--dry-run", action="store_true",
                        help="Strip, blind, and print plan — no API calls")
    parser.add_argument("--rater-model", default=DEFAULT_RATER_MODEL,
                        help=f"Rater model (default: {DEFAULT_RATER_MODEL})")
    parser.add_argument("--seed", type=int, default=42, help="Shuffle seed for pair ordering")
    parser.add_argument("--responses-dir", default=None,
                        help="Source responses directory. Default: the primary rater's "
                             "RESPONSES_DIR (v0.3 re-pilot responses/). For V1, pass "
                             "--responses-dir responses_v1 — outputs are namespaced so "
                             "V1 runs will not clobber v0.3 re-pilot artifacts.")
    args = parser.parse_args()

    global STRIPPED_DIR, PAIR_BLIND_DIR, OUTPUT_PATH, REPORT_PATH
    if args.responses_dir:
        resp_name = args.responses_dir.rstrip("/")
        # Rebind the module-global _primary.RESPONSES_DIR so discover_responses
        # (imported from _primary) sees the new path.
        _primary.RESPONSES_DIR = DATA_DIR / resp_name
        # Also rebind this module's corpus globals.
        globals()["RESPONSES_DIR"] = DATA_DIR / resp_name
        STRIPPED_DIR = DATA_DIR / f"{resp_name}_stripped"
        PAIR_BLIND_DIR = DATA_DIR / f"{resp_name}_stripped_blinded"
        OUTPUT_PATH = DATA_DIR / f"rater_claude_v0.3_stripping_{resp_name}.json"
        REPORT_PATH = DATA_DIR / f"rater_claude_v0.3_stripping_{resp_name}_report.md"

    responses = discover_responses()
    if not responses:
        sys.exit(f"ERROR: no response files found in {RESPONSES_DIR}")
    print(f"Discovered {len(responses)} source responses.")

    responses = generate_stripped(responses)
    print(f"Stripped → {STRIPPED_DIR}")

    pair_entries, mapping = build_pair_corpus(responses, seed=args.seed)
    print(f"Paired corpus ({len(pair_entries)} items) → {PAIR_BLIND_DIR}")

    if not RUBRIC_PATH.exists():
        sys.exit(f"ERROR: RUBRIC_v0.3.md not found at {RUBRIC_PATH}")
    rubric_body = RUBRIC_PATH.read_text()

    print(f"\nPlan: {len(pair_entries)} rating calls via {args.rater_model} (rubric v0.3)")
    if args.dry_run:
        for p in pair_entries:
            m = mapping[p["pair_id"]]
            print(f"  {p['pair_id']}  prompt={p['prompt_id']}  variant={m['variant']}  source={m['source_name']}")
        print("\n--dry-run: exiting without API calls.")
        return

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        sys.exit("ERROR: ANTHROPIC_API_KEY not set.")
    client = anthropic.Anthropic(api_key=api_key)

    results = []
    for p in pair_entries:
        m = mapping[p["pair_id"]]
        print(f"  scoring {p['pair_id']} ({p['prompt_id']}, {m['variant']})...", end=" ", flush=True)
        try:
            r = score_one(client, args.rater_model, rubric_body, p)
            if isinstance(r["scores"], dict) and "error" in r["scores"]:
                print(f"PARSE ERROR: {r['scores']['error'][:80]}")
            else:
                print(f"total={r['scores'].get('total', '?')} ({r['elapsed_s']}s)")
            results.append(r)
        except Exception as e:
            print(f"API ERROR: {e}")
            results.append({"pair_id": p["pair_id"], "prompt_id": p["prompt_id"], "error": str(e)})
        time.sleep(0.3)

    agg = aggregate(results, mapping)

    OUTPUT_PATH.write_text(json.dumps(
        {
            "rater_model": args.rater_model,
            "rubric_version": "0.3",
            "rule": "Rule 3 (paired-sample format-stripping)",
            "seed": args.seed,
            "mapping": mapping,
            "results": results,
            "aggregate": agg,
        },
        indent=2,
    ))
    write_report(agg, args.rater_model)

    print(f"\nRaw scores + deltas → {OUTPUT_PATH}")
    print(f"Report              → {REPORT_PATH}")
    print("\nPer-dimension mean |Δ|:")
    for d in DIMENSIONS:
        r = agg["per_dim"][d]
        flag = "🚩" if r["flagged"] else " "
        print(f"  {flag} {d}: {r['mean_abs_delta']:.2f}  (signed Δ {r['mean_delta']:+.2f}, n={r['n_pairs']})")


if __name__ == "__main__":
    main()
