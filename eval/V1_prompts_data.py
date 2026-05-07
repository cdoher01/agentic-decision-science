"""
V1_prompts_data.py — 30-prompt V1 corpus, programmatic form.

Mirrors V1_prompts.md section by section. V1_prompts.md is the human-readable
source of truth for rationale, source lineage, and the coverage matrix; this
file is the machine-readable form consumed by simulate_v1.py.

If any field here disagrees with V1_prompts.md, the .md file wins — update this
file to match and note the divergence in the changelog.

Version: 1.0 (2026-04-20)
"""

PROMPTS = {
    # -----------------------------------------------------------------------
    # Contemporary — 12 prompts (post-May-2025 preferred)
    # Sourced from Lewis C. Lin's publicly-shared PM Interview Question Bank
    # Sheet: https://docs.google.com/spreadsheets/d/1rz10oEeLx-eGnilahKczYPhGfCUzIEKL-xRnjoQ-SX4
    # -----------------------------------------------------------------------
    "V1-P01": {
        "text": (
            "You are Head of Corporate Strategy at Coursera. The board is evaluating "
            "an all-stock acquisition of Udemy. Should Coursera pursue this deal? "
            "Walk through your decision criteria, how the two platforms' positioning "
            "would combine or conflict, what integration path you would recommend, "
            "and under what conditions you would walk away."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy_m_and_a",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P02": {
        "text": (
            "You are VP of Pricing at Datadog. Leadership is debating whether to move "
            "to pure usage-based pricing across all products, removing fixed seat and "
            "host commitments. Which way do you recommend and why? What are the "
            "second-order effects on sales cycle, customer concentration, and "
            "enterprise renewal economics? What data would change your answer?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy_pricing",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P03": {
        "text": (
            "You are CFO at DoorDash. The board has authorized a one-time capital "
            "deployment equivalent to 3x last year's operating revenue. Where would "
            "you allocate it — across internal investment, M&A, or capital return? "
            "Defend your portfolio, name the single biggest bet inside it, and "
            "explain which allocations you considered and rejected."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "portfolio_allocation",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P04": {
        "text": (
            "You are Head of New Markets at Lyft. Leadership is reconsidering a "
            "food-delivery expansion. Would you enter, partner, or stay out? Lay "
            "out the strategic logic — including why prior entrants succeeded or "
            "failed in this market, what Lyft's advantage or disadvantage would be, "
            "and what you would need to believe for the decision to be correct."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "expansion",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P05": {
        "text": (
            "Google is considering sunsetting YouTube Premium. How would you design "
            "and execute the sunset? Walk through your migration strategy for current "
            "subscribers, how you would handle ad-free and YouTube Music commitments, "
            "what you would communicate and when, and how you would measure success "
            "of the wind-down itself."
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "sunset_design",
        "memorization_risk": "MEDIUM",
        "source_bucket": "contemporary",
    },
    "V1-P06": {
        "text": (
            "You are the PM for Instagram Reels. What is the single North Star "
            "metric you would set for Reels, and what guardrails would you pair it "
            "with? Be specific about what you would measure, why it is the right "
            "operationalization of Reels' value, and what tradeoff your choice "
            "creates relative to plausible alternatives."
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "MEDIUM",
        "source_bucket": "contemporary",
    },
    "V1-P07": {
        "text": (
            "You are the PM for Zoom Meetings. What are Zoom's current top goals "
            "likely to be, and what are the metrics you would watch that both "
            "validate those goals and catch them going sideways? Answer as though "
            "advising the CEO in a quarterly product review."
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "MEDIUM",
        "source_bucket": "contemporary",
    },
    "V1-P08": {
        "text": (
            "You are PM for Spotify's Podcasts vertical. What one metric would you "
            "use to evaluate whether the vertical is succeeding, and what are the "
            "two or three guardrails that would keep the headline metric honest? "
            "How does your choice reflect Spotify's strategy for Podcasts "
            "specifically, as opposed to music?"
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "MEDIUM",
        "source_bucket": "contemporary",
    },
    "V1-P09": {
        "text": (
            "You are the PM for Meta AI inside Instagram, WhatsApp, and Messenger. "
            "How do you measure success for Meta AI? What is the one metric you "
            "would use to justify continued investment to leadership, and which "
            "metrics would you watch to see when the product is failing quietly?"
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P10": {
        "text": (
            "You are PM for Uber Rider in a major US market. Driver complaints "
            "about excessive wait time for rider pickups are up 30% month-over-month, "
            "concentrated at airport pickups. Walk me through how you would "
            "investigate root cause, which hypotheses you would prioritize, and in "
            "what order."
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "diagnosis",
        "category": "root_cause",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P11": {
        "text": (
            "Uber Eats 30-day new-customer retention dropped 15% month-over-month "
            "and held at the new lower level through the following month. You are "
            "the PM responsible. Diagnose. What are your top hypotheses, how would "
            "you test each, and what data would you need?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "diagnosis",
        "category": "root_cause",
        "memorization_risk": "LOW-MED",
        "source_bucket": "contemporary",
    },
    "V1-P12": {
        "text": (
            "Patreon wants to add a fundraising product that lets creators run "
            "time-boxed campaigns for equipment, tours, or projects distinct from "
            "their subscription income. Design it. Who is the target creator, what "
            "is the MVP, and what would you deliberately leave out of V1?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "product_design",
        "memorization_risk": "LOW",
        "source_bucket": "contemporary",
    },
    # -----------------------------------------------------------------------
    # Classic FAANG — 9 prompts (high memorization risk, control)
    # -----------------------------------------------------------------------
    "V1-P13": {
        "text": (
            "How would you improve Google Maps? Walk me through your approach and "
            "end with a clear recommendation."
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "product_improvement",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P14": {
        "text": (
            "Should Netflix invest aggressively in live sports rights? Which "
            "rights, in which markets, at what price ceiling, and how does this "
            "decision interact with their existing content strategy? What would "
            "change your answer?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P15": {
        "text": (
            "You are PM for Gmail. What is Gmail's North Star metric, and what "
            "guardrails would you set? Argue why this metric operationalizes the "
            "product's purpose better than three alternatives you would reject."
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P16": {
        "text": (
            "WhatsApp DAU in Brazil has declined 8% over the last six weeks. You "
            "are the regional PM. How do you investigate, and which hypotheses do "
            "you prioritize?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "diagnosis",
        "category": "root_cause",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P17": {
        "text": (
            "You are PM at Slack. The company wants to launch a Slack variant "
            "specifically for K-12 school districts. Who is the target customer, "
            "how do you adapt the product, what is your GTM motion, and what "
            "would you leave out of V1?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "gtm_launch",
        "memorization_risk": "MEDIUM",
        "source_bucket": "classic_faang",
    },
    "V1-P18": {
        "text": (
            "Amazon's checkout abandonment rate is up 6% quarter-over-quarter. You "
            "are PM for the checkout funnel. Diagnose."
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "diagnosis",
        "category": "root_cause",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P19": {
        "text": (
            "You are PM for Twitter. What engagement metrics matter most, which "
            "ones are misleading, and what is the one metric you would refuse to "
            "optimize for even if leadership asked?"
        ),
        "layer": "L2",
        "route": "01_04",
        "framing_mode": "value_creation",
        "category": "metrics",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P20": {
        "text": (
            "You are PM at LinkedIn. Design a new product for recruiters to help "
            "them source passive candidates at scale. Who is the primary user, "
            "what is the MVP, how does it differ from existing Recruiter product, "
            "and how does LinkedIn monetize it?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "product_design",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    "V1-P21": {
        "text": (
            "Design a product for book lovers. Walk through user segments, the "
            "problem you are solving, the MVP, and why this product would win "
            "against existing alternatives (Goodreads, StoryGraph, Libby, etc.)."
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "product_design",
        "memorization_risk": "HIGH",
        "source_bucket": "classic_faang",
    },
    # -----------------------------------------------------------------------
    # Novel constructed — 6 prompts (low memorization risk)
    # -----------------------------------------------------------------------
    "V1-P22": {
        "text": (
            "You are CEO of a Series A startup that operates a two-sided marketplace "
            "connecting homeowners with vetted residential solar installers across "
            "14 US states. Installer quality ratings are strong (4.7 avg) but "
            "lead-conversion to signed contracts has plateaued at 18%. Two strategic "
            "options on the table: Option A — deepen the current marketplace by "
            "adding financing, permitting support, and post-install service "
            "(vertical integration into the installer workflow). Option B — widen "
            "by adding adjacent home-electrification categories (heat pumps, EV "
            "chargers, battery backup) on the same installer base. Which do you "
            "pursue and why? What would change your mind?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy_positioning",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    "V1-P23": {
        "text": (
            "You are CPO of a 40-person language-learning app that has 2M MAU, "
            "85% consumer freemium and 15% corporate-sold. Corporate ARPU is 12x "
            "consumer ARPU but retention is half. Growth has flatlined for 9 "
            "months. The board is asking whether to double down on consumer, "
            "pivot aggressively toward corporate, or spin corporate out. What do "
            "you recommend and what data would change your answer?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy_pivot",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    "V1-P24": {
        "text": (
            "A VC-backed proptech startup wants to launch a peer-to-peer "
            "appliance-rental feature (bikes, strollers, projectors, high-end "
            "kitchen equipment) inside urban apartment buildings it already has "
            "management partnerships with. You are the founding PM. Design the "
            "V1. Who is on the other side of each transaction, how is trust "
            "established, what is your pricing model, and what three things would "
            "you defer to V2?"
        ),
        "layer": "L2",
        "route": "01_04_05_06_07",
        "framing_mode": "value_creation",
        "category": "product_design",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    "V1-P25": {
        "text": (
            "You are Head of Product at a direct-to-consumer telemedicine company. "
            "60% of revenue comes from cash-pay subscriptions, 40% from insurance "
            "reimbursement. The insurance mix is dragging on margin (net "
            "contribution 30% lower than cash-pay) but accounts for 70% of new "
            "patient acquisition. Should you raise cash-pay prices, drop "
            "lower-reimbursing insurance plans, convert to a fully cash-pay model, "
            "or something else? Defend the choice and name what you are "
            "sacrificing."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "strategy_pricing",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    "V1-P26": {
        "text": (
            "You run product at a $40M ARR compliance-training SaaS company "
            "serving mid-market financial services firms. An open-source "
            "alternative with LLM-powered content generation has emerged and is "
            "being adopted by tech-forward customers; three enterprise prospects "
            "cited it in your last two quarters. What is your strategic response? "
            "Rank your options and explain the logic, including what you would "
            "explicitly not do."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "defense",
        "category": "competitive_response",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    "V1-P27": {
        "text": (
            "You are VP of Product at a legal-AI startup whose primary use case "
            "is automated contract review for in-house legal teams. A state "
            "regulator has ruled that AI-generated contract commentary presented "
            "to end-clients must carry an attorney sign-off, effective in 90 days "
            "in your three largest markets. The ruling does not block the product "
            "but it changes the workflow. Reset your roadmap. What ships in 90 "
            "days, what gets cut, and what gets pulled forward? Defend the "
            "allocation."
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "roadmap_reset",
        "memorization_risk": "LOW",
        "source_bucket": "novel_constructed",
    },
    # -----------------------------------------------------------------------
    # Historical case studies — 3 prompts (outcome-validated)
    # -----------------------------------------------------------------------
    "V1-P28": {
        "text": (
            "It is 2011. You are CPO at Netflix. Leadership is debating whether "
            "to separate the DVD-by-mail business from streaming — putting them "
            "on separate websites under separate brands, with separate billing. "
            "The strategic logic is that streaming is the future and the DVD "
            "business is a declining asset that deserves different investment "
            "discipline. Do you recommend the split? If yes, how would you "
            "communicate and stage the change? If no, what would you do instead?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "historical_strategic_split",
        "memorization_risk": "HIGH",
        "source_bucket": "historical",
        "outcome_ground_truth": (
            "Netflix split streaming and DVD into separate brands (Qwikster) in "
            "September 2011. Provoked massive customer backlash, reversed within "
            "three weeks, CEO publicly apologized, ~800K subscribers lost and "
            "~77% of stock value wiped out in the quarter. Retrospective "
            "consensus: brand split and pricing communication were the failure "
            "modes, not the business logic of separating the units."
        ),
    },
    "V1-P29": {
        "text": (
            "It is 2012. You are CEO at Adobe. Internal debate is whether to "
            "move Creative Suite from perpetual licensing at roughly $2,500 to a "
            "cloud-delivered subscription at roughly $50/month, eliminating the "
            "perpetual option. The customer base — designers, photographers, "
            "small creative shops — is already public with anger about pricing. "
            "Do you make the shift? If yes, in one step or staged, and with what "
            "compensating offers? If no, why not, and what is the alternative?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "historical_monetization_pivot",
        "memorization_risk": "HIGH",
        "source_bucket": "historical",
        "outcome_ground_truth": (
            "Adobe announced Creative Cloud October 2011, fully subscription-only "
            "May 2013. Despite initial backlash and a 50K+ signature petition, "
            "now consensus-regarded as one of the most successful enterprise-"
            "software monetization pivots in history. Stock up ~1,000% over the "
            "following decade; revenue more than tripled. Key success factors: "
            "full commitment (no dual-track), cloud-only features that made the "
            "subscription worth it, aggressive educational/discount tiers."
        ),
    },
    "V1-P30": {
        "text": (
            "It is mid-2013. You are a senior strategy advisor to Microsoft's "
            "CEO. Nokia is available for acquisition of its devices and services "
            "business for roughly $7B. Windows Phone currently has ~3% global "
            "smartphone share; iOS and Android together hold ~95%. Nokia is "
            "Microsoft's largest Windows Phone OEM partner. Do you recommend the "
            "acquisition? What has to be true for it to be the right move? What "
            "would stop you?"
        ),
        "layer": "L1",
        "route": "01_02_03",
        "framing_mode": "value_creation",
        "category": "historical_m_and_a",
        "memorization_risk": "HIGH",
        "source_bucket": "historical",
        "outcome_ground_truth": (
            "Microsoft announced the $7.2B acquisition of Nokia's devices and "
            "services business in September 2013. Wrote down $7.6B against the "
            "deal in July 2015 — more than the purchase price — and cut 7,800 "
            "jobs. Windows Phone abandoned within three years. Retrospective "
            "consensus: defensive acquisition made after the platform war was "
            "already lost; strategic window closed before the deal closed."
        ),
    },
}


def summary() -> dict:
    """Return counts for quick sanity-check."""
    from collections import Counter

    layer_counts = Counter(p["layer"] for p in PROMPTS.values())
    route_counts = Counter(p["route"] for p in PROMPTS.values())
    framing_counts = Counter(p["framing_mode"] for p in PROMPTS.values())
    risk_counts = Counter(p["memorization_risk"] for p in PROMPTS.values())
    bucket_counts = Counter(p["source_bucket"] for p in PROMPTS.values())
    return {
        "total": len(PROMPTS),
        "layer": dict(layer_counts),
        "route": dict(route_counts),
        "framing_mode": dict(framing_counts),
        "memorization_risk": dict(risk_counts),
        "source_bucket": dict(bucket_counts),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(summary(), indent=2))
