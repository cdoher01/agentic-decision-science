# Data

## `responses_v1_blinded/`

120 model-generated responses from the V1 evaluation run, condition-blinded for rater independence.

- **Corpus:** V1 prompts (n=30; see `eval/V1_prompts.md` for the prompt text and lineage)
- **Conditions:** 4 per prompt — `baseline`, `chain_of_thought`, `workflow`, `workflow_rendered` — yielding 120 responses total
- **Generator model:** `claude-sonnet-4-6`
- **Blinding:** filenames use opaque `R00`–`R119` prefixes so raters cannot see which condition they are scoring. The original condition/prompt mapping lives in `mapping.json`.

### File format

Each response is a UTF-8 Markdown file:

```
R{ID}_V1-P{PROMPT}.md    e.g., R00_V1-P03.md
```

where `R{ID}` is the blinded identifier (0–119) and `V1-P{PROMPT}` is the prompt ID (00–29). The second component is informational only — raters see just the response body.

### `mapping.json`

JSON object keyed by blinded ID. Each entry records:

```json
"R00": {
  "prompt_id": "V1-P03",
  "condition": "chain_of_thought",
  "source_path": "responses_v1/V1-P03_chain_of_thought.txt",
  "blind_path": "responses_v1_blinded/R00_V1-P03.md"
}
```

`source_path` and `blind_path` reflect the internal pre-publication layout; the canonical location in this repo is `data/responses_v1_blinded/`.

### Using this corpus

For re-scoring or re-analysis, unblind by looking up `condition` in `mapping.json` after the rater has produced per-blind-ID scores. The rater JSON in `eval/rater_outputs/` already embeds the relevant mapping fragments so downstream analysis (see `scripts/build_figures.py`) does not need to re-open `mapping.json` directly.
