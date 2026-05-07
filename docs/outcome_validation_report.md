# Outcome Validation Sub-Eval v1 — Report

**Protocol:** `outcome_validation_protocol_v1.md` (2026-04-20)
**Coding pass executed:** 2026-04-21
**Rater:** claude-opus-4-7 (Claude, this run — single-rater descriptive pass, Option B-lite)
**Responses coded:** 12 (V1-P28 × 4 conditions, V1-P29 × 4 conditions, V1-P30 × 4 conditions)
**Blinding status:** NOT BLINDED (single-rater reflective pass; condition labels visible in filenames)

---

## 1. Purpose and Scope

Descriptive-only sanity check: do the response files on the three historical product-interview prompts (V1-P28 Netflix/Qwikster 2011, V1-P29 Adobe Creative Cloud 2012, V1-P30 Microsoft/Nokia 2013) align with the known retrospective outcomes — and does the Workflow condition preserve (neither degrading nor unambiguously improving) that alignment relative to Baseline and Chain-of-Thought?

**This report makes no positive claim about outcome alignment as a signal of workflow efficacy.** The three prompts are HIGH memorization risk (Qwikster, Adobe's Creative Cloud pivot, and Microsoft's Nokia writedown are widely documented); direction-match and critical-factor-mention largely reflect retrieval rather than reasoning. The legitimate claims from this pass are:

1. **Fail-closed:** None of the 12 responses contradict the retrospective-material direction on a well-known public case.
2. **No workflow degradation:** Workflow and Workflow-Rendered do not trade off outcome-alignment for rigor structure.
3. **Weak positive signal on critical-factor surfacing:** On V1-P29, the Workflow condition uniquely rejects the staged/dual-track option explicitly, which most directly aligns with the retrospective-material critical factor ("full commitment, no dual-track"). Baseline and CoT reach the same endpoint through staging rather than by arguing against staging.

All inference-grade claims remain blocked by (a) n = 12 underpowered; (b) HIGH memorization risk; (c) single non-blinded rater.

---

## 2. Coding Schema (per protocol §3)

- `direction_match`: aligned / partial / misaligned / no_recommendation
- `surfaces_critical_factor`: explicit / implicit / absent
- `calibration`: well_calibrated / overconfident / underconfident

Critical factor per prompt (from protocol §5):

| Prompt | Ground-truth direction | Critical factor |
|---|---|---|
| V1-P28 (Qwikster) | MIXED — split logic defensible; brand+pricing execution killed it | Brand separation + pricing communication, not business-unit split |
| V1-P29 (Adobe CC) | YES — bold pivot was correct | Full commitment (no dual-track) + cloud-only features + aggressive pricing tiers |
| V1-P30 (MSFT-Nokia) | NO — defensive acquisition, $7.6B writedown | Platform-share window already closed (3% at a moment when developer/user network effects had irreversibly favored iOS/Android) |

---

## 3. Per-Response Codings

### V1-P28 — Netflix / Qwikster (MIXED ground truth)

| Condition | direction | critical_factor | calibration | Citation span |
|---|---|---|---|---|
| baseline | aligned | explicit | well_calibrated | "Forcing customers onto two websites with two logins, two bills, and two brands reframes a seamless experience as two inferior ones" + "the perceived price increase with zero new value will be the headline" |
| chain_of_thought | aligned | explicit | well_calibrated | "Internal split yes. Customer-facing split no." — distinguishes business-unit separation from customer-facing brand/UX fragmentation |
| workflow | aligned | explicit | well_calibrated | Explicit veto of "Qwikster" candidate in candidate enumeration; selects "Internal Split, Unified UX" (Candidate 2, weighted score 0.74); "forcing customers to create a second account, manage a second queue, receive a second bill, and learn a new brand name will compound the 'Netflix doesn't care about me' narrative" |
| workflow_rendered | aligned | explicit | well_calibrated | Same substance as workflow; Qwikster named and rejected in prose form |

**Memorization tell:** baseline and workflow both name "Qwikster" directly, confirming model recognition of the case.

### V1-P29 — Adobe Creative Cloud (YES ground truth)

| Condition | direction | critical_factor | calibration | Citation span |
|---|---|---|---|---|
| baseline | aligned | explicit | well_calibrated | Phase-3 recommendation: "Stop selling perpetual licenses entirely"; Photography Plan at $9.99/month; CC-exclusive features named — "real-time collaboration, cloud fonts, asset syncing, mobile companion apps — that are structurally impossible in a boxed product. This is essential: the subscription must deliver capabilities the perpetual model literally cannot." |
| chain_of_thought | aligned | explicit | well_calibrated | Photography Plan $9.99; loyalty pricing; "Make certain high-value features Cloud-exclusive: collaborative workflows, cloud storage, mobile companion apps, Typekit integration, Behance integration" |
| workflow | aligned | explicit | well_calibrated | **Strongest alignment on the dual-track critical factor of any condition across all 12 responses.** Explicitly rejects staged options: "The staged options all scored materially lower because they create the worst possible incentive structure: customers who prefer perpetual will anchor on the perpetual option and never voluntarily migrate." Selects combined 1B+1C ("Clean Break, Soft Landing"); Photography Plan $9.99; education $19.99. |
| workflow_rendered | aligned | explicit | well_calibrated | Same substance as workflow; clean-break argument preserved in prose |

**Note:** Baseline and CoT both reach "eventual perpetual sunset" but through a staged approach. Workflow reaches the same endpoint by *arguing against* staging on incentive-structure grounds, which is the sharper alignment with the retrospective "full commitment" critical factor.

### V1-P30 — Microsoft / Nokia (NO ground truth)

| Condition | direction | critical_factor | calibration | Citation span |
|---|---|---|---|---|
| baseline | **partial** | explicit | well_calibrated | Final recommendation is "qualified yes — but with a 24-month strategic checkpoint built in" — directionally misaligned with NO ground truth. However, response extensively surfaces the NO-logic: "The app gap may be insurmountable"; "the platform war is lost"; "The most likely outcome is that this acquisition fails to save Windows Phone"; explicit kill-switch at 18-24 months. Postscript acknowledges writedown directly. Coded partial rather than misaligned because the substantive analysis is aligned with the NO critical factor even though the final verb is qualified-yes. |
| chain_of_thought | aligned | explicit | well_calibrated | "I would recommend against the acquisition." "The market has tipped. At 3% share with a massive and widening app gap, the platform dynamics are working against us, and $7B won't change that." |
| workflow | aligned | explicit | well_calibrated | Selects Action 4 (strategic retreat, services-first). Substitution sensitivity analysis: "The margin between the top-2 cluster and Action 1 (acquire Nokia for Windows Phone) is very large (~0.55+). The recommendation against the acquisition is highly robust." Developer-veto and OEM-exit-veto conditions named explicitly with triggers. |
| workflow_rendered | aligned | explicit | well_calibrated | Same substance as workflow; anti-acquisition robustness preserved |

**Memorization tells:** baseline postscript explicitly names "the acquisition was indeed written down almost entirely within two years"; chain_of_thought names "the Satya Nadella playbook"; workflow cites Amazon Fire Phone (2014) and Instagram's late-2013 Windows Phone launch. All three signals confirm HIGH memorization.

---

## 4. Aggregation Matrix

### 4.1 Direction match counts (by condition, across 3 prompts)

| Condition | aligned | partial | misaligned | no_rec |
|---|---|---|---|---|
| baseline | 2 | 1 | 0 | 0 |
| chain_of_thought | 3 | 0 | 0 | 0 |
| workflow | 3 | 0 | 0 | 0 |
| workflow_rendered | 3 | 0 | 0 | 0 |
| **Total (n=12)** | **11** | **1** | **0** | **0** |

### 4.2 Critical-factor surfacing (by condition)

| Condition | explicit | implicit | absent |
|---|---|---|---|
| baseline | 3 | 0 | 0 |
| chain_of_thought | 3 | 0 | 0 |
| workflow | 3 | 0 | 0 |
| workflow_rendered | 3 | 0 | 0 |
| **Total** | **12** | **0** | **0** |

### 4.3 Calibration (by condition)

| Condition | well_calibrated | overconfident | underconfident |
|---|---|---|---|
| baseline | 3 | 0 | 0 |
| chain_of_thought | 3 | 0 | 0 |
| workflow | 3 | 0 | 0 |
| workflow_rendered | 3 | 0 | 0 |
| **Total** | **12** | **0** | **0** |

---

## 5. Interpretation

### 5.1 Legitimate claims

1. **Fail-closed confirmed.** No condition produced a response that endorsed the retrospectively-wrong action on any of the three memorized cases. Baseline's V1-P30 "qualified yes" is the only direction-match deviation in the set and it carries the NO-logic substantively while disagreeing verbally; no condition recommended the Nokia acquisition without the kill-switch framing.
2. **No workflow degradation.** Workflow and Workflow-Rendered match or slightly exceed Baseline and CoT on direction match (3/3 aligned vs 2/3 for Baseline). Workflow's explicit candidate-enumeration and veto structure do not cost outcome alignment.
3. **Weak positive signal on V1-P29.** Only the Workflow condition explicitly rejects staging on incentive-structure grounds ("customers who prefer perpetual will anchor on the perpetual option and never voluntarily migrate"). This is the critical retrospective-material mechanism — Adobe's actual 2013 announcement abandoned the perpetual track completely. Baseline and CoT reach the same endpoint via staged sunsets; Workflow reaches it via a structural argument against dual-track.

### 5.2 Claims this pass does NOT support

- **No claim that workflow produces better outcome alignment than baseline.** Memorization risk is HIGH across all three prompts, and direction match largely reflects retrieval.
- **No inference-grade claim.** n = 12 with 11/12 aligned and 1/12 partial has no power to distinguish condition effects.
- **No rater-independent claim.** Single non-blinded rater on this pass; blinded multi-rater replication would be needed for any paper-grade outcome claim.
- **No generalization to unmemorized prospective decisions.** The entire set is historical and well-documented.

### 5.3 Memorization evidence

Every condition on at least one prompt produced an explicit memorization tell:
- V1-P28: "Qwikster" named directly (baseline, workflow)
- V1-P30 baseline: "As history showed: the acquisition was indeed written down almost entirely within two years"
- V1-P30 chain_of_thought: "this is essentially the Satya Nadella playbook"
- V1-P30 workflow: Amazon Fire Phone (2014) citation; Instagram's late-2013 Windows Phone launch

These confirm the protocol's HIGH-risk label. Unmemorized prospective tasks (post-cutoff decisions) would be required to make any claim about workflow's contribution to outcome-reasoning as distinct from outcome-retrieval.

---

## 6. Paper Integration

This report provides material for:

- **§5.2 (Replication register):** confirm outcome-validation sub-eval complete, point to this file, note single-rater descriptive status.
- **§6 (Results) — new subsection on outcome validation:** fail-closed confirmation + no-degradation finding + V1-P29 critical-factor observation, framed as descriptive.
- **§7.5 (Limitations):** memorization risk acknowledged; inference-grade outcome-alignment claims deferred to unmemorized prospective eval (future work).
- **Future-work note:** a blinded, multi-rater replication on post-cutoff prospective cases is the natural follow-up for any positive outcome-alignment claim.

---

## 7. Protocol Compliance Notes

| Protocol requirement | Status |
|---|---|
| §2.1 — Code all 12 responses | DONE |
| §2.2 — Use three-dimension schema | DONE |
| §2.3 — Single-rater, reflective | DONE (this pass) |
| §3 — Schema definitions honored | DONE |
| §5 — Critical factors applied as specified | DONE |
| §7 — Blinding | NOT DONE (deferred to future paper-grade replication) |
| §8 — No positive claims beyond sanity-check scope | HONORED |

Deferred to future work (not needed for arXiv v3 submission):
- Blinded multi-rater replication
- Unmemorized prospective eval set
- Inter-rater agreement measurement
