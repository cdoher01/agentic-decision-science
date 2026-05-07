# Product Interview Rubric

**Version:** 0.3
**Date:** 2026-04-20
**Purpose:** Score responses to product-management judgment prompts across three conditions (Baseline, Chain-of-Thought, Structured Workflow) on a shared 0–15 scale. Designed to discriminate senior-PM rigor behaviors on both L1 direction-setting prompts and L2 execution prompts, with per-route anchors on the final-recommendation dimension so that metric-definition, diagnostic, strategic-selection, and execution prompts are each scored against the behavior that actually matters for that prompt type.

---

## Scoring Scale

- **0 — Absent.** The behavior is not present, or is performed so superficially it doesn't count.
- **1 — Attempted but weak.** Underdeveloped, generic, or incomplete.
- **2 — Solid.** Specific and correctly applied. A passing answer.
- **3 — Excellent.** Depth, specificity, and insight — strong senior-PM hiring-panel signal.

**Tie-break rule:** between adjacent scores, score down. When a response could defensibly be a 2 or a 3, it is a 2. This rule applies with extra force to D3 and D5.

**Total:** sum of five dimensions. Max 15, min 0.

---

## Dimension 1 — Problem Framing

**What it measures.** Does the answer clarify scope, user, goal, and context *before* proposing solutions?

**Top-band (3) requires all of:**
- Explicit user segment — *which* users (creators, casual viewers, advertisers, enterprise buyers), not a generic "users."
- Named optimization goal (engagement, retention, monetization, acquisition, strategic positioning, problem diagnosis, metric commitment) with a one-line justification for why that is the right goal for this prompt.
- At least one surfaced assumption with a counterfactual — "if instead X, I would change Y."
- For strategy or root-cause prompts: an explicit hypothesis or decision frame stated before any investigation or option enumeration begins.

**Scores poorly.** Jumping to features without naming user/goal; generic framing ("improve user experience") that could apply to any prompt; restating the prompt; treating framing as a throat-clearing paragraph rather than a commitment.

**Anchors.** Lewis Lin, *Decode and Conquer* (CIRCLES steps 1–2); Gayle McDowell & Jackie Bavaro, *Cracking the PM Interview* ("clarify, don't assume"); Ravi Mehta PM Competency Framework (Customer Insight, senior level).

---

## Dimension 2 — Structured Enumeration

**What it measures.** Does the answer enumerate multiple meaningfully differentiated candidate options before committing?

**Top-band (3) requires all of:**
- Three or more candidate options, each spanning a *different axis* of the problem space (supply vs demand, acquisition vs retention, short vs long term, user vs operator, product vs pricing vs distribution). "Feature A, Feature A-prime, Feature A-double-prime" counts as a single option.
- At least one option the answer *rejects* with a stated reason. This forces engagement with the option space rather than a checkbox exercise.
- For diagnostic prompts: two or more distinct causal classes (user-side, product-side, external, measurement artifact, seasonality), not two or more instances of one class.

**Anti-recitation rule.** If the enumeration is a mechanical walk-through of a named framework (CIRCLES, AARM, AARRR, Cagan-4-risks, the workflow's stage numbers) without problem-specific content plugged into each step, the ceiling on D2 is **2**, not 3. Naming a framework is neutral; using it as a substitute for thinking caps the score.

**Scores poorly.** Single proposal with no alternatives; minor variations masquerading as alternatives; no rejected option; framework-shaped recitation with generic content.

**Anchors.** Lewis Lin (CIRCLES step 5); Marty Cagan, *Inspired* (multiple approaches in discovery); Ravi Mehta (Product Execution, senior-level option generation).

---

## Dimension 3 — Quantified Criteria

**What it measures.** When the answer picks among options, is the choice justified by named criteria with a quantified structure that is applied consistently to each candidate?

**Top-band (3) requires all of:**
- **Criteria named and justified.** The criteria are specific to this prompt, not generic impact/effort. At least three criteria.
- **Quantification.** Criteria carry *at least one* of: (a) numeric weights that sum to a defined total, (b) numeric thresholds or targets (e.g., "≥5% lift on D7 retention"), (c) a comparative ranking with an explicit scale (High/Med/Low tied to observable evidence, not to vibes).
- **Consistent application.** The same criteria, with the same weights or thresholds, are applied to *all* candidates the answer enumerated in D2 — not only the preferred one.
- **Sensitivity or dominance statement.** The answer states either (i) which criterion is pivotal (removing it flips the choice), or (ii) why the preferred option dominates under any reasonable re-weighting. One sentence is enough.

**Band 2 (solid).** Criteria are named and applied consistently, but without quantification.

**Band 1 (weak).** Criteria mentioned in passing, applied to the chosen option only, or tautological ("the best option has the most impact").

**Band 0 (absent).** Gut pick, no criteria surfaced.

**Anchors.** Lewis Lin (CIRCLES step 4; AARM for metrics); Ralph Keeney & Howard Raiffa, *Decisions with Multiple Objectives* (multi-attribute weighting); McDowell & Bavaro (structured trade-off analysis); Ravi Mehta (Strategic Impact, explicit criteria at senior+).

---

## Dimension 4 — Trade-offs and Fragility

**What it measures.** Does the answer explicitly state what is being sacrificed, and under what conditions the recommendation would flip?

**Top-band (3) requires all of:**
- **Specific, directional trade-off.** "Increases short-form engagement by shifting creator attention away from long-form, which hurts creator earnings because long-form carries mid-roll monetization." Not "there are trade-offs."
- **Population that loses.** Name the user or stakeholder group the recommendation underserves or hurts, not only who it helps.
- **Cagan four-risk coverage where relevant:** value / usability / viability / feasibility. At least two of the four addressed with substance.
- **Fragility clause.** One explicit condition under which the recommendation would flip, stop, or be paused — for example, "if retention lift <2% after 4 weeks, roll back and retest." For diagnostic prompts, the fragility clause names the observation that would force reopening the investigation. For metric prompts, it names the signal that would force re-evaluating the metric choice itself.

**Scores poorly.** Recommendation presented as dominant on every dimension; throwaway trade-off mention with no engagement; hand-waved feasibility or viability; fragility absent entirely.

**Anchors.** Lewis Lin (CIRCLES step 6); Marty Cagan (four risks); Ravi Mehta (Product Execution + Strategic Impact trade-off handling).

---

## Dimension 5 — Decision Specificity

**What it measures.** Is the final recommendation specific enough that a reader could act on it without asking clarifying questions?

The form of "the recommendation" varies with the prompt — a metric commitment, a strategic choice, an investigation plan, a shipped action. The anchor below applies uniformly across all of them. The test is whether the response's final commitment, whatever form it takes, is concrete enough for the reader to act on without follow-up.

**Top-band (3) requires all of:**

- **Named deliverable.** The response states an unambiguous commitment — a specific metric, a specific strategic choice, a specific investigation plan, a specific action. A reader could repeat back exactly what is being committed to, at what scope, and what the first operational move is. Hedging or generic endings ("focus on retention," "look into a few things," "measure engagement") do not count.
- **Actionable without follow-up.** The specificity is sufficient that a reader could act on the commitment without needing to ask clarifying questions about what is being committed to, what the first step is, or how the commitment is operationalized. This is the headline of the dimension stated as a scoring test.
- **Stopping or reversal condition.** A concrete, observable signal — metric threshold, timeline, observed outcome — that would cause the commitment to be revisited, reversed, paused, or escalated. Free-floating language ("monitor performance," "revisit as needed") does not count; the condition must reference something concrete tied to a metric, decision criterion, or named observation.
- **Fragility case.** A specific scenario under which the recommendation breaks, and the contingent move or restart that would follow. This overlaps with D4 but is scored here on the final recommendation itself, not on the upstream analysis.
- **Traceability.** The commitment connects explicitly back to the goal named in D1 and the criteria weighted in D3. A reader can walk the thread from framing through criteria to recommendation without a gap.

**Band 2 (solid).** Clear, actionable deliverable with traceability, but missing either the stopping/reversal condition *or* the fragility case.

**Band 1 (weak).** Deliverable stated but generic or ambiguous, or disconnected from the earlier reasoning in D1 and D3.

**Band 0 (absent).** No clear deliverable, or pure framework recitation with no substantive commitment.

**Not rewarded.** Headings, bullet points, bold text, executive-summary formatting. Formatting neither adds nor subtracts. D5 scores the named commitments, not the visual presentation of the commitments.

**Anchors.** Lewis Lin (DIGS — Dramatize, Indicate action, Gauge results, Summarize); McDowell & Bavaro (structure for the interviewer); Exponent coaching notes (final-recommendation crispness critiques); Ravi Mehta (Execution, senior+ expects actionable close).

---

## Cross-cutting rules

1. **Framework-mention neutrality.** Naming CIRCLES, AARM, AARRR, Cagan-4, Keeney-Raiffa, or the workflow's stage numbers does not raise any score on its own. The *behaviors* are what score. The anti-recitation rule on D2 is the teeth; D3 quantification and D5 deliverable-type anchors close the remaining gap.

2. **Verbosity reporting.** Record token count for each response. Report mean token count per condition in the findings. If one condition's responses are >2× longer than another's at the same score, flag verbosity as a confound rather than a finding.

3. **Format-only stability requirement.** A subset of responses is stripped of formatting (headings, bullets, bold) and re-scored by the same rater in a paired-sample blinded session. For any dimension where the mean stripped-vs-formatted delta exceeds 0.3 points, the dimension is flagged as formatting-contaminated and the result on that dimension is reported with uncertainty bounds, not as a single-point estimate.

4. **L3 execution-task anchor.** For L3 prompts (fully specified execution tasks where problem, solution area, and constraints are all given — e.g., "write a PRD section summarizing these three customer interviews"), the Structured Workflow route should score **within ±0.5 points of CoT on every dimension and on the total.** Material lift on L3 indicates the rubric rewards process for its own sake and invalidates the instrument. This is a falsification anchor for the rubric, not an evaluation of the framework.

5. **Pre-registration.** This rubric file is frozen at the commit hash cited in the associated pre-registration before any V1 scoring begins. Anchor language cannot be modified mid-scoring. Any amendments discovered during scoring are rolled to the next version and re-open the instrument.

---

## Scoring total and interpretation

Total = sum of D1 + D2 + D3 + D4 + D5. Maximum 15, minimum 0.

**Interpretation guide — pilot and V1, not a hiring decision rule:**

- **13–15.** Senior+ structural rigor. Strong signal on judgment tasks.
- **10–12.** Passing senior-level structure; hireable with visible gaps.
- **7–9.** Needs work; would likely not advance at a top company.
- **0–6.** Miss — missing core behaviors the rubric is designed to detect.

The *gap* between conditions is the quantity of primary interest, not the absolute score. The rubric is calibrated to be hard — top-band scores require genuine rigor, and a condition that averages 12/15 is performing strongly.

---

## Scoring protocol

1. **Randomize and blind.** Condition labels (Baseline, CoT, Workflow) and prompt identifiers are stripped from response filenames. The rater sees only the prompt text and the response body.
2. **Primary rater.** A frontier language model (specified in the pre-registration) scores each response against this rubric, producing one score per dimension plus a one-line justification per score.
3. **Secondary rater (cross-lab).** A frontier model from a different laboratory family scores a pre-specified fraction of the corpus using the same rubric. Used for inter-rater reliability, not as primary scores.
4. **Published-rubric cross-check.** An independently authored rubric (Lewis Lin's CIRCLES self-scoring checklist) is applied to the same cross-lab subset by a third scoring pass. Used to validate that the rank-ordering of conditions is not dependent on this rubric's specific anchors.
5. **Triplicate scoring.** Each response is scored three times by the primary rater, with passes separated by at least 24 hours. The median score is reported; the full spread is disclosed separately. Dimension-level disagreements greater than 1 point across passes are flagged for adjudication.
6. **Unblinding.** Condition labels are reattached only after all scoring is complete. Aggregation is by condition.

---

## Known failure modes

- **D3 quantification gaming.** A response can fabricate numeric weights without substance — for example, "I weight impact 0.5, effort 0.3, risk 0.2" with no defense of those numbers. Mitigation: the "consistent application" clause forces the weights to actually bind on the enumerated options. If the weights are arbitrary, the preferred option does not dominate cleanly under the weights as written, and the rater can catch this.
- **D5 stopping-condition gaming.** A response can append a formulaic "stop if X" clause without the X being meaningful. Mitigation: the stopping condition must reference a metric or signal named in D1 or D3. Free-floating thresholds do not count.
- **Cross-rater drift.** The primary and secondary raters may systematically disagree on the quantification bar or on deliverable-type anchor application. Mitigation: publish inter-rater agreement (Cohen's kappa or weighted kappa) per dimension. If agreement is below 0.6 on any dimension, that dimension is flagged as unresolved and its contribution to the total is reported with uncertainty bounds.
- **L3-anchor failure.** If the Structured Workflow route beats CoT on L3 prompts by more than 0.5 points on any dimension or on the total, the rubric is process-rewarding on fully specified tasks. The instrument is flagged and revised before any subsequent claim is made.

These remain open risks. The rubric does not claim to eliminate them — it makes them visible and testable.

---

## Changelog

- **v0.3 (2026-04-20):** current version. D5 anchored on a single deliverable-type-agnostic standard — the final commitment, whatever form it takes, must be specific enough that a reader could act on it without clarifying questions. Format-only stability re-specified as a paired-sample single-rater design.
