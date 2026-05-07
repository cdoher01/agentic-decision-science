# Framework Specification

Abstract specification of the judgment scaffold evaluated in the accompanying paper. Describes the orchestrator dispatch logic, the seven-stage judgment pipeline (plus render stage), the information flow across stages, and the input/output schema of each stage's artifact.

This document is the durable architectural contribution. The literal prompt text of each stage is held back pending a v2 implementation release; the specification here contains enough detail for a motivated implementer to build a compatible scaffold from scratch.

---

## 1. Design Goals

The framework answers a specific design question: what is the minimum scaffold that converts a frontier language model's latent judgment capacity into reliable senior-expert rigor on non-trivial decisions, without degrading its performance on fully specified execution work?

The answer rests on three commitments:

1. **Judgment and execution are different machinery.** Execution-class requests bypass the workflow entirely. Running structured judgment on execution tasks produces tokens that look rigorous and aren't.

2. **Each stage emits a named, reconstructable artifact.** No silent internal state. Every downstream stage reads upstream artifacts as first-class inputs.

3. **Separation of concerns between layers.** L1 (direction-setting over a continuous north-star metric) and L2 (execution-decision over a stated problem) invoke different stage subsets. Layer is determined up front; the wrong answer at the layer level is not recoverable downstream.

These commitments make the scaffold auditable: for any finished run, a reader can reconstruct what the system thought the problem was, what options it considered, how it weighted them, what it chose, and under what conditions it would reverse.

---

## 2. Orchestrator

The orchestrator is the top-level entry point. It decides whether to run the workflow at all and, if so, which ordered stage sequence to execute.

### 2.1 Dispatch flow

```
ORCHESTRATOR(user_request, objective_dir)
  ├─ if objective_dir has conforming AGENTS.md
  │     → CONTINUE_OBJECTIVE (recursive path)
  │
  ├─ CLASSIFY_REQUEST(user_request)
  │     ├─ Gate A: judgment vs execution
  │     ├─ Gate B: L1 vs L2 (if judgment)
  │     └─ Gate C: framing mode (value_creation | diagnosis | behavioral_retrospective)
  │
  ├─ if classification.kind == "execution"
  │     → SIMPLE_EXECUTION (no workflow, no artifacts)
  │
  ├─ DEFINE_PROBLEM_SPACE(user_request)
  │     → problem_space_definition.json
  │
  ├─ SELECT_ROUTE(classification, problem_space_definition, prior_state)
  │     → route_decision.json (an ordered stage list)
  │
  └─ EXECUTE_ROUTE(route)
        → one artifact per stage, written as the stage runs
```

### 2.2 Classification gates

**Gate A — judgment vs execution.** The defining test: would two competent practitioners with identical inputs reasonably disagree, both defensibly? If yes, judgment. Signals for execution include gradability against an external key, a finite answer set with one objectively right answer, and reducibility to lookup / calculation / syntax transformation. On uncertainty within a judgment-like path, err toward judgment — the asymmetric downside favors running the workflow.

**Gate B — L1 vs L2.** Is the problem already stated? If the user names a stated problem, observed deviation, or concrete goal and asks for a solution area plus execution, the task is L2 — stages 02 and 03 are skipped. If the problem-space itself is in question, or the task requires direction-setting over a continuous north-star metric, the task is L1 — stages 02 and 03 run. Case-level classification ("which diagnosis?", "which hypothesis?") is L2, not L1.

**Gate C — framing mode.** Orthogonal to layer. Three modes:
- `value_creation` — forward-looking; select and execute the best value-creating action.
- `diagnosis` — backward-looking; explain an observed deviation well enough to act.
- `behavioral_retrospective` — reconstruct a past decision as narrative.

Any mode can appear at either layer. Framing mode changes the emphasis within Stages 01 and 04 (and the render stage) without changing the stage topology.

### 2.3 Route selection

The route is an ordered subsequence of `{01, 02, 03, 04, 05, 06, 07}`. Selection is by first-match from the following list (evaluated top to bottom):

| Condition                                                              | Route                              |
|------------------------------------------------------------------------|------------------------------------|
| Prior state contains detailed_execution_design                         | `07`                               |
| Prior state contains implementation_design                             | `06_07`                            |
| Prior state contains terminal_goal_frame                               | `05_06_07`                         |
| Prior state contains selected_action_area                              | `04_05_06_07`                      |
| Deliverable is a magnitude estimate only (no action attached)          | `01`                               |
| Concrete product / problem / goal, no implementation requested         | `01_04`                            |
| Concrete action, approach settled (no open design decisions)           | `01_04_05_06_07`                   |
| Concrete action, approach open (conditions, metrics, methodology open) | `01_02_03_04_05_06_07`             |
| User asks only which problem or action area to pursue                  | `01_02_03`                         |
| Ambiguous scope or depth (default)                                     | `01_02_03_04_05_06_07`             |

The render stage (`08`) is appended to any route when the final output is expected as narrative prose rather than structured artifacts.

---

## 3. Stage Catalog

Seven numbered stages plus one optional render stage. Each stage reads upstream artifacts, produces a single named artifact, and is legible in isolation.

| Stage | Name                                        | Artifact                                       | Runs on routes              |
|-------|---------------------------------------------|------------------------------------------------|-----------------------------|
| 01    | Define target and scoring model             | `01_target_and_scoring_model.json`             | All judgment routes         |
| 02    | Diverge to candidate actions                | `02_candidate_actions.json`                    | L1 routes only              |
| 03    | Converge on selected action or portfolio    | `03_selected_action.json`                      | L1 routes only              |
| 04    | Frame terminal goal                         | `04_terminal_goal_frame.json`                  | All execution-including routes |
| 05    | Action implementation design                | `05_implementation_design.json`                | Routes including 05         |
| 06    | Design detailed execution                   | `06_detailed_execution_design.json`            | Routes including 06         |
| 07    | Implement detailed execution                | `07_implementation.{md,json,…}`                | Routes including 07         |
| 08    | Render output (optional narrative pass)     | `08_rendered_output.md`                        | Appended when narrative required |

### 3.1 Stage 01 — Target and Scoring Model

**Purpose.** Define the decision target (what is being chosen), the input asset (what is being allocated), and the scoring model (the criteria and weights that will be applied to candidates downstream).

**Key outputs.**
- `decision_target` — the object of the decision (an action, an allocation, a measurement commitment).
- `input_asset` — the resource being allocated, with `available_quantity` and `minimum_effective_input` (selection problems have `available_quantity == minimum_effective_input`).
- `north_star_metric` — the continuous scalar the decision optimizes over.
- `scoring_dimensions` — at least three dimensions specific to this decision, each with a justification, a weight (numeric), and a measurement method.
- `decision_interval_definition` — only for `recurring` problems: cadence, re-decision trigger conditions.

**Validity rule.** Generic criteria ("impact", "effort") fail this stage. Dimensions must be specific to the decision being made, and weights must bind on the candidates that Stage 03 will evaluate.

### 3.2 Stage 02 — Candidate Actions (L1 only)

**Purpose.** Enumerate candidate actions that could plausibly produce value under Stage 01's scoring model. The stage is divergent: correctness is coverage of the option space, not early convergence.

**Key outputs.**
- `candidates` — at least three options, each spanning a different axis of the problem space (supply vs demand, acquisition vs retention, user vs operator, short vs long term, product vs pricing vs distribution). Three instances of the same axis do not count.
- `rejected_candidates` — at least one option enumerated and rejected with a stated reason. This forces engagement with the option space rather than cherry-picking what was going to be chosen anyway.
- For diagnostic framing mode: two or more distinct causal classes (user-side, product-side, external, measurement artifact, seasonality), not two or more instances of one class.

**Validity rule.** A minor variation of a single option ("Feature A, Feature A-prime, Feature A-double-prime") is a single candidate, not three.

### 3.3 Stage 03 — Converge on Selection (L1 only)

**Purpose.** Apply Stage 01's scoring model to Stage 02's candidates, select the chosen action or portfolio, and state the sensitivity of the choice to its assumptions.

**Key outputs.**
- `scored_candidates` — every candidate from Stage 02 scored on every dimension from Stage 01, with the same weights. Not only the preferred one.
- `selected_action` — the chosen option, with a weighted score and the margin to the second-best.
- `sensitivity_or_dominance_statement` — either (i) which criterion is pivotal (removing it flips the choice), or (ii) why the preferred option dominates under any reasonable re-weighting.
- `substitution_sensitivity` — optional; explicit statement of how the selection changes under alternative scoring models.

**Validity rule.** Arbitrary numeric weights that do not bind on the enumerated options fail this stage. The selected action must dominate under the weights as written.

### 3.4 Stage 04 — Terminal Goal Frame

**Purpose.** State the terminal goal of the execution work, cleanly separated from the upstream judgment about which action to take. For L1 routes, Stage 04 inherits the selected action from Stage 03. For L2 routes, Stage 04 is where the stated problem from the user request is made concrete.

**Key outputs.**
- `terminal_goal` — an observable endpoint, stated as a state of the world, not as an activity.
- `goal_success_criteria` — metric thresholds or qualitative tests that define "done".
- `failure_modes` — what could go wrong in achieving the goal; at least two named.
- `fragility_clause` — one explicit condition under which the terminal goal would be abandoned or revised.

### 3.5 Stage 05 — Action Implementation Design

**Purpose.** Design the artifact that will embody the terminal goal. Bridges goal framing and detailed execution.

**Key outputs.**
- `artifact_solution_deliverable` — the concrete deliverable, with `artifact_type` (a deliverable-shape property that drives downstream stages), `scope`, and `acceptance_criteria`.
- `implementation_approach` — the mechanism by which the artifact will be produced.
- `assumptions_and_risks` — dependencies the design leans on; risks that could invalidate it.

### 3.6 Stage 06 — Detailed Execution Design

**Purpose.** Decompose the implementation approach into an ordered sequence of discrete execution steps.

**Key outputs.**
- `execution_steps` — an ordered list; each step has a subject, an owner (or agent), an input, an output, and a completion signal.
- `dependencies` — explicit dependencies between steps.
- `decision_log` — inline decision points encountered during design, each with the chosen direction and the rejected alternative.

### 3.7 Stage 07 — Implement

**Purpose.** Execute the detailed design. This is the stage that produces the deliverable the user asked for.

**Key outputs.**
- The deliverable itself (format-dependent; could be a document, a dataset, a code change, an analysis).
- `trace_log` — the record of what was done, with pointers back to the execution steps from Stage 06.

Stage 07 is where execution-class loops live when the workflow is running. It is also the single stage that SIMPLE_EXECUTION would otherwise have produced directly, without any of the upstream judgment apparatus.

### 3.8 Stage 08 — Render (optional)

**Purpose.** Convert the structured artifacts produced by upstream stages into narrative prose. Used when the final delivery format is expected to be a written document (a PM interview answer, a memo, a blog post, a narrative report) rather than a set of structured artifacts.

**Key outputs.**
- A single narrative prose document that preserves every judgment commitment from upstream stages (named criteria, weights, selected option, trade-offs, fragility clauses, stopping conditions) while removing structured-artifact formatting artifacts (JSON field names, headings of the form "Stage 03", bulleted enumeration that mirrors a data structure).

**Validity rule.** The rendered output must not degrade rigor relative to the structured-artifact version. Format-stripping stability (measured empirically in the paper) should show near-zero delta on every rubric dimension, confirming that the render stage changes presentation, not substance.

---

## 4. Information Flow

Each stage reads upstream artifacts explicitly. The downstream shape at a glance:

```
Stage 01 ──► Stage 02 ──► Stage 03 ──┐
                                      ├──► Stage 04 ──► Stage 05 ──► Stage 06 ──► Stage 07 ─► Stage 08*
Stage 01 ──────────────────────────── ┘

  *Stage 08 runs when narrative output is required.
  L2 routes skip 02 and 03: Stage 01 feeds Stage 04 directly.
  L3 execution requests bypass the workflow entirely via SIMPLE_EXECUTION.
```

The three architecturally critical reads:

- **Stage 04 reads Stage 03 OR Stage 01.** On L1 routes, Stage 04 receives the selected action from Stage 03 and frames its terminal goal. On L2 routes, Stage 04 receives the user-stated problem via Stage 01's problem framing and sets the terminal goal directly.

- **Stage 06 reads Stage 05.** The detailed execution design is a decomposition of the implementation approach, not a free-standing plan.

- **Stage 08 reads all upstream artifacts.** The render stage is permitted to read any artifact produced in the route; it must preserve every commitment those artifacts made.

---

## 5. L3 Anchor (Falsification Check)

For fully specified execution tasks — where problem, solution area, and constraints are all stated — the scaffold should produce output within ±0.5 points of chain-of-thought on every rubric dimension. Material lift on L3 indicates the rubric rewards process for its own sake and invalidates the instrument. This is a falsification anchor, not an evaluation of the framework.

In the V1 evaluation, the `L3` bucket clears this anchor on both raters — the scaffold adds nothing material on execution work, which is precisely the property the architecture was designed to preserve.

---

## 6. Implementation Notes

A reference implementation of the prompt text for each stage is in preparation for a v2 release. In the meantime, an implementer working from this specification should know:

- Each stage is implemented as a single LLM call with (a) the stage-specific prompt, (b) the shared orchestrator preamble, and (c) the relevant upstream artifacts inlined as context.
- Artifacts are JSON (for structured stages) or markdown (for the render stage and the Stage 07 deliverable when the deliverable is prose).
- The orchestrator preamble is shared across all stages; stage prompts are not self-contained.
- No stage call exceeds a single LLM request — the scaffold is not recursive within stages. Recursion lives in the orchestrator (CONTINUE_OBJECTIVE) and in the user-level loop across runs.
- Every run writes to a `run_outputs/{run_id}/` directory with one artifact per stage. `run_id` is `{date}-{time}-{topic}`.

A compatible implementation will reproduce the evaluation's qualitative claims (Workflow > Baseline ≈ Workflow > CoT on rubric total; Workflow ≈ Baseline ≈ CoT on L3 execution tasks; format-stripping stability). It will not reproduce bit-identical rater scores because rater calls are non-deterministic.

---

## 7. Open Questions

Explicit in the paper; restated here because they shape any re-implementation.

- **How much of the lift is attributable to specific stages vs to the workflow structure itself?** The current V1 eval treats the scaffold as atomic. A stage-level ablation is queued for follow-up work.

- **Does the scaffold generalize beyond PM judgment prompts?** The V1 corpus is PM interview prompts at Principal-band. Applied decisions across other domains (engineering architecture, equity portfolio construction, diagnostic workflows) have produced internal successes but have not been evaluated at V1 rigor. That's a Paper 2 question.

- **Is the scoring model in Stage 01 load-bearing, or could equivalent rigor be induced by stage 02/03 structure alone?** Stage 01 is cheap and high-upside; default toward running it. An A/B on Stage-01-skipped variants is on the follow-up list.

- **Does the architecture compose with process-supervision training?** Process-reward models (Lightman et al., Uesato et al.) operate at training time; the scaffold operates at inference time. The two are complementary rather than competitive, but the interaction has not been measured.
