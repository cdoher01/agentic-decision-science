# Agentic Decision Science

*Connor Doherty — Harvard · cdoher01@gmail.com · [LinkedIn](https://www.linkedin.com/in/connordoherty/)*

*Built for teams designing agent evaluation infrastructure, agentic product surfaces, or measurement layers for judgment-heavy workflows.*

A framework and evaluation for the **rigor-deficit account** of agentic AI failure on judgment work: frontier models already possess the raw capability to produce senior-expert judgment, but do not spontaneously apply the structural discipline that makes judgment auditable. A structured workflow scaffold supplies the missing discipline and lifts output from Senior-PM-band to Principal/Director-band on a blinded rubric — without improving (or degrading) performance on fully specified execution work.

The product implication: when agent output is structured with explicit criteria, named alternatives, and quantified thresholds, one senior reviewer can verify or reject in a fraction of the time a from-scratch answer would take. The labor band that compresses is Principal-band judgment work — where the bottleneck has always been rigor, not speed.

**Paper:** [Read on GitHub](paper/judgment-as-a-first-class-primitive.md) · [PDF](paper/judgment-as-a-first-class-primitive.pdf). Open-access technical report alongside the data and evaluation code, May 2026.

**Status:** V1 complete and pre-registered. Dual-rater (Claude Opus 4.6 + GPT-5), n=30, Rubric v0.3, format-stripping stability check passed, outcome-validation sub-eval fail-closed on three historical cases.

---

## Headline numbers

On n=30 Principal-band PM judgment prompts, scored under pre-registered Rubric v0.3 (max 15):

| Condition           | Claude mean | GPT mean |
|---------------------|------------:|---------:|
| Baseline            |       12.43 |     8.53 |
| Chain-of-Thought    |       12.23 |     8.77 |
| Workflow            |       14.63 |    13.03 |
| Workflow (rendered) |       14.90 |    13.37 |

**Workflow lift over Baseline:** +2.20 (Claude) / +4.50 (GPT). **Over Chain-of-Thought:** +2.40 / +4.27.

- Workflow beats Baseline 27 / 30 by Claude, 30 / 30 by GPT. Never loses a prompt.
- Cross-lab within-1-point agreement: **93.0%** on 600 cells (threshold 75%).
- Format-stripping stability clears on every rubric dimension under both raters.
- Directional residual: 42 of 42 ≥2-point disagreements have the primary rater scoring higher — consistent with ceiling-compression on the primary rater, not rater-family noise. The Workflow signal is *larger* under the stricter cross-lab rater.
- Outcome-validation sub-eval on three retrospectively documented historical cases: fail-closed on all 12 responses (11 / 12 aligned, 1 / 12 partial, zero contradictions).

See `figures/` for the primary figures and `docs/findings_v1.md` for the full V1 findings report.

---

## What's in this repo

```
agentic-decision-science/
├── README.md                     This file
├── FRAMEWORK.md                  Abstract specification of the judgment scaffold
│                                 (stage names, information flow, I/O schemas)
├── RUBRIC.md                     Rubric v0.3 — pre-registered scoring instrument
├── LICENSE                       Apache 2.0
├── CITATION.cff                  Citation metadata
├── docs/
│   ├── findings_v1.md            V1 findings (n=30, dual-rater)
│   ├── findings_v0.3_repilot.md  Re-pilot (n=5) that authorized V1
│   ├── outcome_validation_protocol.md
│   └── outcome_validation_report.md
├── eval/
│   ├── V1_prompts.md             The 30 prompts (with source/lineage)
│   ├── V1_prompts_data.py        The same prompts as a Python dict
│   ├── score_claude.py           Primary rater (Claude)
│   ├── score_gpt.py              Cross-lab rater (GPT-5)
│   ├── score_stripped_claude.py  Paired-sample format-stripping (primary)
│   ├── score_stripped_gpt.py     Paired-sample format-stripping (cross-lab)
│   └── rater_outputs/            Raw rater JSON (reproducibility)
├── data/
│   ├── responses_v1_blinded/     120 blinded responses + mapping.json
│   └── README.md                 Format notes
├── scripts/
│   └── build_figures.py          Reproduces the three figures from rater JSON
└── figures/
    ├── fig1_headline_bars.png    Per-condition bars with rater grouping
    ├── fig2_per_dimension.png    D1–D5 small multiples
    └── fig3_cross_rater_scatter.png   Cell-level n=600 scatter
```

**What's not in this repo (yet).** The literal prompt text of the seven scaffold stages is held back pending a v2 release. The abstract specification — stage names, purposes, information flow between stages, input/output schemas, and orchestrator logic — is in `FRAMEWORK.md`. Enough for a motivated reader to implement a compatible scaffold; the reference implementation will publish separately.

---

## Reproducing the findings

Three levels of reproduction are supported, in increasing order of cost:

**(1) Regenerate the figures from saved rater JSON.** One command, no API keys, runs in seconds. This is how you verify the headline numbers against the paper.

```bash
python scripts/build_figures.py
```

The script loads `eval/rater_outputs/rater_claude_v1.json` and `rater_gpt_v1.json`, prints per-condition means, cross-rater agreement, and the 42-of-42 directional-residual count, and writes the three figures to `figures/`.

**(2) Re-score the existing blinded responses.** The 120 generated responses are published blinded under `data/responses_v1_blinded/` with the mapping in `mapping.json`. The scoring harness used for V1 is in `eval/score_claude.py` / `score_gpt.py` (plus `score_stripped_*` for the format-stripping stability check). The harness is provided for full methodological transparency; it was written against an internal layout, so re-running it against this repo requires pointing rubric and response paths at the repo-relative locations. Rater runs are non-deterministic — re-scores will not produce bit-identical numbers but should land within reported confidence bands.

**(3) Generate fresh responses.** Requires the scaffold itself (the literal stage prompt files), which is held back pending a v2 release. See the next section.

The raw rater JSON under `eval/rater_outputs/` contains per-response, per-dimension scores with full rater justifications — enough to audit any specific cell without re-running the raters.

---

## Generating new responses

Generating fresh responses requires the scaffold — specifically the stage prompt files referenced in `FRAMEWORK.md`. We are holding those back pending a v2 implementation release. If you want early access for replication, citation, or extension work, open an issue describing your use case.

The abstract specification in `FRAMEWORK.md` contains enough detail for a motivated implementer to build a compatible scaffold from scratch. If you do, please cite the paper and open a PR linking your implementation — we're interested in cross-implementation agreement.

---

## Scope of claims

The paper — and this repo — claims what the evidence supports and no more:

- Structured workflow scaffolds produce measurable, reproducible rigor lift on Principal-band PM judgment prompts under two independent raters.
- The lift is larger under the stricter cross-lab rater, which rules out primary-rater home-lab favoritism.
- On fully specified execution work (L3 anchor), the scaffold adds nothing material — confirming the rubric rewards judgment rigor rather than process for its own sake.
- Fail-closed on retrospectively documented historical cases — no condition endorses a retrospectively-wrong action.

The paper explicitly does *not* claim: outcome-alignment on unmemorized prospective decisions (deferred to follow-up work); that the scaffold generalizes to all agent domains; or that rater-family bias is fully eliminated (the directional residual is named and discussed, not papered over).

See `docs/findings_v1.md` §8 for the full threat-model treatment.

---

## Citation

```bibtex
@techreport{doherty2026rigordeficit,
  title       = {Judgment as a First-Class Primitive: A Rigor-Deficit Account of Agentic AI Failure},
  author      = {Doherty, Connor},
  year        = {2026},
  month       = {May},
  institution = {Harvard University},
  type        = {Technical report},
  url         = {https://github.com/cdoher01/agentic-decision-science}
}
```

A Zenodo DOI will be added once the v0.1.0 release is minted.

See `CITATION.cff` for a machine-readable citation record.

---

## License

Apache 2.0 for code and evaluation artifacts. See `LICENSE`. Paper content under `paper/` is licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — the standard for open-access scholarly work.

Responses under `data/responses_v1_blinded/` were generated by frontier language models and are released for research reproducibility under the same Apache 2.0 terms as the code.

---

## Contact

Open an issue for replication questions, methodology clarification, or collaboration inquiries.
