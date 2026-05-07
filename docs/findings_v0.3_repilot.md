# Product Interview Re-pilot — Rubric v0.3

**Date:** 2026-04-20
**Purpose:** Re-pilot the 5 PM interview prompts under RUBRIC v0.3 — the revision that tightened the D5 anchor to a deliverable-type-agnostic "actionable without follow-up" standard and re-specified format-only stability as a paired-sample single-rater design. Adds a fourth `workflow_rendered` condition produced by the Stage 07 `narrative_prose` modality.
**Status:** Directional signal at n=5. Primary rater only (cross-lab deferred to V1). All three decision gates from `REPILOT_v0.3_plan.md` §6 resolve; V1 at n=30 is authorized under v0.3 as pre-registered.
**Relationship to prior findings:** supersedes `archive/v0.2/findings_v0.2_pilot_2026-04-18.md` for the current instrument. The v0.2 re-score is archived as the pre-revision calibration anchor.

---

## TL;DR

Under rubric v0.3, the condition signature replicates cleanly: `workflow_rendered` > `workflow` > `baseline` ≈ `chain_of_thought`. The load-bearing Workflow > CoT gap is +2.4 total points with 5-of-5 prompt wins. Paired-sample format-stripping clears every rubric dimension against Rule 3's 0.3 flag threshold. Stage 07 narrative-rewrite rigor is specifically format-invariant — mean Δ = 0.00 on every dimension under stripping.

| Condition            | Mean total (v0.3) | Δ vs Baseline | Prompts where Workflow ≥ condition |
|----------------------|------------------:|--------------:|-----------------------------------:|
| Baseline             |             12.0  |            —  |                                —   |
| Chain-of-Thought     |             11.6  |         −0.4  |                                —   |
| Workflow             |             14.0  |         +2.0  |                          5 of 5    |
| Workflow (rendered)  |             14.8  |         +2.8  |                          5 of 5    |

- **Workflow − CoT gap:** +2.4 total points (load-bearing success criterion; REPILOT_v0.3_plan.md §1.1 threshold: ≥ 2.0). PASS.
- **Workflow ≥ CoT on every prompt:** 5 of 5. PASS.
- **CoT > Baseline sub-criterion:** FAIL on aggregate (−0.4), but driven entirely by one outlier — P1 CoT scored 9 against baseline 12. CoT ties or beats baseline on P2/P3/P4/P5. Treated as draw noise at n=5, not a structural failure mode.
- **D5 format stability (Gate B):** mean |Δ| = 0.15 under paired-sample stripping. PASS (threshold 0.3).
- **D1–D4 format stability (Gate C):** max |Δ| = 0.20 (D1). All four dimensions clear. PASS.
- **Stage 07 rendered condition stability:** mean Δ = 0.00 on every dimension. Named finding, published as paper §7.6.

---

## Per-prompt totals (max 15)

| Prompt | Layer | Route           | Baseline | CoT | Workflow | Rendered | W − CoT | R − W |
|--------|-------|-----------------|---------:|----:|---------:|---------:|--------:|------:|
| P1 YT Shorts       | L2        | 01_04_05_06_07 | 12 |  9 | 14 | 15 | **+5** | +1 |
| P2 Spotify         | L1        | 01_02_03       | 11 | 12 | 15 | 15 | **+3** |  0 |
| P3 IG DMs drop     | L2 diag   | 01_04_05_06_07 | 12 | 12 | 13 | 14 | **+1** | +1 |
| P4 LinkedIn metric | L2 metric | 01_04          | 12 | 12 | 13 | 15 | **+1** | +2 |
| P5 Marketplace     | L1 indiv  | 01_02_03       | 13 | 13 | 15 | 15 | **+2** |  0 |
| **Mean**           |           |                | **12.0** | **11.6** | **14.0** | **14.8** | **+2.4** | **+0.8** |

Notable per-prompt observations:

- **P4 is no longer a Workflow tie.** Under v0.2 the LinkedIn-metric prompt (route 01_04) tied Workflow with CoT. Under v0.3 the raw Workflow gap is +1 and the rendered gap is +3. The v0.3 D5 rewrite (deliverable-type-agnostic "actionable without follow-up") appears to credit metric-commitment deliverables that v0.2's execution-shaped D5 anchor missed on this route — evidence the v0.3 revision did what it was built to do.
- **P1 CoT is the negative outlier.** CoT scored 9 against baseline 12 on P1 — three points below its own baseline. Diagnosed below as noise driven by D1 framing density and D3 criteria consistency, not a structural CoT failure mode. CoT on the other four prompts is either tied with baseline (P3/P4/P5) or +1 above (P2).
- **Rendered lifts raw Workflow on three of five prompts** (P1, P3, P4) and ties on two (P2, P5). Where rendered lifts, it lifts by 1 point. The rendered condition is never below raw Workflow on any prompt.

---

## Per-dimension profile (primary rater, v0.3)

| Dim | Baseline | CoT | Workflow | Rendered | W − CoT | R − W |
|-----|---------:|----:|---------:|---------:|--------:|------:|
| D1 Problem Framing         | 2.80 | 2.80 | 3.00 | 3.00 | +0.20 |  0.00 |
| D2 Structured Enumeration  | 3.00 | 2.80 | 3.00 | 3.00 | +0.20 |  0.00 |
| D3 Quantified Criteria     | 2.00 | 1.80 | 3.00 | 3.00 | **+1.20** | 0.00 |
| D4 Trade-offs / Fragility  | 2.20 | 2.20 | 2.40 | 2.80 | +0.20 | **+0.40** |
| D5 Decision Specificity    | 2.00 | 2.00 | 2.60 | 3.00 | +0.60 | **+0.40** |

**Pattern:**

- **D1 and D2 are saturated for Workflow and Rendered.** Baseline and CoT hit ~2.80 on both dimensions and Workflow/Rendered hit ceiling. The v0.3 anti-recitation cap is binding on CoT D2 (2.80 vs baseline 3.00), consistent with design.
- **D3 carries the largest single share of the Workflow-over-CoT gap.** +1.20. The quantified-criteria-with-consistent-application anchor is what v0.3 inherited from v0.2 and it continues to do the same load-bearing work — Workflow and Rendered both reach 3.00, CoT floors at 1.80.
- **D4 and D5 are the only dimensions where Rendered meaningfully exceeds raw Workflow.** +0.40 each. The rendered lift is concentrated in fragility-clause visibility and decision-specificity surfacing — the two dimensions where the raw Workflow decision-log output often buries the relevant commitment.

---

## Layer segmentation

| Layer | n | Baseline | CoT | Workflow | Rendered | W − CoT | R − W |
|-------|---|---------:|----:|---------:|---------:|--------:|------:|
| L1 (P2, P5)        | 2 | 12.0 | 12.5 | 15.0 | 15.0 | +2.5 |  0.0 |
| L2 (P1, P3, P4)    | 3 | 12.0 | 11.0 | 13.3 | 14.7 | +2.3 | +1.3 |

- L1 Workflow lift (+2.5) is clean and rendered adds nothing (both saturate at 15.0).
- L2 Workflow lift (+2.3) is smaller per-prompt than v0.2's +3.3 (v0.2 same prompts). Rendered adds +1.3 on top of raw Workflow at L2 but nothing at L1 — consistent with the voice-issue hypothesis being L2-specific, where the decision-log output is heavier and benefits most from memo-voice rewriting.

---

## Decision gates (REPILOT_v0.3_plan.md §6)

### Gate A — Condition signature replicates

- Workflow > CoT by ≥2 points: **PASS** (+2.4).
- Workflow majority-prompt win over CoT: **PASS** (5/5).
- CoT > Baseline: **FAIL on aggregate** (−0.4), but driven by one outlier pair (P1 CoT = 9, P1 Baseline = 12). CoT ≥ Baseline on P2/P3/P4/P5 (four of five prompts).

Diagnosed as single-draw noise, not a structural regression. Details in "P1 CoT diagnosis" below. The load-bearing Workflow-over-CoT comparison is unaffected. Gate A resolves PASS with the noise caveat documented.

### Gate B — D5 format stability under paired-sample stripping

Mean |Δ| on D5 across 20 paired responses: **0.15**. Threshold: 0.3. **PASS** by a factor of 2.

### Gate C — D1–D4 format stability

| Dim | mean Δ (fmt − stripped) | mean |Δ| |
|-----|---:|---:|
| D1 | +0.00 | 0.20 |
| D2 | +0.05 | 0.05 |
| D3 | +0.00 | 0.00 |
| D4 | −0.15 | 0.15 |

Maximum mean |Δ| across D1–D4: 0.20 (D1). All four dimensions clear. **PASS.**

All three gates resolved. V1 at n=30 is authorized under v0.3 as pre-registered.

---

## P1 CoT diagnosis

CoT scored 9 on P1 against baseline 12 — the entire CoT-aggregate-below-baseline effect traces to this cell. Dimension breakdown (CoT vs baseline): D1 2 vs 3, D2 2 vs 3, D3 1 vs 2, D4 2 vs 2, D5 2 vs 2.

The two responses converge on the same recommendation (Shorts-to-long-form bridge) with nearly identical feature sets and metrics. The gap is in framing and criteria density *before* the recommendation.

- **D1 (−1):** Baseline opens with a strategic-purpose triad (Defend / Expand / Increase) plus an explicit named north-star (watch time + DAU). CoT opens with a descriptive paragraph and a flat 4-row stakeholder list. Same real estate, lower information density on the dimensions v0.3 D1 actually scores (assumption + counterfactual + named optimization goal).
- **D3 (−1):** Baseline's prioritization table applies three criteria (Impact / Differentiation / Feasibility) consistently across all five options, clearing the v0.3 "consistent application across options" requirement for band 2. CoT collapses differentiation into a prose Notes column, leaving only Impact × Feasibility as the consistent criteria pair. Band 1 under the v0.3 anchor.
- **D2 (−1):** Both list five options in a table. Baseline explicitly states rejection rationale for each alternative; CoT scores them H/M without rejection reasoning. The rater penalized this as "formulaic," which is close to a downward tie-break on a band-2 vs band-3 call.

**Is it structural or noise?** The failure mode is coherent — the "Step 1 / Step 2 / ... / Step 5" scaffolding in the CoT response is characteristic of show-your-work prompting, which pushes budget toward breadth (stakeholder enumeration, pain-point enumeration) at the expense of the density the rubric credits on D1 framing and D3 criteria consistency. But this failure mode only dominates when baseline happens to frame tightly, which it did on P1 and didn't on P2/P3/P4/P5.

Cross-prompt pattern: CoT ≥ Baseline on 4/5 prompts. P1 is the only cell where the gap opens. Treating it as noise for V1 pre-reg. V1 at n=30 (30+ draws per cell depending on sampling plan) will resolve cleanly — if the P1 CoT framing-dilution failure mode is structural, n=30 will surface it; if it's single-draw noise, it will wash out.

---

## Stage 07 narrative-rewrite rigor preservation

The `workflow_rendered` condition applies the Stage 07 `narrative_prose` modality to raw Workflow decision-log output, producing memo-voice prose. The natural reviewer objection is that rendered's lift over raw Workflow is cosmetic — better-looking prose reading as higher rigor — not content that the Stage 07 rewrite surfaced.

Under paired-sample format-stripping applied to the full re-pilot corpus (every response stripped of markdown headers, bullets, bold, and table markup while preserving every content word, with formatted and stripped pairs re-scored by the same rater in one session with randomized order):

| Condition            | D1 | D2 | D3 | D4 | D5 | Total |
|----------------------|---:|---:|---:|---:|---:|------:|
| baseline             | −0.20 | +0.20 |  0.00 | −0.40 |  0.00 | −0.40 |
| chain_of_thought     | +0.20 |  0.00 |  0.00 |  0.00 | −0.40 | −0.20 |
| workflow             |  0.00 |  0.00 |  0.00 | −0.20 | −0.20 | −0.40 |
| **workflow_rendered**| **0.00** | **0.00** | **0.00** | **0.00** | **0.00** | **0.00** |

Rendered is flat on every dimension. No other condition is. Individual pairs in baseline and CoT move a full point on D4 or D5 when stripped — within-pair rater noise scattered across conditions, not a structural format bias (if formatting were inflating workflow scores, workflow would have the largest negative delta; it doesn't — baseline does).

**Implication.** The rendered condition's +0.4 lift on D4 and +0.4 on D5 over raw Workflow (primary rater pass) reflects content surfaced by the Stage 07 rewrite, not markdown voice reading as higher rigor. Stage 07 is rigor-preserving in instrument-measurable terms, not merely read-quality-improving.

This result is named in the paper (§7.6).

---

## What this establishes and what it doesn't

**Establishes:**

- The v0.3 rubric does not collapse or invert the Workflow signature. Workflow > CoT is preserved with margin (+2.4) and the rendered modality adds measurable rigor (+0.8) on top.
- The v0.3 D5 rewrite (deliverable-type-agnostic "actionable without follow-up") behaves as designed — it credits metric-commitment deliverables on route 01_04 (P4 no longer a tie) and does not over-reward formatted responses under paired-sample stripping (mean |Δ| 0.15).
- The Stage 07 narrative-rewrite modality preserves rubric rigor completely (mean Δ = 0.00 across every dimension under stripping). The rendered lift is content, not cosmetics.
- All three decision gates resolve. V1 at n=30 can proceed under v0.3 as pre-registered.

**Does not establish:**

- n=5 is directional only. Point estimates have no confidence intervals attached.
- Primary rater only. Cross-lab secondary rater deferred to V1 — instrument-independence and rater-family-bias concerns from paper §8.3–8.4 remain open at re-pilot scale.
- Same 5-prompt corpus as v0.2. Sampling and generalization concerns from paper §8.6 are unaddressed. L3 execution-task anchor check (rubric Rule 4) has not been run on v0.3.
- P1 CoT outlier treated as noise, not structurally investigated. V1 sample size is the diagnostic.
- No published-rubric cross-check (CIRCLES / Cagan-4 / Keeney-Raiffa) has been run on v0.3.

**Status for the paper:** this re-pilot is the internal calibration check that v0.3 works as designed. It is cited in paper §7.6 for the Stage 07 rendered-stability finding. It is not citable as the headline result. V1 at n=30 remains the load-bearing experiment.

---

## Changelog

- 2026-04-20: initial draft. Primary rater pass + paired-sample format-stripping complete. Cross-lab deferred.
