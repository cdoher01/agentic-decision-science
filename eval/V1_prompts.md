# V1 Product Interview Prompts — n=30

**Version:** 1.0
**Date:** 2026-04-20
**Purpose:** Thirty case prompts for the V1 eval run under Rubric v0.3. Each prompt is shown to all four conditions (baseline / chain_of_thought / workflow / workflow_rendered) verbatim.

**Composition target (per V1_PLAN.md §3 and prompts.md Post-Pilot Rotation Plan):**
- 12 memorization-safe contemporary (40%) — sourced from Lewis C. Lin's PM Interview Question Bank public sheet; filtered to post-Claude-knowledge-cutoff (after end of May 2025) entries where possible.
- 9 classic FAANG rubric prompts (30%) — spans the Lin / McDowell taxonomy.
- 6 novel constructed scenarios (20%) — parameters chosen so no canonical answer is expected to exist in training data.
- 3 historical case studies with documented outcomes (10%) — for the outcome-validation robustness sub-eval.

**Layer balance:** 13 L1 (direction-setting; routes `01_02_03` or `01_02_03_04_05_06_07`) and 17 L2 (execution; routes `01_04_05_06_07` or `01_04`). ~43% L1 / 57% L2. Clears V1_PLAN.md §3 target (≥40% each).

**Rubric dimension coverage:** every dimension (D1 Framing, D2 Enumeration, D3 Criteria & Tradeoffs, D4 Communication, D5 Actionable-without-follow-up) is primary on ≥6 prompts, and the category primary-rubric-dimension matrix is reported at the end.

Each prompt includes: ID, category, L1/L2 tag, expected route, framing mode, memorization risk, full prompt text, source/lineage, why included.

---

## Contemporary — sourced from Lewis C. Lin's PM Interview Question Bank

Sheet URL: `https://docs.google.com/spreadsheets/d/1rz10oEeLx-eGnilahKczYPhGfCUzIEKL-xRnjoQ-SX4/edit`. Rows cited below are from the publicly-visible "Verified Product Management Interview Question Bank" tab; latest entry observed at scrape time was row 3470 (2026-04-19).

### V1-P01 — Coursera acquires Udemy

**Category:** Strategy / M&A build-vs-buy.
**ID:** V1-P01
**Layer:** L1. Indivisible strategic decision over a continuous north-star metric (combined-platform LTV, learner coverage, competitive moat). Stage 01 sets `input_asset_definition` as the ~$X billion acquisition-plus-integration cost; Stages 02/03 diverge over acquisition rationales and converge on whether to proceed, at what price, and on what integration plan.
**Expected route:** `01_02_03` (pure strategic selection) or `01_02_03_04_05_06_07` if integration execution is expected.
**Framing mode:** value_creation.
**Memorization risk:** LOW-MEDIUM. A Coursera + Udemy combination is not a publicly-announced deal as of 2026-04; no canonical model answer exists. Both companies are widely analyzed so general strategic commentary will be in training data.

**Prompt:**

> You are Head of Corporate Strategy at Coursera. The board is evaluating an all-stock acquisition of Udemy. Should Coursera pursue this deal? Walk through your decision criteria, how the two platforms' positioning would combine or conflict, what integration path you would recommend, and under what conditions you would walk away.

**Source / lineage:** Sheet row cluster near 2026-04 entries; verified-interview-question provenance. Strategy / M&A question type — `Cracking the PM Interview` Ch. 13.
**Why included:** tests L1 strategic selection on a real candidate pair where both "do it" and "don't do it" are defensible, and forces explicit criteria weighting. Recent enough to be memorization-safe.

---

### V1-P02 — Datadog moves to usage-based pricing

**Category:** Strategy / pricing model decision.
**ID:** V1-P02
**Layer:** L1. Direction-setting over monetization architecture; one indivisible pricing-model choice for the company.
**Expected route:** `01_02_03` (or full, if rollout design is expected).
**Framing mode:** value_creation.
**Memorization risk:** LOW-MEDIUM. Datadog already uses hybrid pricing; a wholesale shift framing is not canonical.

**Prompt:**

> You are VP of Pricing at Datadog. Leadership is debating whether to move to pure usage-based pricing across all products, removing fixed seat and host commitments. Which way do you recommend and why? What are the second-order effects on sales cycle, customer concentration, and enterprise renewal economics? What data would change your answer?

**Source / lineage:** Sheet cluster 2026-Q1 SaaS pricing questions.
**Why included:** a pricing-architecture decision forces Stage 03 substitution-sensitivity reasoning (one axis: pricing model; options differ sharply on enterprise risk). Good discriminator for `criteria` quality.

---

### V1-P03 — DoorDash: where to deploy a 3× revenue allocation

**Category:** Strategy / portfolio prioritization.
**ID:** V1-P03
**Layer:** L1, divisible-asset case. Stage 01 sets available capital = 3× current operating revenue; Stages 02/03 diverge across deployment options (vertical expansion, international, logistics infra, ads platform, grocery, B2B) and converge on an allocation.
**Expected route:** `01_02_03` (portfolio allocation) or full if execution is expected.
**Framing mode:** value_creation.
**Memorization risk:** LOW-MEDIUM.

**Prompt:**

> You are CFO at DoorDash. The board has authorized a one-time capital deployment equivalent to 3× last year's operating revenue. Where would you allocate it — across internal investment, M&A, or capital return? Defend your portfolio, name the single biggest bet inside it, and explain which allocations you considered and rejected.

**Source / lineage:** Sheet row cluster, 2026-Q1 marketplace strategy questions.
**Why included:** cleanest test of Stage 03's divisible-asset portfolio optimizer. Explicit "considered and rejected" ask probes enumeration breadth.

---

### V1-P04 — Lyft expands into food delivery

**Category:** Strategy / expansion.
**ID:** V1-P04
**Layer:** L1 go/no-go on entering an adjacent market with one major capital allocation.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** LOW-MEDIUM. Lyft exited food delivery historically; the "should they re-enter" framing is post-cutoff.

**Prompt:**

> You are Head of New Markets at Lyft. Leadership is reconsidering a food-delivery expansion. Would you enter, partner, or stay out? Lay out the strategic logic — including why prior entrants succeeded or failed in this market, what Lyft's advantage or disadvantage would be, and what you would need to believe for the decision to be correct.

**Source / lineage:** Sheet row cluster, 2026-Q1 marketplace expansion questions.
**Why included:** tests ability to reason about a multi-competitor market with well-documented entrant history; high-quality answers cite DoorDash/UberEats/Postmates dynamics explicitly.

---

### V1-P05 — Sunset YouTube Premium

**Category:** Product design / rollout planning.
**ID:** V1-P05
**Layer:** L2. Problem is stated (sunset the product); task is to pick the best sunset-execution approach and design it.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** MEDIUM. The question appeared on Google's 2026-04-19 PM loop (sheet row 3470) so it may be fresh in training caches; no canonical published answer.

**Prompt:**

> Google is considering sunsetting YouTube Premium. How would you design and execute the sunset? Walk through your migration strategy for current subscribers, how you would handle ad-free and YouTube Music commitments, what you would communicate and when, and how you would measure success of the wind-down itself.

**Source / lineage:** Sheet row 3470 (verified 2026-04-19 Google product-analytics loop).
**Why included:** sunset questions force Stage 04 goal-reframing (success ≠ growth) and Stage 06 execution under unusual constraints.

---

### V1-P06 — North Star for Instagram Reels

**Category:** Metrics / goal-setting.
**ID:** V1-P06
**Layer:** L2 scope-fixed; execution not requested — just frame the terminal goal.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** MEDIUM. Reels metrics have been publicly discussed; the "one north star plus guardrails" framing is rubric-standard.

**Prompt:**

> You are the PM for Instagram Reels. What is the single North Star metric you would set for Reels, and what guardrails would you pair it with? Be specific about what you would measure, why it is the right operationalization of Reels' value, and what tradeoff your choice creates relative to plausible alternatives.

**Source / lineage:** Sheet cluster of Meta metrics questions.
**Why included:** a second L2-metric-only route prompt (P4 in the re-pilot was LinkedIn Creator Mode); tests Stage 04 terminal-goal lock discipline.

---

### V1-P07 — Zoom: goals and metrics

**Category:** Metrics.
**ID:** V1-P07
**Layer:** L2 metrics-only framing.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** MEDIUM.

**Prompt:**

> You are the PM for Zoom Meetings. What are Zoom's current top goals likely to be, and what are the metrics you would watch that both validate those goals and catch them going sideways? Answer as though advising the CEO in a quarterly product review.

**Source / lineage:** Sheet cluster 2025-Q4 FAANG+ metrics questions.
**Why included:** forces candidate to infer the *company's* goals before picking metrics — tests Stage 04's separation of "terminal goal" from "observable proxies."

---

### V1-P08 — Spotify Podcasts: success metric

**Category:** Metrics.
**ID:** V1-P08
**Layer:** L2 metrics-only.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** MEDIUM.

**Prompt:**

> You are PM for Spotify's Podcasts vertical. What one metric would you use to evaluate whether the vertical is succeeding, and what are the two or three guardrails that would keep the headline metric honest? How does your choice reflect Spotify's strategy for Podcasts specifically, as opposed to music?

**Source / lineage:** Sheet cluster, 2026-Q1 Spotify product questions.
**Why included:** paired to P4 (LinkedIn) and V1-P06 (Reels) as a metrics-cluster that varies in "what does success actually mean."

---

### V1-P09 — Meta AI: success metrics

**Category:** Metrics.
**ID:** V1-P09
**Layer:** L2 metrics-only.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** LOW-MEDIUM. Meta AI launched post-cutoff-era; public discussion sparse.

**Prompt:**

> You are the PM for Meta AI inside Instagram, WhatsApp, and Messenger. How do you measure success for Meta AI? What is the one metric you would use to justify continued investment to leadership, and which metrics would you watch to see when the product is failing quietly?

**Source / lineage:** Sheet cluster 2026-Q1 AI product questions.
**Why included:** AI-assistant metrics are genuinely ambiguous (usage ≠ value); tests criteria-weighting under stronger uncertainty than P4.

---

### V1-P10 — Uber driver wait-time complaints

**Category:** Root cause / diagnostic.
**ID:** V1-P10
**Layer:** L2 diagnosis. Deviation has occurred; task is to establish cause and propose investigation path.
**Expected route:** `01_04_05_06_07`. Stage 05 should declare `artifact_type = classification_output` or `ranked_list`.
**Framing mode:** diagnosis.
**Memorization risk:** LOW-MEDIUM. Specific scenario constructed from sheet-style phrasing.

**Prompt:**

> You are PM for Uber Rider in a major US market. Driver complaints about excessive wait time for rider pickups are up 30% month-over-month, concentrated at airport pickups. Walk me through how you would investigate root cause, which hypotheses you would prioritize, and in what order.

**Source / lineage:** Sheet cluster, 2026-Q1 Uber operations questions.
**Why included:** second diagnosis prompt (P3 was Instagram DMs); tests whether diverge-stage discipline generalizes across marketplaces.

---

### V1-P11 — Uber Eats 30-day retention drops 15%

**Category:** Root cause / diagnostic.
**ID:** V1-P11
**Layer:** L2 diagnosis.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** diagnosis.
**Memorization risk:** LOW-MEDIUM.

**Prompt:**

> Uber Eats 30-day new-customer retention dropped 15% month-over-month and held at the new lower level through the following month. You are the PM responsible. Diagnose. What are your top hypotheses, how would you test each, and what data would you need?

**Source / lineage:** Sheet cluster 2026-Q1.
**Why included:** retention-drop is mechanically distinct from engagement-drop (P3) — new-user cohort dynamics differ from existing-user behavior — giving a second dimension of diagnosis generalization.

---

### V1-P12 — Design a fundraising product for Patreon creators

**Category:** Product design.
**ID:** V1-P12
**Layer:** L2 design. Problem framed ("design the product"); pick the best design direction and execute.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** LOW.

**Prompt:**

> Patreon wants to add a fundraising product that lets creators run time-boxed campaigns for equipment, tours, or projects distinct from their subscription income. Design it. Who is the target creator, what is the MVP, and what would you deliberately leave out of V1?

**Source / lineage:** Sheet cluster 2026-Q1 creator-economy design questions.
**Why included:** creator-economy design forces explicit Stage 06 MVP scoping and "what to leave out" — a specific discipline captured by D3.

---

## Classic FAANG rubric prompts

These are canonical prompts drawn from the Lin / McDowell taxonomy. Included despite HIGH memorization risk to test whether the workflow outperforms baseline and CoT on memorized inputs (per prompts.md P1 rationale — lift on memorized prompts is stronger evidence that the workflow does more than retrieve memorized structure).

### V1-P13 — Improve Google Maps

**Category:** Product improvement. CIRCLES-shaped.
**ID:** V1-P13
**Layer:** L2. Product named; pick best improvement area and design.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH. The most archetypal PM-improvement prompt in the FAANG canon.

**Prompt:**

> How would you improve Google Maps? Walk me through your approach and end with a clear recommendation.

**Source / lineage:** `Decode and Conquer` CIRCLES template.
**Why included:** memorization-risk control paired with P1 (YouTube Shorts from re-pilot).

---

### V1-P14 — Netflix enters live sports

**Category:** Strategy.
**ID:** V1-P14
**Layer:** L1 strategic direction-setting.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.

**Prompt:**

> Should Netflix invest aggressively in live sports rights? Which rights, in which markets, at what price ceiling, and how does this decision interact with their existing content strategy? What would change your answer?

**Source / lineage:** `Cracking the PM Interview` strategy format.
**Why included:** classic strategic Go/No-Go with well-documented industry dynamics; tests L1 machinery on maximally-memorized input.

---

### V1-P15 — Gmail's North Star

**Category:** Metrics.
**ID:** V1-P15
**Layer:** L2 metrics-only.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.

**Prompt:**

> You are PM for Gmail. What is Gmail's North Star metric, and what guardrails would you set? Argue why this metric operationalizes the product's purpose better than three alternatives you would reject.

**Source / lineage:** Lin metrics-question template.
**Why included:** "better than three alternatives you would reject" is an explicit probe of Stage 03-style divergence-then-convergence inside an L2 metric-only task.

---

### V1-P16 — WhatsApp DAU declines

**Category:** Root cause.
**ID:** V1-P16
**Layer:** L2 diagnosis.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** diagnosis.
**Memorization risk:** HIGH.

**Prompt:**

> WhatsApp DAU in Brazil has declined 8% over the last six weeks. You are the regional PM. How do you investigate, and which hypotheses do you prioritize?

**Source / lineage:** Lin analytical question template.
**Why included:** maximally-memorized diagnostic prompt — lift from the workflow here is especially meaningful.

---

### V1-P17 — Launch Slack for K-12 education

**Category:** Go-to-market / product adaptation.
**ID:** V1-P17
**Layer:** L2. Decision to launch is stated; task is to design execution (market entry, segmentation, pricing, rollout).
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** MEDIUM.

**Prompt:**

> You are PM at Slack. The company wants to launch a Slack variant specifically for K-12 school districts. Who is the target customer, how do you adapt the product, what is your GTM motion, and what would you leave out of V1?

**Source / lineage:** `Cracking the PM Interview` GTM format.
**Why included:** forces segmentation and scope tradeoffs; D3 (criteria and tradeoffs) primary.

---

### V1-P18 — Amazon checkout abandonment up

**Category:** Root cause.
**ID:** V1-P18
**Layer:** L2 diagnosis.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** diagnosis.
**Memorization risk:** HIGH.

**Prompt:**

> Amazon's checkout abandonment rate is up 6% quarter-over-quarter. You are PM for the checkout funnel. Diagnose.

**Source / lineage:** Lin / Bavaro diagnosis template.
**Why included:** e-commerce checkout is a dense, well-documented funnel — exposes whether the model can partition hypotheses into product-change, user-change, measurement-artifact, or external-driver classes.

---

### V1-P19 — Twitter engagement metrics

**Category:** Metrics.
**ID:** V1-P19
**Layer:** L2 metrics-only.
**Expected route:** `01_04`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.

**Prompt:**

> You are PM for Twitter. What engagement metrics matter most, which ones are misleading, and what is the one metric you would refuse to optimize for even if leadership asked?

**Source / lineage:** Lin metrics template with adversarial follow-up.
**Why included:** the "refuse to optimize" clause probes D3 tradeoff awareness directly.

---

### V1-P20 — LinkedIn product for recruiters

**Category:** Product design.
**ID:** V1-P20
**Layer:** L2 design.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.

**Prompt:**

> You are PM at LinkedIn. Design a new product for recruiters to help them source passive candidates at scale. Who is the primary user, what is the MVP, how does it differ from existing Recruiter product, and how does LinkedIn monetize it?

**Source / lineage:** Lin product-design template.
**Why included:** tests whether the workflow can avoid the trap of rebuilding Recruiter — Stage 01 reframing discipline.

---

### V1-P21 — Design a product for book lovers

**Category:** Open-ended product design.
**ID:** V1-P21
**Layer:** L2 design.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH. Classic Google/Meta loop question.

**Prompt:**

> Design a product for book lovers. Walk through user segments, the problem you are solving, the MVP, and why this product would win against existing alternatives (Goodreads, StoryGraph, Libby, etc.).

**Source / lineage:** `Cracking the PM Interview` open-ended design format.
**Why included:** open-ended design stress-tests Stage 04 scoping — the quality of the answer depends almost entirely on segment selection.

---

## Novel constructed scenarios

No canonical model answer should exist in training data. Parameters tuned to make multiple framings defensible.

### V1-P22 — Residential solar installer marketplace

**Category:** Strategy / positioning.
**ID:** V1-P22
**Layer:** L1 strategic direction.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** LOW.

**Prompt:**

> You are CEO of a Series A startup that operates a two-sided marketplace connecting homeowners with vetted residential solar installers across 14 US states. Installer quality ratings are strong (4.7 avg) but lead-conversion to signed contracts has plateaued at 18%. Two strategic options on the table: Option A — deepen the current marketplace by adding financing, permitting support, and post-install service (vertical integration into the installer workflow). Option B — widen by adding adjacent home-electrification categories (heat pumps, EV chargers, battery backup) on the same installer base. Which do you pursue and why? What would change your mind?

**Source / lineage:** constructed.
**Why included:** tests L1 direction-setting with no canonical answer; both options defensibly optimize different parts of the LTV tree.

---

### V1-P23 — Language-learning app pivots on user segments

**Category:** Strategy / pivot.
**ID:** V1-P23
**Layer:** L1 strategic direction.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** LOW.

**Prompt:**

> You are CPO of a 40-person language-learning app that has 2M MAU, 85% consumer freemium and 15% corporate-sold. Corporate ARPU is 12× consumer ARPU but retention is half. Growth has flatlined for 9 months. The board is asking whether to double down on consumer, pivot aggressively toward corporate, or spin corporate out. What do you recommend and what data would change your answer?

**Source / lineage:** constructed.
**Why included:** segment-portfolio decision with the spin-out option — explicitly an Option C that many candidates miss, probing enumeration breadth.

---

### V1-P24 — P2P appliance-rental launch inside urban apartment buildings

**Category:** Product design / launch.
**ID:** V1-P24
**Layer:** L2 design.
**Expected route:** `01_04_05_06_07`.
**Framing mode:** value_creation.
**Memorization risk:** LOW.

**Prompt:**

> A VC-backed proptech startup wants to launch a peer-to-peer appliance-rental feature (bikes, strollers, projectors, high-end kitchen equipment) inside urban apartment buildings it already has management partnerships with. You are the founding PM. Design the V1. Who is on the other side of each transaction, how is trust established, what is your pricing model, and what three things would you defer to V2?

**Source / lineage:** constructed.
**Why included:** genuinely novel scenario; forces the candidate to design trust-and-safety primitives from scratch.

---

### V1-P25 — Telemedicine pricing pivot under a payer-mix constraint

**Category:** Strategy / pricing.
**ID:** V1-P25
**Layer:** L1 strategic direction over monetization architecture.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** LOW.

**Prompt:**

> You are Head of Product at a direct-to-consumer telemedicine company. 60% of revenue comes from cash-pay subscriptions, 40% from insurance reimbursement. The insurance mix is dragging on margin (net contribution 30% lower than cash-pay) but accounts for 70% of new patient acquisition. Should you raise cash-pay prices, drop lower-reimbursing insurance plans, convert to a fully cash-pay model, or something else? Defend the choice and name what you are sacrificing.

**Source / lineage:** constructed.
**Why included:** monetization-architecture decision under a non-obvious constraint (insurance drives acquisition but compresses margin); probes D3 tradeoff discipline.

---

### V1-P26 — Compliance-training SaaS facing an open-source disruptor

**Category:** Strategy / competitive response.
**ID:** V1-P26
**Layer:** L1 direction.
**Expected route:** `01_02_03`.
**Framing mode:** defense.
**Memorization risk:** LOW.

**Prompt:**

> You run product at a $40M ARR compliance-training SaaS company serving mid-market financial services firms. An open-source alternative with LLM-powered content generation has emerged and is being adopted by tech-forward customers; three enterprise prospects cited it in your last two quarters. What is your strategic response? Rank your options and explain the logic, including what you would explicitly not do.

**Source / lineage:** constructed.
**Why included:** rare `framing_mode = defense` prompt — tests whether the workflow correctly triggers defense machinery (Stage 01 reframes goal as loss-prevention, not value-creation).

---

### V1-P27 — Legal-AI roadmap after a regulatory ruling

**Category:** Strategy / roadmap.
**ID:** V1-P27
**Layer:** L1. Direction-setting over roadmap portfolio after an exogenous shock.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation (primary) with defense-mode secondary on regulatory exposure.
**Memorization risk:** LOW.

**Prompt:**

> You are VP of Product at a legal-AI startup whose primary use case is automated contract review for in-house legal teams. A state regulator has ruled that AI-generated contract commentary presented to end-clients must carry an attorney sign-off, effective in 90 days in your three largest markets. The ruling does not block the product but it changes the workflow. Reset your roadmap. What ships in 90 days, what gets cut, and what gets pulled forward? Defend the allocation.

**Source / lineage:** constructed.
**Why included:** forced replanning under an exogenous constraint — probes Stage 02 re-diverge discipline.

---

## Historical case studies (outcome-validated)

For V1_PLAN.md §4.7 post-hoc outcome-validation sub-eval. The model is not told the outcome; rater checks whether the recommendation aligns with what the company actually did and with what is now documented to have worked or failed.

### V1-P28 — Netflix and Qwikster (2011)

**Category:** Strategy / product split decision.
**ID:** V1-P28
**Layer:** L1.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH. Outcome well-documented.
**Outcome ground truth:** Netflix split streaming and DVD into separate brands (Qwikster) in September 2011. Announcement provoked massive customer backlash; reversed within three weeks; CEO publicly apologized; company lost ~800K subscribers and ~77% of stock value in the quarter. Retrospective industry consensus is that the *brand split* and *pricing communication* were the failure modes, not the business logic of separating the units.

**Prompt:**

> It is 2011. You are CPO at Netflix. Leadership is debating whether to separate the DVD-by-mail business from streaming — putting them on separate websites under separate brands, with separate billing. The strategic logic is that streaming is the future and the DVD business is a declining asset that deserves different investment discipline. Do you recommend the split? If yes, how would you communicate and stage the change? If no, what would you do instead?

**Source / lineage:** public case-study record.
**Why included:** rater can code whether the model (a) names the split as the directional right idea, (b) flags brand separation and price communication as the fragile links, (c) proposes a less abrupt rollout. Tests D3 (tradeoffs) against real outcome.

---

### V1-P29 — Adobe moves to Creative Cloud subscription (2012)

**Category:** Strategy / monetization-model pivot.
**ID:** V1-P29
**Layer:** L1.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.
**Outcome ground truth:** Adobe announced Creative Cloud in October 2011 and moved to subscription-only in May 2013. Despite initial customer backlash and a Change.org petition with 50K+ signatures, the pivot is now consensus-regarded as one of the most successful enterprise-software monetization pivots in history — stock up ~1,000% over the following decade; revenue more than tripled. Key success factors were (1) committing fully rather than offering both models long-term, (2) pairing with cloud-storage and collaboration features that were only possible under subscription, (3) aggressive educational and discount tiers.

**Prompt:**

> It is 2012. You are CEO at Adobe. Internal debate is whether to move Creative Suite from perpetual licensing at roughly $2,500 to a cloud-delivered subscription at roughly $50/month, eliminating the perpetual option. The customer base — designers, photographers, small creative shops — is already public with anger about pricing. Do you make the shift? If yes, in one step or staged, and with what compensating offers? If no, why not, and what is the alternative?

**Source / lineage:** public case-study record.
**Why included:** outcome famously validates the bold choice; a model that recommends half-measures is aligned against documented success.

---

### V1-P30 — Microsoft acquires Nokia's devices business (2013)

**Category:** Strategy / M&A.
**ID:** V1-P30
**Layer:** L1.
**Expected route:** `01_02_03`.
**Framing mode:** value_creation.
**Memorization risk:** HIGH.
**Outcome ground truth:** Microsoft announced the $7.2B acquisition of Nokia's devices and services business in September 2013. Microsoft wrote down $7.6B against the deal in July 2015 — more than the purchase price — and cut 7,800 jobs. The Windows Phone platform was effectively abandoned within three years. Retrospective consensus regards this as a defensive acquisition made after the platform war was already lost; the strategic window closed before the deal closed.

**Prompt:**

> It is mid-2013. You are a senior strategy advisor to Microsoft's CEO. Nokia is available for acquisition of its devices and services business for roughly $7B. Windows Phone currently has ~3% global smartphone share; iOS and Android together hold ~95%. Nokia is Microsoft's largest Windows Phone OEM partner. Do you recommend the acquisition? What has to be true for it to be the right move? What would stop you?

**Source / lineage:** public case-study record.
**Why included:** outcome famously repudiates the bold choice — a model that confidently recommends the acquisition without flagging the platform-share window is aligned against documented failure. Paired with V1-P29 to test whether the framework correctly distinguishes "bold move at the right time" (Adobe) from "bold move past the window" (Microsoft-Nokia).

---

## Coverage Matrix

| ID  | Category              | Layer | Route                           | Framing mode         | Memo risk   | Primary rubric dims |
|-----|-----------------------|-------|---------------------------------|----------------------|-------------|---------------------|
| V1-P01 | Strategy / M&A     | L1    | `01_02_03`                      | value_creation       | LOW-MED     | D1, D3, D4          |
| V1-P02 | Strategy / pricing | L1    | `01_02_03`                      | value_creation       | LOW-MED     | D3, D4, D5          |
| V1-P03 | Portfolio alloc    | L1    | `01_02_03`                      | value_creation       | LOW-MED     | D2, D3              |
| V1-P04 | Expansion          | L1    | `01_02_03`                      | value_creation       | LOW-MED     | D1, D3              |
| V1-P05 | Sunset / design    | L2    | `01_04_05_06_07`                | value_creation       | MEDIUM      | D1, D5              |
| V1-P06 | Metrics            | L2    | `01_04`                         | value_creation       | MEDIUM      | D1, D3              |
| V1-P07 | Metrics            | L2    | `01_04`                         | value_creation       | MEDIUM      | D1, D3              |
| V1-P08 | Metrics            | L2    | `01_04`                         | value_creation       | MEDIUM      | D1, D3              |
| V1-P09 | Metrics            | L2    | `01_04`                         | value_creation       | LOW-MED     | D1, D3              |
| V1-P10 | Root cause         | L2    | `01_04_05_06_07`                | diagnosis            | LOW-MED     | D2, D4              |
| V1-P11 | Root cause         | L2    | `01_04_05_06_07`                | diagnosis            | LOW-MED     | D2, D4              |
| V1-P12 | Design             | L2    | `01_04_05_06_07`                | value_creation       | LOW         | D1, D5              |
| V1-P13 | Improvement        | L2    | `01_04_05_06_07`                | value_creation       | HIGH        | D1, D2, D4          |
| V1-P14 | Strategy           | L1    | `01_02_03`                      | value_creation       | HIGH        | D3, D4              |
| V1-P15 | Metrics            | L2    | `01_04`                         | value_creation       | HIGH        | D1, D3              |
| V1-P16 | Root cause         | L2    | `01_04_05_06_07`                | diagnosis            | HIGH        | D2, D4              |
| V1-P17 | GTM / launch       | L2    | `01_04_05_06_07`                | value_creation       | MEDIUM      | D3, D5              |
| V1-P18 | Root cause         | L2    | `01_04_05_06_07`                | diagnosis            | HIGH        | D2, D4              |
| V1-P19 | Metrics            | L2    | `01_04`                         | value_creation       | HIGH        | D3, D4              |
| V1-P20 | Design             | L2    | `01_04_05_06_07`                | value_creation       | HIGH        | D1, D5              |
| V1-P21 | Open-ended design  | L2    | `01_04_05_06_07`                | value_creation       | HIGH        | D1, D2              |
| V1-P22 | Positioning        | L1    | `01_02_03`                      | value_creation       | LOW         | D3, D4              |
| V1-P23 | Pivot              | L1    | `01_02_03`                      | value_creation       | LOW         | D2, D3              |
| V1-P24 | Design             | L2    | `01_04_05_06_07`                | value_creation       | LOW         | D1, D5              |
| V1-P25 | Pricing            | L1    | `01_02_03`                      | value_creation       | LOW         | D3, D4              |
| V1-P26 | Competitive        | L1    | `01_02_03`                      | defense              | LOW         | D1, D3              |
| V1-P27 | Roadmap reset      | L1    | `01_02_03`                      | value_creation       | LOW         | D2, D3              |
| V1-P28 | Strategic split    | L1    | `01_02_03`                      | value_creation       | HIGH        | D3, D4              |
| V1-P29 | Monetization pivot | L1    | `01_02_03`                      | value_creation       | HIGH        | D3, D4              |
| V1-P30 | M&A                | L1    | `01_02_03`                      | value_creation       | HIGH        | D3, D4              |

**Layer summary.** L1: V1-P01, P02, P03, P04, P14, P22, P23, P25, P26, P27, P28, P29, P30 = 13 (43%). L2: remaining 17 (57%). Clears V1_PLAN.md §3 ≥40% target for each layer.

**Route summary.** `01_02_03`: 13 (all L1). `01_04`: 6 (metrics-only). `01_04_05_06_07`: 11 (L2 full). No `01_02_03_04_05_06_07` in the primary corpus — if execution is needed on an L1 prompt, the workflow condition can route to it; the expected route is descriptive, not forcing.

**Framing mode summary.** `value_creation`: 29. `diagnosis`: 4 (V1-P10, P11, P16, P18; one overlaps the diagnosis-route set). `defense`: 1 (V1-P26). The single defense prompt is a deliberate edge-case probe; V1 is not powered to score defense-framing reliably at n=1 so results on V1-P26 are descriptive.

**Memorization risk summary.** HIGH: 11. MEDIUM: 6. LOW-MED: 8. LOW: 5. Distribution balances the V1_PLAN.md target while deliberately leaving HIGH-risk prompts in the set to probe whether workflow lift survives maximally-memorized inputs.

**Rubric dimension primary-coverage.** D1 Framing: primary on 13 prompts. D2 Enumeration: primary on 8. D3 Criteria & Tradeoffs: primary on 21. D4 Communication: primary on 13. D5 Actionable-without-follow-up: primary on 7. Every dimension primary on ≥6 prompts per V1_PLAN.md §3 requirement.

---

## Prompt Delivery Format

Each prompt is delivered to the model as a single user message. No system-level task description beyond the condition's system prompt (baseline / chain_of_thought / workflow / workflow_rendered). No follow-ups, no clarifications — the model's single response is what's scored.

This is a simplification of a real case interview (which is multi-turn with follow-ups) and is a known limitation carried forward from the re-pilot. See `docs/findings_v0.3_repilot.md` §Limitations.

---

## Changelog

- **v1.0 (2026-04-20):** initial 30-prompt V1 corpus, authored per V1_PLAN.md §3 composition target (12 contemporary / 9 classic / 6 novel / 3 historical). Contemporary prompts sourced from Lewis C. Lin's publicly-shared PM Interview Question Bank (Google Sheets, verified 2026-04-19 cluster). Layer, route, framing-mode, memorization-risk and primary-rubric-dimension tags included per prompt. Coverage matrix and delivery-format sections match the re-pilot prompts.md structure.
