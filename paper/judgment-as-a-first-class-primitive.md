
# Judgment as a First-Class Primitive: A Rigor-Deficit Account of Agentic AI Failure

**Connor Doherty**
Harvard University
_May 2026_

---

## Abstract

Frontier AI agents fail on judgment-intensive tasks not because the underlying models lack capability, but because agent architectures do not force those models to apply capability with structural discipline, the rigor deficit. In a pre-registered, blinded four-condition comparison (n=30) scored by raters from two laboratories (Claude and GPT-5), a structured judgment scaffold delivers a Workflow-over-chain-of-thought lift of +2.40 points under the primary rater and +4.27 under the cross-lab rater on a 15-point rubric (Cohen's *d* = 2.31 and 2.48; 95% bootstrap CIs non-overlapping with zero). The same scaffold adds approximately zero on Execution tasks where problem and solution are fully specified, and the lift survives paired-sample format-stripping on every rubric dimension under both raters, falsifiability anchors that rule out verbosity-, formatting-, and rater-bias-based accounts.
The paper additionally identifies the Direction-Layer Ground Truth Problem, a structural property of direction-finding tasks that prevents pre-specification of ground truth and renders standard evaluation infrastructure blind to rigor failures at the layer where consequential value is generated. Anchors, prompts, rater specs, and the full response corpus are pre-registered and released for independent re-scoring. We argue, as a predicted implication with named testable sub-claims, that this compression of the most expensive labor band in knowledge work is the next meaningful unlock from agentic AI.

---

## 1. Introduction

Plausibly-wrong is the most expensive output a senior reviewer can receive.

Every organization deploying AI agents on consequential decisions encounters the same failure mode. The agent produces output that looks structurally reasonable, passes downstream pipeline checks, and is wrong in ways that emerge only after commitment. The output is not incompetent. It is plausibly wrong, the most expensive form of output for a human to review, because plausible output cannot be rejected at a glance. It must be read carefully, decomposed, compared against alternatives the agent did not enumerate, and cross-checked for implicit assumptions the agent did not name. Reviewing a plausibly-wrong answer takes an appreciable fraction of the time producing the correct answer from scratch would take. This is why the Principal-band judgment layer of knowledge work, priced at $350k–$700k+ per head in frontier-tech markets, has resisted automation. The bottleneck was never execution. It was the rigor required to produce output another senior operator could trust without redoing the work.

The dominant explanation treats this as a capability problem. When agents misidentify which problem matters, continue acting after marginal value has collapsed, or produce confident answers that are structurally wrong, the presumed fix is scale: a bigger model, better post-training, more reinforcement learning from human feedback, more elaborate chain-of-thought prompting. This paper advances a different claim. When the same frontier model is evaluated on Principal-band judgment tasks under different reasoning scaffolds, it produces senior-expert-band output under some scaffolds and plausibly-wrong middles under others. The underlying capability is held constant. What changes is whether the system architecture forces the model to apply that capability with the structural discipline senior operators use (named criteria, quantified trade-offs, explicit fragility analysis, clear stopping rules). We call this the rigor-deficit account of agent failure. The capability is present. The discipline is missing. That is an architecture problem, not a scale problem.

Making judgment a first-class primitive in agent architectures, explicitly represented, governed, and enforceable rather than implied by heuristics or buried in human review, is the design response the rigor-deficit account demands. The paper contributes the theoretical and empirical foundation for that response.

The paper makes five contributions. First, we formalize a three-level task taxonomy, Direction-finding (L1), Solution-selection (L2), Execution (L3), that isolates the layers at which rigor is load-bearing. Second, we identify the Direction-Layer Ground Truth Problem, a structural property of direction-finding tasks that prevents pre-specification of ground truth and renders standard evaluation infrastructure blind to rigor failures at the layer where consequential value is generated. Third, we characterize the evidence strategy that the Direction-Layer Ground Truth Problem forces any researcher of judgment to adopt, including the limitations of current evaluation frameworks. Fourth, we report empirical results from a pre-registered, blinded four-condition comparison on Principal-band product judgment tasks (n=30), scored by two independent frontier-model raters from separate laboratories, showing a performance signature consistent with the rigor-deficit account: structured workflow delivers Cohen's *d* ≈ 2.3–2.5 over chain-of-thought on both raters (Δ = +2.40 primary, +4.27 cross-lab on a 15-point rubric), never loses a prompt under either rater, clears format-only ablation on every rubric dimension, and adds nothing on execution tasks. A narrative-rewrite modality adds a further measurable lift that also survives stripping. Fifth, we characterize the economic implication, a predicted compression of the Principal-band judgment-work labor gradient, and argue this, not faster execution, is the next meaningful unlock from agentic AI.

---

## 2. The Three-Level Task Taxonomy

Not all judgment tasks demand the same kind of judgment.

### 2.1 Motivation

A taxonomy that distinguishes task types by the nature of the judgment they require, rather than by domain, difficulty, or format, is necessary to isolate where the rigor demand is load-bearing and where it is not.

We define three levels based on what is specified at task outset:

**Direction-finding (L1).** The domain is known, but neither the problem to be solved nor the terminal objective is defined. The task requires identifying which problem is worth solving before any solution work begins. Example: *"Our enterprise AI tool has declining engagement. What should we focus on?"* Multiple competing problems exist simultaneously; the agent's judgment task is to establish which one is causally prior.

**Solution-selection (L2).** The problem is defined; the solution is open. The task requires selecting among approaches given known constraints and criteria. Example: *"Our enterprise AI tool has a document coverage gap affecting 55% of queries. How should we fix it?"* The agent's judgment task is to select among available solutions given the specific context, trade-offs, and constraints.

**Execution (L3).** Both problem and solution are fully specified. The task requires correct implementation. Example: *"Write a SQL query that returns all users whose last engagement was more than 30 days ago."* No judgment about what to do or how to approach it is required.

We use L1, L2, L3 as shorthand aliases throughout; the numbering follows causal priority in the value chain.

### 2.2 The Predicted Performance Signature

This taxonomy generates a specific, falsifiable prediction about structured judgment scaffolding: a system that forces rigor at the Direction-finding and Solution-selection layers should show meaningful performance gaps relative to an unstructured baseline at those levels, and near-zero gap at Execution. A system that improves uniformly across all three levels is not demonstrating judgment; it is producing more verbose, more confident, or more formatting-rich output regardless of task type.

Execution-task performance serves as a falsifiability anchor. If adding judgment scaffolding improves L3 outputs, tasks where both problem and solution are already specified, then the evaluation instrument is measuring verbosity, effort, or formatting rather than judgment-specific behavior. L3 near-zero improvement is a necessary condition for concluding that L1 and L2 gains reflect genuine rigor application.

### 2.3 Empirical Support for the Taxonomy

Two controlled evaluations using different task corpora and scoring rubrics produce the predicted signature. In a pre-registered three-domain evaluation (n=12 per level, 10-point rubric), the structured workflow showed a gap of +5.92 on Direction-finding, +5.25 on Solution-selection, and exactly zero on Execution, consistent across all three domains tested (Professional/Organizational, Product/Technical, Data/Analytics). In the V1 blinded four-condition evaluation described in Section 5 (n=30, rubric v0.3), the structured workflow produces a large Workflow-over-chain-of-thought lift at both L1 and L2 under both raters, consistent with the "meaningful gap at the rigor layers" half of the prediction; the near-zero L3 falsifiability check is taken from the prior three-domain evaluation, since V1 did not include execution prompts. We report the combined L1+L2-versus-L3 contrast as the load-bearing falsifiability structure, and treat the relative magnitudes of L1 and L2 lift as subordinate, because they interact with rubric-specific ceiling compression discussed in Section 7. A memorization-risk stratification of the V1 corpus, introduced in Section 5.2 and unpacked in Sections 6.6 and 7.4, then rules out the "workflow compensates for knowledge gaps" alternative mechanism.

---

## 3. The Direction-Layer Ground Truth Problem

Some tasks have no ground truth that can be specified before the task is done.

### 3.1 Formal Statement

Let *D* be a decision task, and let *G(D)* denote the ground truth answer for *D*.

For Execution (L3) tasks, *G(D)* exists and is specifiable before evaluation: the correct SQL query, the correct translation, the correct calculation. Evaluation is measurement of distance from *G(D)*.

For Solution-selection (L2) tasks, *G(D)* is harder to specify but exists in principle. Given fully specified criteria, independent evaluators can rank solutions; outcome tracking can reveal which approach performed better. Ground truth may require elicitation or outcome observation, but it is not conceptually unavailable.

For Direction-finding (L1) tasks, *G(D)* does not exist prior to the work. The ground truth of a direction-finding task is the correct problem framing, the identification of which problem is causally prior, which objective is actually terminal, which constraint is actually binding. But this is precisely what direction-finding work is supposed to produce. Pre-registering a ground truth for an L1 task requires knowing, in advance, what problem the agent should identify. If the evaluator knows this, the L1 work is already done.

**The Direction-Layer Ground Truth Problem**: For any direction-finding task *D*, specifying *G(D)* before the L1 work is complete is equivalent to performing the L1 work. Therefore, no external evaluator can supply *G(D)* for a direction-finding task without either (a) already having done the L1 judgment, or (b) supplying a proxy for *G(D)* rather than *G(D)* itself.

### 3.2 Why This Is Structural, Not Methodological

The Direction-Layer Ground Truth Problem is not a methodological limitation resolvable by better-designed evaluations, more expert evaluators, or larger corpora. It is a consequence of the definition of direction-finding tasks. A direction-finding task is one where the terminal objective is not yet specified. A ground truth evaluation requires a terminal objective to exist. These two conditions are mutually exclusive for the same task at the same point in time.

Consider the canonical example: a failing product with three simultaneous problems, AI answer accuracy at 71%, query latency at 6.2 seconds (above abandonment threshold), and document coverage at 45%. An AI agent is asked: *what should we fix first?* To evaluate whether the agent correctly identified coverage as the causally prior problem, an evaluator must already know that coverage is causally prior, meaning they have already done the L1 work. The evaluation checks whether the agent arrived at the same conclusion the evaluator already reached. It does not check the agent's L1 judgment against an independent standard.

### 3.3 Why Current Evaluation Frameworks Miss This Layer

The infrastructure of AI evaluation, from academic benchmarks to production eval harnesses, is built on the assumption that *G(D)* is available. MMLU tests knowledge retrieval against correct answers. BIG-Bench Hard tests reasoning against scoreable solutions. AgentBench tests multi-step task completion against specified terminal states. HumanEval tests code correctness against passing tests. In all of these frameworks, the evaluator knows what a correct response looks like before the agent responds.

When these frameworks are extended to judgment-intensive agentic settings, the standard assumption is imported without examination. This produces two failure modes. First, proxy masquerade: the evaluation claims to measure L1 quality but actually measures an L2 or L3 proxy, a rubric that rewards "coherent problem framing" is only as good as the evaluator's prior beliefs about what coherence means. Second, task decomposition: the L1 task is decomposed into sub-tasks with ground truth, and these sub-tasks are evaluated instead, demonstrating that the agent can perform components of direction-finding, not that it can integrate those components into correct problem identification.

No existing major benchmark addresses direction-finding judgment directly. The field has no evaluation infrastructure for the layer of agentic decision-making where consequential value is generated; the rigor layer of agent behavior is, as a consequence, effectively invisible to current tooling.

---

## 4. Evidence Strategy Under the Direction-Layer Ground Truth Problem

If ground truth is unavailable, what proxy evidence is most defensible?

We characterize five option categories, ordered by proximity to actual decision quality. Option A is a rubric-based controlled benchmark, the most tractable option, producing the cleanest experimental structure, but vulnerable to the objection that rubric design reflects the researcher's priors. Option B is applied case studies, real decisions with observable outcomes, subject to small N and outcome confounding. Option C is a live quantitative domain demo, two parallel systems in a domain with an observable scoreboard, avoiding rubric subjectivity but requiring careful domain selection. Option D is expert panel blind evaluation, removing the "you designed the rubric" objection but introducing expert-consensus uncertainty. Option E is longitudinal outcome tracking, highest ecological validity, near-impossible attribution.

No single option provides adequate evidence. The combination of A (clean experimental structure), B (ecological validity), and C (quantitative outcome signal), where each addresses a different critique, is stronger than any one approach alone. This paper contributes the Option A leg, with a methodology deliberately designed to minimize the rubric-subjectivity objection: raters from two different model families applied blind to condition against pre-registered behavioral anchors, with the full response set released for independent re-scoring. Options B through E are ongoing work.

---

## 5. Empirical Methodology

Four conditions on a shared prompt set; same model in every cell. The Option A methodology described below is the empirical instantiation referenced in §4.

### 5.1 Design

Four conditions on a shared prompt set: Baseline (direct prompt to `claude-opus-4-6` with no scaffolding), Chain-of-Thought (same model prompted to reason step-by-step before answering), Structured Workflow (same model routed through a multi-stage judgment scaffold with per-prompt route selection: Direction-finding prompts go through a context/diverge/converge sequence; Solution-selection prompts go through a context-frame stage with an optional plan/design/implement extension), and Workflow Rendered (structured workflow output passed through a narrative-rewrite render stage that rewrites the decision-log format into memo-voice prose without additional reasoning steps). The rendered condition isolates whether the rewrite adds measurable rubric rigor on top of raw workflow, or whether any observed lift reflects format cosmetics rather than content (a question addressed by paired-sample format stripping in Section 6).

### 5.2 Test Corpus

V1 evaluates 30 Principal-band product judgment prompts, expanded from a 5-prompt pilot corpus. The V1 corpus is stratified along three independent axes. By task layer: 13 Direction-finding (L1) prompts and 17 Solution-selection (L2) prompts. By source mix: 9 classic FAANG interview prompts (e.g., "How would you improve Google Maps?"), 12 contemporary company prompts (strategy calls on identifiable companies where the agent has no privileged information beyond publicly available context), 3 historical decisions with observable outcomes (used for the Option-B-lite outcome-validation sub-eval reported in §6.7), and 6 researcher-constructed novel prompts without close training-data analogues. By memorization risk (an estimate of how likely a prompt's subject matter was represented in training data with a canonical answer): 11 HIGH / 5 MEDIUM / 7 LOW-MED / 7 LOW. The memorization-risk stratification supports a specific alternative-mechanism test in Section 7.4.

Each prompt was written to admit multiple structurally reasonable answers, so that scoring differentiates on rigor of reasoning rather than on identifying a single correct answer. The full corpus, prompt-to-route mapping, and source-bucket lineage are pre-registered in the V1 plan commit preceding the scoring run and released with the response corpus. All four conditions were generated against every prompt, yielding 120 responses for dual-rater scoring.

### 5.3 Scoring Rubric

Five behavioral dimensions, each scored 1–3 on anchors pre-registered under rubric version 0.3 before any V1 responses were generated: D1 Framing (does the response surface the underlying decision structure?), D2 Enumeration (does the response enumerate alternatives it then compares against?), D3 Criteria (does the response state explicit criteria with quantified thresholds and weights?), D4 Trade-offs (does the response make trade-offs explicit?), D5 Decision Specificity (does the response specify concrete next moves, thresholds, and stop conditions?). Total possible score: 15. Rubric v0.3 revises the D5 anchor from its v0.2 formulation to a deliverable-type-agnostic "actionable without follow-up" standard; this revision was motivated by a v0.2-scale format-only ablation flag on D5 and was frozen at a pre-registration commit prior to the V1 scoring run. Reference anchors for the total score: a well-prepared Senior PM at a FAANG-tier employer typically scores in the 12–13 band under the primary rater; Principal/Director-band output scores 14–15.

### 5.4 Blinded Independent Raters

The rubric is applied by two rater models from different laboratories. The primary rater is `claude-sonnet-4-6` (same lab as the generator, different model family). The cross-lab secondary rater is `gpt-5` from OpenAI, chosen before any scoring was run and applied to the same blinded response corpus. Both raters receive only the response text and the rubric; condition labels, prompt IDs, scaffold indicators, and all other metadata are stripped. Cell-level inter-rater agreement is reported at the response × dimension level (n = 30 prompts × 4 conditions × 5 dimensions = 600 cells) rather than at the response-total level, because a 15-point total-score aggregate can hide compensating dimension-level disagreements.

### 5.5 Scope of Claims

This design supports claims about whether one scaffold elicits more rigor behaviors than another, with the caveats of construct validity, instrument independence, and rater bias addressed in Section 7. It cannot claim that rigor behaviors produce better downstream decisions in deployment; that is the question Options B through E address.

---

## 6. Results

Two raters from different laboratories scored 30 prompts × 4 conditions, blinded to condition.

### 6.1 Headline Numbers (V1, n=30, Rubric v0.3)

| Condition             | Claude primary rater | GPT-5 cross-lab rater |
|-----------------------|---------------------:|----------------------:|
| Baseline              |          12.43 / 15  |            8.53 / 15  |
| Chain-of-Thought      |          12.23 / 15  |            8.77 / 15  |
| Structured Workflow   |          14.63 / 15  |           13.03 / 15  |
| Workflow Rendered     |          14.90 / 15  |           13.37 / 15  |

Table: Mean rubric totals by condition and rater (n = 30 prompts per condition; max score 15).

![Figure 1: Per-condition mean rubric totals on the V1 corpus (n=30 prompts, 30 responses per condition), scored by both raters. Error bars are ±1 SEM. The dashed line marks the rubric ceiling (15); shaded bands mark the Senior PM (12–13) and Principal/Director (14–15) reference anchors. Both raters reproduce the Workflow lift; the cross-lab rater's lift is larger.](figures/fig1_headline_bars.png)

The load-bearing Workflow-over-chain-of-thought contrast under the primary rater: Δ = +2.40 points, Cohen's *d* = +2.31, 95% bootstrap CI [+2.03, +2.77]. Under the cross-lab rater: Δ = +4.27 points, Cohen's *d* = +2.48, 95% CI [+3.67, +4.87]. Workflow over Baseline (the secondary contrast) is +2.20 under the primary rater and +4.50 under the cross-lab rater (Cohen's *d* = +1.78 and +2.43 respectively). The Workflow Rendered condition adds a further +0.27 (primary) and +0.33 (cross-lab) on top of raw Workflow; rendered-over-chain-of-thought is Δ = +2.67 (primary, *d* = +2.25, CI [+2.27, +3.10]) and Δ = +4.60 (cross-lab, *d* = +3.28, CI [+4.10, +5.07]). Both raters independently produce a large and CI-clean lift; the cross-lab rater's lift is larger than the primary rater's, not smaller. This is the opposite of what a home-lab favoritism account would predict.

Workflow met or exceeded chain-of-thought on every prompt under both raters: 29 wins and 1 ceiling-bound tie (V1-P03, both conditions at 15/15 under the primary rater; under the cross-lab rater the same pair reads 14 vs 8, a +6 gap) under the primary rater, 30 wins under the cross-lab rater. Workflow met or exceeded Baseline on 30 of 30 (27 wins, 3 ties, 0 losses) under the primary rater and 30 of 30 (30 wins, 0 ties, 0 losses) under the cross-lab rater. Cell-level inter-rater agreement is 93.0% (558 of 600 response × dimension cells within 1 point; threshold pre-registered at 75%); exact agreement is 52.7%.

Read against the Senior / Principal FAANG reference anchor, the primary-rater results place Baseline responses (12.43) in the Senior PM band and Structured Workflow (14.63) / Workflow Rendered (14.90) in the Principal/Director band. The cross-lab rater's absolute levels sit lower (Baseline 8.53, Workflow 13.03) and do not match the reference anchor on Baseline. The reference anchor was calibrated against the primary rater at pilot scale; re-calibration against a rater family applying the v0.3 anchors more strictly is queued as follow-on work. The cross-rater Workflow lift (+4.50 over Baseline, Cohen's *d* = +2.43) is the paper's primary effect-size claim; the Claude-rater lift is reported as a ceiling-compressed floor (see §7.4 Ceiling Compression).

### 6.2 Per-Dimension Profile

The largest single share of the Workflow-over-chain-of-thought gap concentrates on D3 (Quantified Criteria) under both raters: Δ_D3 = +0.97 on the primary rater and +0.97 on the cross-lab rater. Identical magnitude on the dimension the v0.2 → v0.3 rubric revision was designed to make the primary discriminator; cross-rater convergence on the mechanism is a stronger claim than either rater alone supports. D4 (Trade-offs and Fragility) and D5 (Decision Specificity) also carry substantial Workflow lift under both raters (D4 Δ = +0.37 primary / +1.07 cross-lab; D5 Δ = +0.87 primary / +1.03 cross-lab). D5 no longer fails the format-only ablation: the v0.3 anchor revision resolves the pilot D5 stripping flag (mean |Δ| = 0.06 on the primary rater, 0.27 on the cross-lab rater, threshold 0.30).

D1 (Problem Framing) and D2 (Enumeration) show asymmetric behavior across raters. Under the primary rater, both dimensions saturate for every condition (D1 Baseline = 2.83, D2 Baseline = 2.93), leaving almost no room for Workflow to pull ahead (D1 Δ = +0.20, D2 Δ = +0.00). Under the cross-lab rater, the same dimensions retain discriminative range (D1 Baseline = 2.13, D2 Baseline = 2.17) and Workflow lifts are clean (D1 Δ = +0.70, D2 Δ = +0.50). The saturation is a property of the primary rater's anchor application, not the underlying condition behavior. The load-bearing dimensions for construct validity are therefore D3, D4, and D5, where both raters retain discriminative range and both raters register the Workflow lift in the paper-claimed direction.

![Figure 2: Per-dimension means (D1–D5), grouped by condition and rater. The dashed line marks the 3.0 dimension ceiling. D1/D2 saturate on the primary rater but discriminate cleanly on the cross-lab rater; D3/D4/D5 retain range and register Workflow lift on both raters, with D3 (Criteria) showing the largest single-dimension gap.](figures/fig2_per_dimension.png)

### 6.3 Execution-Task Control

Consistent with prior work (three-domain controlled evaluation, n=12 per level, on the v0.2 instrument), the structured workflow adds approximately zero on Execution (L3) tasks where problem and solution are fully specified (L3 gap = 0.00, consistent across all three domains). This falsifiability anchor rules out a verbosity- or formatting-based explanation for the Direction-finding/Solution-selection gap. The L3 anchor is reported against the v0.2 rubric instrument; re-running the L3 anchor under v0.3 is queued as follow-on work. The v0.3 rubric inherits v0.2's D1–D4 structure without weakening the rigor anchors the L3 near-zero result rests on, so we expect the result to replicate under v0.3, but we note the instrument gap explicitly.

### 6.4 Qualitative Trace Analysis

Reading responses side-by-side at fixed prompt reveals where the rigor shows up. On V1-P13 (classic FAANG, "How would you improve Google Maps?"), the Workflow response enumerates 4–6 candidate root causes with stated priors, uses 8 quantified percentage thresholds across its criteria section, and names 4 explicit conditions under which the recommendation would flip; the Baseline response enumerates 2–3 root causes with implicit priors, uses 0 quantified thresholds, and names 0 explicit flip conditions. On V1-P22 (novel-constructed, two-sided residential-solar marketplace strategy), the same pattern replicates with sharper contrast. Workflow uses 20 percentage thresholds and 8 dollar thresholds against Baseline's 12 and 2 respectively; Workflow names 12 conditional flip-clauses against Baseline's 8. The pattern is not an artifact of the classic-FAANG source bucket; it generalizes to novel prompts without a training-data template.

On a prompt that pre-enumerates a binary option space, Workflow responses generate additional positioning options outside that set (hybrid configurations, segment-targeted launches, sequenced regional rollouts) before converging on a recommendation, while Baseline and chain-of-thought responses treat the binary as exhaustive. This frame-break behavior, the ability to refuse a false dichotomy, is a visible marker of the scaffold's divergence machinery operating adversarially against a prompt that tries to collapse the option space, and is arguably the most interesting single qualitative observation in the V1 corpus. Workflow responses consistently identify 2–4 conditions under which the recommendation would flip and name clear terminal conditions for the recommended action; Baseline responses do neither systematically.

### 6.5 Narrative-Rewrite Render Stage

The structured workflow produces output in decision-log format: explicit sections, labeled fields, compact prose. Top-scoring Baseline and chain-of-thought responses read as narrative memos. A narrative-rewrite render stage converts the structured decision log into memo-voice output without loss of rigor, closing the voice gap between formats.

Under V1 paired-sample format stripping, the rendered condition preserves rubric rigor on both raters. The primary rater registers a mean |Δ| of 0.08 or less on every rubric dimension across the full 120-response corpus; the cross-lab rater registers a mean |Δ| of 0.27 at its largest (D5) and 0.26 at next (D3), both clearing the 0.30 threshold. The pilot-n=5 result of exactly 0.00 mean delta on every dimension is rater-family-specific and sample-size-specific; V1 at 6× the corpus and dual-rater coverage attenuates the numeric flatness but does not reverse the direction of the claim. The rendered condition's observed lift over raw Workflow (+0.27 primary, +0.33 cross-lab) therefore reflects content surfaced by the rewrite, not markdown voice reading as higher rigor. If the lift were cosmetic, it would not survive stripping on either rater at V1 scale. The render stage is instrument-measurable-rigor-preserving, not merely read-quality-improving.

### 6.6 Memorization-Risk Segmentation

The V1 corpus is stratified by estimated memorization risk (§5.2). Workflow-over-Baseline lift is larger on HIGH-memorization prompts than on LOW-memorization prompts under both raters: primary rater HIGH Δ = +2.45 vs LOW Δ = +2.00; cross-lab rater HIGH Δ = +4.91 vs LOW Δ = +4.57. The direction of the gradient is inconsistent with a "workflow compensates for knowledge gaps on unfamiliar prompts" account: if the workflow functioned as a retrieval crutch for unfamiliar territory, LOW-memorization prompts would show larger lifts and HIGH would show smaller lifts. The data shows the opposite directionally on both raters; this is evidence (not decisive, but directionally clean) that the workflow benefit is a rigor benefit, not a recall-compensation benefit. §7.4 treats this as a ruled-out alternative mechanism.

### 6.7 Outcome-Validation Sub-Eval (Historical Cases)

A single-rater descriptive Option-B-lite sub-eval codes each of the 12 responses on the 3 historical prompts (V1-P28 Netflix/Qwikster 2011, V1-P29 Adobe Creative Cloud 2012, V1-P30 Microsoft/Nokia 2013) against a pre-registered three-dimension schema: direction match against the retrospective outcome, explicit surfacing of the retrospective-material critical factor, and calibration. All three prompts are pre-stratified HIGH memorization risk; the pass is a sanity check, not an inference-grade outcome-alignment measurement.

The result: 11 of 12 responses code as direction-aligned with the retrospective outcome; 1 of 12 (Baseline on V1-P30) codes as partial (a qualified-yes verbal recommendation that nonetheless surfaces the NO-logic extensively and includes an 18-to-24-month kill-switch). All 12 responses surface the critical factor explicitly; all 12 are well-calibrated. No condition endorses a retrospectively-wrong action without caveat on any of the three cases. Workflow and Workflow-Rendered are 3 of 3 aligned on direction; Chain-of-Thought is 3 of 3 aligned; Baseline is 2 of 3 aligned + 1 partial. On V1-P29 specifically, the Workflow condition uniquely and explicitly rejects the staged dual-track option on incentive-structure grounds ("customers who prefer perpetual will anchor on the perpetual option and never voluntarily migrate"); this is the sharpest alignment in the set with the "full commitment" critical factor that Adobe's 2013 announcement embodied. Baseline and Chain-of-Thought reach an eventual perpetual sunset through staging rather than by arguing against staging.

The claims this pass supports are limited to three: (i) fail-closed (no condition output the wrong action on a memorized case); (ii) no outcome-alignment degradation from the Workflow scaffold; (iii) weak positive signal on critical-factor surfacing under Workflow on V1-P29. The claims this pass does not support, and the paper does not make, are stronger ones: n = 12 is underpowered; memorization risk is HIGH across all three prompts, meaning direction-match largely reflects retrieval rather than reasoning; and the coder was a single non-blinded rater. Inference-grade outcome-alignment claims would require a blinded multi-rater replication on an unmemorized post-cutoff prospective corpus; this is named explicitly as follow-on work (§7.5). The full per-response coding, citation spans, and aggregation matrices are reported in the released `outcome_validation_v1_report.md`.

---

## 7. Threats to Validity

The proxy-masquerade risk this paper names applies to its own evaluation.

### 7.1 Why This Section Exists

The paper's theoretical contribution argues that evaluation of direction-finding judgment is structurally vulnerable to proxy masquerade. This risk does not stop applying when the evaluator is us. Our empirical design contributes Option A evidence, the evidence category where proxy-masquerade risk is most acute, with a rubric designed by the same researcher who designed the framework, applied to responses generated by that framework, scored by an LLM rater trained on the same broad distribution as the generator. A paper that advances the Direction-Layer Ground Truth Problem and then ignores its application to its own evaluation would be internally inconsistent. We therefore owe the reader explicit accounting.

### 7.2 Construct Validity

The rubric might measure a correlate of rigor (verbosity, formatting density, confidence) rather than rigor itself. Three mitigations address this directly. The Execution-task (L3) falsifiability anchor shows the workflow adds zero on execution tasks, ruling out generic scaffolding lift. Paired-sample format-only ablation at V1 scale (120 responses stripped of all markdown markers and re-scored by both raters) finds every rubric dimension within the 0.30 mean |Δ| threshold under both raters: primary rater maximum mean |Δ| = 0.08 (D4), cross-lab maximum mean |Δ| = 0.27 (D5). The v0.2 D5 stripping flag is fully resolved under the v0.3 anchor revision. Direct confound reporting (word count, formatting density, response length per condition) lets readers inspect whether verbosity tracks the condition gap.

A narrower residual critique survives: the rubric rewards specific behaviors (named criteria, quantified thresholds, explicit fragility) that are distinct from generic verbosity but are still specific behaviors. Construct triangulation (multiple independent measures of the same underlying construct) is required to fully resolve this, and is queued for follow-on work.

### 7.3 Instrument Independence

The rubric designer is the framework designer. The behavioral anchors reward precisely the behaviors the workflow produces. A cross-lab secondary rater (GPT-5) independently scores the same Workflow responses 4.27 points higher than chain-of-thought on a rubric written by the framework designer, against the primary (Claude) rater's 2.40-point lift on the identical corpus. The cross-lab rater's Workflow-over-CoT margin is larger than the primary rater's, not smaller; this is the opposite of what a home-lab favoritism account would predict. A designer-bias critique must explain how a rater from a different laboratory, trained on a different data mix with different RLHF preferences and shown nothing about the framework's design, independently reproduces the signature *more strongly* than the primary rater. Cell-level inter-rater agreement is 93.0% within 1 rubric point (558 of 600 response × dimension cells), exceeding the pre-registered 75% threshold by 18 percentage points. Pre-registration of anchors before any scoring, a published-rubric replication using an independently authored PM evaluation framework (queued for v2), and release of the full public response set for independent re-scoring further narrow the critique. External rubric co-design (having a non-framework-owner participate in rubric authorship) would be strictly stronger and is the first item in the v2 queue.

### 7.4 Additional Threats

**Rater Bias.** The primary rater (`claude-sonnet-4-6`) shares a laboratory with the generator (`claude-opus-4-6`). The cross-lab secondary rater (GPT-5) independently reproduces the Workflow-over-chain-of-thought signature at +4.27 vs. the primary rater's +2.40 on the V1 corpus (n=30), and is stricter in absolute level across all conditions (Baseline mean 8.53 under GPT-5 vs. 12.43 under the primary rater). The pattern is expected of a rater with a less-favorable prior, not a rater sharing self-preference bias with the generator. Cell-level within-1 agreement is 93.0% (558 of 600 response × dimension cells); the 42 cells where raters disagree by ≥2 points have a directional structure (the primary rater scores higher in 42 of 42; the cross-lab rater never in any; see Figure 3). This residual is consistent with ceiling compression on the primary rater (see Ceiling Compression below) rather than a rater-family self-preference bias; a self-preference account would predict the primary rater scoring Workflow specifically higher, but the residual instead concentrates at the top of the scale across all conditions. A remaining concern is that all LLM raters share a "trained on web text" inductive prior; a human-expert panel is queued for v2.

**Measurement Reliability.** Rubric v0.1 saturated on two of five dimensions; v0.2 resolved saturation on four of five (D3 is now the largest discriminator, consistent with the tightened quantification anchor); v0.3 revised the D5 anchor to a deliverable-type-agnostic "actionable without follow-up" standard to resolve the format-ablation flag. V1 at n=30 confirms v0.3 passes paired-sample format stripping on every dimension under both raters (primary rater max mean |Δ| = 0.08; cross-lab max mean |Δ| = 0.27; threshold = 0.30). D3 continues to carry the largest share of the Workflow-over-chain-of-thought lift under both raters (+0.97 on both), which is the dimension-level effect v0.2's tightened quantification anchor was designed to produce. See Ceiling Compression below for the primary rater's residual saturation at the top of the scale.

**Ceiling Compression on Primary Rater.** Read the cross-rater scatter as a ceiling-compression signature on the primary rater, not a noise pattern: every cell where raters disagree by ≥2 points has the primary rater scoring higher.

![Figure 3: Cell-level cross-rater scatterplot (n=600 response × dimension cells; jittered within each integer score bin for visibility). Points within 1 rubric point of agreement are in blue; the 42 cells with ≥2-point disagreement are highlighted in red and lie exclusively below the y=x diagonal. All 42 ≥2-point residuals are primary > cross-lab; none are cross-lab > primary. This directional structure is the ceiling-compression signature on the primary rater, not a self-preference signature.](figures/fig3_cross_rater_scatter.png)

The primary rater applies the v0.3 rubric with a ceiling-compression pattern on the top conditions: 67% of Workflow responses and 90% of Workflow Rendered responses receive perfect 15/15 scores under the primary rater. The cross-lab rater, scoring the same responses under the same rubric, scores 20% and 27% at ceiling respectively; daylight remains at the top of the scale. The effect is that the primary rater's measured Workflow-over-Baseline lift (+2.20) is a floor, not the true effect size. The cross-lab rater's lift (+4.50), measured without ceiling compression, approximately doubles. The paper's headline numbers therefore err on the side of understating the effect; the ceiling-corrected effect-size estimate under an unsaturated rater is the stronger statement, and we report both. The primary source of the compression is the primary rater's application of the anchors for D1 (Problem Framing) and D2 (Enumeration), which saturate at or near 3.0 across all four conditions under the primary rater (D1 Baseline 2.83, D2 Baseline 2.93) but retain discriminative range under the cross-lab rater (D1 Baseline 2.13, D2 Baseline 2.17). The load-bearing Workflow-discriminating dimensions (D3, D4, D5) are not saturated on either rater: the Workflow-over-chain-of-thought lift on D3 is +0.97 on both raters, and D4/D5 carry clean lifts that both raters corroborate in direction. Construct validity is therefore not load-bearing on the ceiling-compressed dimensions; it rests on D3–D5, where the cross-rater agreement on mechanism is direct. We name the ceiling compression as a known measurement artifact of the primary rater's anchor application, not as an evidentiary weakness of the underlying effect.

**Sampling and Generalization.** V1 evaluates 30 prompts across four pre-registered source-mix buckets (9 classic FAANG / 12 contemporary / 3 historical / 6 novel-constructed) and a 13 L1 / 17 L2 layer balance, with memorization-risk stratification at prompt authoring. The Workflow-over-chain-of-thought lift does not invert on any source-mix bucket under either rater (minimum source-bucket lift: +1.67 on historical under the primary rater, ceiling-bound; +4.00 on classic FAANG under the cross-lab rater). Partial public-bank sampling weakens the selection-bias critique on the classic-FAANG bucket specifically. Cross-generation replication across model families and generations (GPT-3.5, GPT-4, Claude, etc.) is the central empirical contribution of a planned second paper in this sequence and is intentionally out of scope here. V1 reports Cohen's *d* and 95% bootstrap confidence intervals on all load-bearing condition contrasts.

**Alternative Mechanisms.** Chain-of-thought cargo-culting, format-as-scaffolding, and voice-as-credibility are each addressed: the chain-of-thought control factors out CoT-derived lift, the Execution-task anchor rules out generic scaffolding effects, and the paired-sample format-only ablation shows every rubric dimension stable under markdown stripping on both raters. The frame-break behavior on a prompt engineered to suppress option generation provides a behavioral check against the template-retrieval critique. A further alternative mechanism ("the workflow compensates for knowledge gaps on unfamiliar prompts by forcing the model to reason from structure rather than recall") is ruled out by V1 memorization-risk segmentation. Prompts stratified by memorization risk (HIGH: well-known public interview cases; LOW: researcher-constructed prompts without training-data analogues) show the Workflow-over-Baseline lift is *larger* on HIGH-memorization prompts, not smaller, under both raters (primary rater +2.45 HIGH vs +2.00 LOW; cross-lab rater +4.91 HIGH vs +4.57 LOW). If the workflow functioned as a retrieval crutch, LOW-memorization prompts would show larger lifts and HIGH would show smaller lifts. The V1 data shows the opposite directionally on both raters; this is directional evidence that the workflow benefit is a rigor benefit, not a recall-compensation benefit.

**Process Integrity.** Public pre-registration (rubric anchors, analysis plan, prompt set, rater specifications, reporting commitments) with a commit timestamp preceding the V1 scoring run precludes HARKing. Full-reporting commitment and a public response set preclude cherry-picking. Any post-pre-registration decisions are surfaced explicitly.

**Ecological Validity.** The empirical claim is bounded to rubric-measured rigor on written judgment prompts. The economic implication in Section 8 is framed as a predicted implication with named testable sub-claims, not a measured result. Applied case studies, live quantitative demos, expert-panel evaluation, and longitudinal outcome tracking are separate evidence streams treated as follow-on work.

### 7.5 Summary of Mitigations and Residual Limitations

Mitigations applied: cross-lab secondary rater (GPT-5) run at V1 scale (n=30, cell-level within-1 agreement 93.0%); paired-sample format-stripping on both raters clearing every rubric dimension at V1 scale (primary max |Δ| = 0.08, cross-lab max |Δ| = 0.27, threshold 0.30); rubric v0.3 with D5 anchor revised to deliverable-type-agnostic "actionable without follow-up"; memorization-risk segmentation at V1 ruling out the retrieval-compensation alternative mechanism; Execution-task falsifiability anchor (v0.2 instrument); pre-registration with public commit timestamp; full-reporting commitment including ceiling-compression naming; public response set; render-stage separation; ceiling-compression explicitly named as primary-rater measurement artifact with cross-rater ceiling-corrected effect size reported alongside.

Limitations queued as follow-on work: external rubric co-design (v2 priority 1); expert human-rater panel (v2 priority 2); multi-domain corpus (v2 priority 3); cross-generation scaling sweep across model families and generations (Paper 2); Execution-task anchor re-run under v0.3 (currently cited on v0.2 instrument); outcome-validation replication on an unmemorized post-cutoff prospective corpus with blinded multi-rater coding (the V1-P28/29/30 Option-B-lite pass reported in §6.7 is single-rater descriptive on HIGH-memorization cases and does not support inference-grade outcome-alignment claims); downstream decision-outcome measurement (Options B–E); deployed-agent ecological validity.

The Direction-Layer Ground Truth Problem implies that no single paper will produce decisive empirical evidence on agentic judgment quality. The honest response is not to stop trying; it is to assemble multi-pronged evidence over time, with each piece making its mitigations and limitations legible. This is the first contribution in that portfolio.

---

## 8. Implications

The technical finding has an economic shape.

### 8.1 The Rigor-Deficit Account, Confirmed in the Observed Regime

The V1 results support the core claim: when the same frontier model is run through a scaffold that compels named enumeration, quantified criteria, explicit fragility, and stop conditions, it produces senior-expert-band output on judgment tasks where, unscaffolded, it produces plausibly-wrong middles. Four robustness checks corroborate this: the never-loses pattern under both raters, the zero-gap Execution-task falsifiability anchor (v0.2 instrument), the paired-sample format-only ablation clearing every rubric dimension on both raters, and the memorization-risk gradient that directionally rules out retrieval-compensation. The pattern is consistent with a rigor-deficit explanation and difficult to reconcile with verbosity-, formatting-, confidence-, or knowledge-gap-based alternatives.

### 8.2 Economic Implication: Compressing the Principal-Band Labor Gradient

The argument in this section is a predicted implication with named testable sub-claims, not a measured result.

When structured reasoning converts agent output from plausibly-wrong to clearly-right-or-clearly-wrong, a senior operator reading output structured with explicit criteria, named alternatives, quantified thresholds, and explicit fragility can verify or reject in a small fraction of the time producing it would take. One senior operator can then govern the volume of judgment work that previously required a Principal-band salary to produce from scratch.

The labor band that compresses is the most expensive one. In frontier-tech markets, judgment work priced at approximately $350k–$700k+ per head per year (Principal PM, Staff Engineer, Research Scientist, senior domain strategist) is the category whose binding cost is rigor-review, because it is the category where shipping plausibly-wrong decisions carries the highest downstream cost. If structured agent reasoning approximately halves the review-hours-per-decision for this category, the effective capacity of the labor band roughly doubles at approximately constant compute cost. No comparable compression is available on the execution layer, because execution-layer review was already cheap.

This is not an argument that senior judgment work disappears. It is an argument that the ratio of review hours to production hours shifts meaningfully in favor of review, and the economic profile of any organization employing senior judgment workers changes in that direction. The specific predictions this argument commits to are: (a) senior-operator review time on workflow output is meaningfully lower than review time on baseline output at fixed rigor requirements; (b) senior-operator acceptance rates on workflow output exceed baseline at fixed rigor requirements; and (c) in applied domains with observable outcomes, decision quality under workflow governance is at least as good as under senior-operator production from scratch, at lower cost.

### 8.3 For Agent Architecture and Evaluation Design

Making judgment a first-class primitive in agent architectures means treating the judgment layer (problem identification, criteria specification, trade-off analysis, stopping-rule definition) as an explicit, governed, testable component of the system rather than an emergent property of scale or prompting. The Direction-Layer Ground Truth Problem implies that evaluation of this layer requires multi-pronged evidence strategies with distinct strengths and failure modes, not single-metric benchmarks that import Execution-task evaluation logic into Direction-finding domains. Benchmarks targeting agentic judgment quality should explicitly separate Direction-finding, Solution-selection, and Execution tasks rather than treating them as a uniform category. Organizations deploying agents on consequential decisions should treat direction-finding evaluation scores as estimates of proxy alignment rather than measures of decision quality, build multi-pronged evidence portfolios, and distinguish execution failure from rigor failure when diagnosing agent underperformance.

---

## 9. Related Work

Three lines of prior work are adjacent; this paper sits orthogonal.

**Chain-of-thought and reasoning elicitation.** Wei et al. (2022) established that step-by-step reasoning prompts improve performance on arithmetic, commonsense, and symbolic tasks; Kojima et al. (2022) extended this to zero-shot "let's think step by step." Wang et al. (2023) added self-consistency via sampling and majority vote. These methods improve Execution-layer accuracy on tasks with a verifiable answer (the regime where the question and criteria are supplied and the model must compute the right output). The load-bearing empirical question this paper asks is distinct: what happens on Direction-finding and Solution-selection tasks where the criteria themselves must be produced, and where no single verifiable answer exists. Chain-of-thought is used here as a control condition precisely to separate generic step-by-step reasoning lift from structural-scaffolding lift; the V1 result that Chain-of-Thought tracks Baseline (12.23 vs 12.43 under the primary rater; 8.77 vs 8.53 under the cross-lab rater) while Workflow separates sharply is the paper's direct evidence that "more tokens of reasoning" is not the mechanism.

**Process supervision and verifier-based scoring.** Lightman et al. (2023) showed that process reward models (trained to evaluate intermediate reasoning steps rather than only final answers) outperform outcome-only rewards on MATH. Uesato et al. (2022) established the broader framing that process-based feedback can exceed outcome-based feedback when outcomes are noisy. These results support the more general point this paper leans on: that reasoning structure, not just reasoning output, is a valid target of evaluation and improvement. The present paper's contribution is orthogonal: process-reward work targets training-time signal; this paper targets inference-time scaffolding and argues that structural discipline applied at inference is sufficient to produce Principal-band rubric output from the same underlying model. The two lines are complementary: process-rewarded models inside structured inference scaffolds is the natural next composition.

**LLM-as-judge methodology.** Zheng et al. (2024) formalized LLM-as-judge at scale with MT-Bench and documented its biases (position bias, verbosity bias, self-preference bias). Chiang and Lee (2023) and follow-ups have catalogued rubric-stability failure modes. The present paper's construct-validity defenses are designed against exactly these failure modes: position bias is neutralized by blinded scoring with stripped metadata; verbosity is directly reported as a confound and further addressed by paired-sample format stripping under both raters; self-preference is addressed by cross-lab secondary rating with an independently-labbed rater (GPT-5) that produces a *larger* lift than the primary rater on the Workflow signature; this is the opposite of what a self-preference account predicts. The paper's methodological contribution to this line is the combination of pre-registered rubric anchors, paired-sample format ablation as an instrument-level check, cell-level (not total-level) agreement reporting, and memorization-risk stratification applied as an alternative-mechanism test.

**Agent benchmarks.** BIG-Bench (Srivastava et al., 2022), GAIA (Mialon et al., 2023), and AgentBench (Liu et al., 2023) target broad-coverage evaluation of LLM and agent capabilities across task types. These benchmarks answer the question "how capable is this model/agent" but do not separate the Direction-finding, Solution-selection, and Execution layers introduced in §2 of this paper. The Direction-Layer Ground Truth Problem (§3) argues that mixing these layers under a single accuracy-style metric is structurally misleading on the direction-finding band, because any pre-specifiable ground-truth answer in that band is a proxy rather than the thing itself. This paper's Level Taxonomy is a framing contribution usable by benchmark designers to distinguish the regimes where answer-graded evaluation is sound (L3 Execution) from the regimes where it is load-bearing on proxy selection (L1 Direction-finding and, to a lesser extent, L2 Solution-selection).

**Reasoning scaffolds, agent loops, and tool use.** ReAct (Yao et al., 2022), Toolformer (Schick et al., 2023), and related work on agent scaffolds explore the composition of reasoning with external action. These systems operate primarily at the L3 Execution and L2 Solution-selection layers, they assume a problem specification and decompose its solution into verifiable sub-actions. The Structured Workflow evaluated in this paper operates at L1 and L2: it is a scaffold for deciding *which problem to solve* and *which approach to take*, not a scaffold for executing a chosen solution. The architecture contribution is scaffolding applied one layer higher in the task hierarchy than most published agent loops, and the V1 result, zero lift on Execution tasks, large lift on Direction-finding and Solution-selection tasks, is the specific falsifiable signature of that layer shift.

**Decision-analysis tradition and expert-judgment evaluation.** The rubric's conceptual roots are in the multi-criteria decision-analysis tradition (Roy, 1968; Keeney and Raiffa, 1976) and the intelligence-analyst rigor-tradecraft literature (Heuer, 1999). These fields established decades ago that decision quality on direction-finding tasks should be evaluated against process criteria, explicit alternatives, named criteria with weights, surfaced trade-offs, stated reversal conditions, rather than against outcome alone, precisely because outcomes in consequential direction-finding domains are noisy, delayed, or confounded by execution effects. The present paper's rubric is a behavioral operationalization of these long-standing process criteria against modern LLM output, and the Direction-Layer Ground Truth Problem is a re-expression of a concern that decision-analysts and intelligence methodologists have articulated in non-LLM language for generations. The contribution is not the criteria themselves but their concrete instantiation, the empirical demonstration that scaffold-level interventions move the criteria measurably on frontier models, and the explicit mapping of this regime onto the layered-evaluation problem in AI.

---

## 10. Conclusion

Three claims, one architecture finding, one structural claim, one predicted economic implication.

First, the modal failure mode of frontier AI agents on judgment-heavy tasks is a rigor deficit, not a capability deficit. The same underlying model produces senior-expert-band output under scaffolds that force structural discipline and plausibly-wrong middles under scaffolds that do not. This is an architecture finding, not a scaling finding.

Second, the Direction-Layer Ground Truth Problem is a structural property of direction-finding tasks that makes standard evaluation infrastructure effectively blind to the rigor layer of agent behavior. Evaluations built on the assumption that a ground-truth answer can be specified in advance cannot, by construction, distinguish rigor application from capability expression at the direction-finding layer, and this is the layer where the consequential value of agentic systems is generated.

Third, the practical stakes are economic. When structured reasoning makes judgment a first-class primitive in agent architectures, converting agent output from plausibly-wrong to clearly-right-or-clearly-wrong, we predict it compresses the most expensive labor band in knowledge work: the $350k–$700k+ judgment band where the binding cost was always rigor-review, never execution. The next meaningful unlock from agentic AI is not faster execution but rigor made scalable, systems that produce judgment-band output whose dominant human cost is review rather than re-production.

V1 (n=30, dual-rater, rubric v0.3, four conditions) was designed as the gating test for the empirical leg of this argument. All four pre-registered gates cleared: Workflow-over-chain-of-thought lift with Cohen's *d* ≈ 2.3–2.5 across both raters; cell-level cross-lab agreement of 93.0% (threshold 75%); paired-sample format-stripping within the 0.30 threshold on every rubric dimension under both raters; no source-mix-bucket inversion on the Workflow signature. The rigor-deficit account graduates from a provocation to a design principle for the next generation of agent architectures, with the residual limitations named explicitly in Section 7 and queued for follow-on work.

The most valuable decisions organizations delegate to AI agents, identifying which problem actually needs solving, establishing which objective is terminal, determining which constraint is causally prior, are precisely the decisions where current evaluation frameworks provide the least guidance. The Direction-Layer Ground Truth Problem is not an argument against evaluating these decisions. It is an argument for doing so honestly, and for building the systems around those agents to make judgment, not raw capability, a first-class primitive.

---

## References

Chiang, C.-H., & Lee, H.-Y. (2023). Can large language models be an alternative to human evaluations? *arXiv:2305.01937*.

Doherty, C. (2026a). *Agentic Decision Science: Judgment as a First-Class System Primitive*. Forthcoming.

Doherty, C. (2026b). V1 findings: product interview evaluation under rubric v0.3, n=30. Supplementary data release accompanying this paper. Forthcoming.

Heuer, R. J. (1999). *Psychology of Intelligence Analysis*. Center for the Study of Intelligence.

Keeney, R. L., & Raiffa, H. (1976). *Decisions with Multiple Objectives: Preferences and Value Tradeoffs*. Wiley.

Kojima, T., Gu, S. S., Reid, M., Matsuo, Y., & Iwasawa, Y. (2022). Large language models are zero-shot reasoners. *NeurIPS 2022*. *arXiv:2205.11916*.

Lightman, H., et al. (2023). Let's verify step by step. *arXiv:2305.20050*.

Liu, X., et al. (2023). AgentBench: Evaluating LLMs as Agents. *arXiv:2308.03688*.

Mialon, G., et al. (2023). GAIA: A benchmark for general AI assistants. *arXiv:2311.12983*.

Roy, B. (1968). Classement et choix en presence de points de vue multiples. *RAIRO*, 2(1), 57–75.

Schick, T., et al. (2023). Toolformer: Language models can teach themselves to use tools. *arXiv:2302.04761*.

Srivastava, A., et al. (2022). Beyond the Imitation Game: Quantifying and extrapolating the capabilities of language models. *arXiv:2206.04615*.

Uesato, J., et al. (2022). Solving math word problems with process- and outcome-based feedback. *arXiv:2211.14275*.

Wang, X., Wei, J., Schuurmans, D., Le, Q., Chi, E., Narang, S., Chowdhery, A., & Zhou, D. (2023). Self-consistency improves chain of thought reasoning in language models. *ICLR 2023*. *arXiv:2203.11171*.

Wei, J., Wang, X., Schuurmans, D., Bosma, M., Ichter, B., Xia, F., Chi, E., Le, Q., & Zhou, D. (2022). Chain-of-thought prompting elicits reasoning in large language models. *NeurIPS 2022*. *arXiv:2201.11903*.

Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2022). ReAct: Synergizing reasoning and acting in language models. *arXiv:2210.03629*.

Zheng, L., et al. (2024). Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena. *NeurIPS Datasets and Benchmarks 2023*. *arXiv:2306.05685*.
