#!/usr/bin/env python3
"""
Build paper-v3 figures from V1 dual-rater JSON outputs.

Outputs three PNGs into publications/figures/:
  fig1_headline_bars.png       — per-condition mean rubric total, both raters, ceiling line
  fig2_per_dimension.png       — D1-D5 small multiples, 4 conditions × 2 raters
  fig3_cross_rater_scatter.png — cell-level (n=600) scatter, primary vs cross-lab, ≥2 residual highlighted
"""
import json
import os
from collections import defaultdict
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO_ROOT = Path(__file__).resolve().parent.parent
EVAL_DIR = REPO_ROOT / "eval" / "rater_outputs"
FIG_DIR = REPO_ROOT / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

CONDITIONS = ["baseline", "chain_of_thought", "workflow", "workflow_rendered"]
COND_LABEL = {
    "baseline": "Baseline",
    "chain_of_thought": "Chain-of-Thought",
    "workflow": "Structured Workflow",
    "workflow_rendered": "Workflow Rendered",
}
DIMS = ["D1", "D2", "D3", "D4", "D5"]
DIM_LABEL = {
    "D1": "D1 Framing",
    "D2": "D2 Enumeration",
    "D3": "D3 Criteria",
    "D4": "D4 Trade-offs",
    "D5": "D5 Specificity",
}

# Colors: a clean teal/navy pair
PRIMARY_COLOR = "#2E86AB"   # blue (Claude primary)
CROSS_COLOR = "#A23B72"     # magenta (GPT-5 cross-lab)
CEILING_COLOR = "#888888"
DIAG_COLOR = "#666666"
HILITE_COLOR = "#E63946"

# ------------------------------------------------------------------
# Load data
# ------------------------------------------------------------------

with open(EVAL_DIR / "rater_claude_v1.json") as f:
    claude = json.load(f)

with open(EVAL_DIR / "rater_gpt_v1.json") as f:
    gpt = json.load(f)

# Claude: 'mapping' (blind_id -> {prompt_id, condition, ...}) + 'results' (list with blind_id+scores)
mapping = claude["mapping"]  # blind_id -> meta

claude_by_id = {}  # blind_id -> {dim: score}
for r in claude["results"]:
    bid = r["blind_id"]
    s = r["scores"]
    claude_by_id[bid] = {d: s[d] for d in DIMS}

# GPT: 'scores' list with 'file' = 'R00_V1-P03.md'; blind_id is 'R00'
gpt_by_id = {}
for r in gpt["scores"]:
    bid = r["file"].split("_")[0]
    gpt_by_id[bid] = {d: r[d] for d in DIMS}

# Combine: per blind_id, get condition and both raters' per-dim and total
records = []  # one per blind_id
for bid, meta in mapping.items():
    if bid not in claude_by_id or bid not in gpt_by_id:
        continue
    cond = meta["condition"]
    pid = meta["prompt_id"]
    c_scores = claude_by_id[bid]
    g_scores = gpt_by_id[bid]
    rec = {
        "blind_id": bid,
        "prompt_id": pid,
        "condition": cond,
        "claude": c_scores,
        "gpt": g_scores,
        "claude_total": sum(c_scores.values()),
        "gpt_total": sum(g_scores.values()),
    }
    records.append(rec)

print(f"Loaded {len(records)} responses.")

# Verify cell counts
cell_count = len(records) * len(DIMS)
print(f"Total cells: {cell_count}")

# ------------------------------------------------------------------
# Aggregations
# ------------------------------------------------------------------

# Per-condition mean total (both raters)
cond_totals = {c: {"claude": [], "gpt": []} for c in CONDITIONS}
for r in records:
    cond_totals[r["condition"]]["claude"].append(r["claude_total"])
    cond_totals[r["condition"]]["gpt"].append(r["gpt_total"])

cond_means_claude = {c: np.mean(cond_totals[c]["claude"]) for c in CONDITIONS}
cond_means_gpt = {c: np.mean(cond_totals[c]["gpt"]) for c in CONDITIONS}
cond_sems_claude = {c: np.std(cond_totals[c]["claude"], ddof=1) / np.sqrt(len(cond_totals[c]["claude"])) for c in CONDITIONS}
cond_sems_gpt = {c: np.std(cond_totals[c]["gpt"], ddof=1) / np.sqrt(len(cond_totals[c]["gpt"])) for c in CONDITIONS}

# Per-condition × per-dimension means
dim_means_claude = {c: {d: [] for d in DIMS} for c in CONDITIONS}
dim_means_gpt = {c: {d: [] for d in DIMS} for c in CONDITIONS}
for r in records:
    c = r["condition"]
    for d in DIMS:
        dim_means_claude[c][d].append(r["claude"][d])
        dim_means_gpt[c][d].append(r["gpt"][d])
dim_mean_claude = {c: {d: np.mean(dim_means_claude[c][d]) for d in DIMS} for c in CONDITIONS}
dim_mean_gpt = {c: {d: np.mean(dim_means_gpt[c][d]) for d in DIMS} for c in CONDITIONS}

# Print sanity-check vs paper
print("\nPer-condition mean (Claude / GPT):")
for c in CONDITIONS:
    print(f"  {c:20s}  {cond_means_claude[c]:5.2f}  /  {cond_means_gpt[c]:5.2f}")
print("\nD3 (criteria) per condition:")
for c in CONDITIONS:
    print(f"  {c:20s}  {dim_mean_claude[c]['D3']:.2f}  /  {dim_mean_gpt[c]['D3']:.2f}")

# ------------------------------------------------------------------
# Figure 1 — headline bars
# ------------------------------------------------------------------

fig, ax = plt.subplots(figsize=(8.5, 5.0))
x = np.arange(len(CONDITIONS))
width = 0.36
claude_vals = [cond_means_claude[c] for c in CONDITIONS]
gpt_vals = [cond_means_gpt[c] for c in CONDITIONS]
claude_errs = [cond_sems_claude[c] for c in CONDITIONS]
gpt_errs = [cond_sems_gpt[c] for c in CONDITIONS]

b1 = ax.bar(x - width/2, claude_vals, width, yerr=claude_errs, capsize=4,
            color=PRIMARY_COLOR, label="Claude (primary)")
b2 = ax.bar(x + width/2, gpt_vals, width, yerr=gpt_errs, capsize=4,
            color=CROSS_COLOR, label="GPT-5 (cross-lab)")

# Ceiling line
ax.axhline(15, color=CEILING_COLOR, linestyle="--", linewidth=1.2, alpha=0.8)
ax.text(len(CONDITIONS) - 0.5, 15.25, "Ceiling = 15", color=CEILING_COLOR,
        ha="right", va="bottom", fontsize=9)

# Senior / Principal anchor lines
ax.axhspan(12, 13, color="#FFE4B5", alpha=0.4, zorder=0)
ax.axhspan(14, 15, color="#D6F5D6", alpha=0.4, zorder=0)
ax.text(-0.55, 12.5, "Senior", fontsize=8, va="center", color="#7A5C00", alpha=0.9)
ax.text(-0.55, 14.5, "Principal", fontsize=8, va="center", color="#3A6B3A", alpha=0.9)

# Bar value labels
for bars, vals in [(b1, claude_vals), (b2, gpt_vals)]:
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.25, f"{v:.2f}",
                ha="center", va="bottom", fontsize=9)

ax.set_xticks(x)
ax.set_xticklabels([COND_LABEL[c] for c in CONDITIONS], rotation=0, fontsize=10)
ax.set_ylabel("Mean rubric total (out of 15)")
ax.set_ylim(0, 16.5)
ax.set_title("V1 corpus (n=30): per-condition rubric totals, dual-rater", fontsize=11, pad=12)
ax.legend(loc="lower right", framealpha=0.95)
ax.grid(axis="y", alpha=0.25)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
out1 = FIG_DIR / "fig1_headline_bars.png"
plt.savefig(out1, dpi=200, bbox_inches="tight")
plt.close(fig)
print(f"Wrote {out1}")

# ------------------------------------------------------------------
# Figure 2 — per-dimension small multiples
# ------------------------------------------------------------------

fig, axes = plt.subplots(1, 5, figsize=(15, 4.0), sharey=True)
for i, d in enumerate(DIMS):
    ax = axes[i]
    claude_vals = [dim_mean_claude[c][d] for c in CONDITIONS]
    gpt_vals = [dim_mean_gpt[c][d] for c in CONDITIONS]
    xp = np.arange(len(CONDITIONS))
    w = 0.36
    ax.bar(xp - w/2, claude_vals, w, color=PRIMARY_COLOR, label="Claude")
    ax.bar(xp + w/2, gpt_vals, w, color=CROSS_COLOR, label="GPT-5")
    ax.axhline(3.0, color=CEILING_COLOR, linestyle="--", linewidth=0.9, alpha=0.7)
    ax.set_xticks(xp)
    short_labels = ["Base", "CoT", "WF", "WF-R"]
    ax.set_xticklabels(short_labels, fontsize=9)
    ax.set_title(DIM_LABEL[d], fontsize=10)
    ax.set_ylim(0, 3.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.25)
    if i == 0:
        ax.set_ylabel("Mean dimension score (1–3)")
    if i == len(DIMS) - 1:
        ax.legend(loc="lower right", fontsize=8, framealpha=0.95)

fig.suptitle("Per-dimension means by condition and rater (D1–D5)", fontsize=12, y=1.02)
plt.tight_layout()
out2 = FIG_DIR / "fig2_per_dimension.png"
plt.savefig(out2, dpi=200, bbox_inches="tight")
plt.close(fig)
print(f"Wrote {out2}")

# ------------------------------------------------------------------
# Figure 3 — cross-rater scatter (cell-level, n = 600)
# ------------------------------------------------------------------

# Build cell-level pairs with jitter for visibility
xs, ys = [], []
hilite_x, hilite_y = [], []
within_one = 0
exact = 0
ge2_count = 0
ge2_directional = {"primary_higher": 0, "cross_higher": 0}

rng = np.random.default_rng(42)

for r in records:
    for d in DIMS:
        cv = r["claude"][d]
        gv = r["gpt"][d]
        diff = abs(cv - gv)
        # jitter
        jx = cv + rng.uniform(-0.18, 0.18)
        jy = gv + rng.uniform(-0.18, 0.18)
        if diff >= 2:
            hilite_x.append(jx); hilite_y.append(jy)
            ge2_count += 1
            if cv > gv:
                ge2_directional["primary_higher"] += 1
            else:
                ge2_directional["cross_higher"] += 1
        else:
            xs.append(jx); ys.append(jy)
            if diff <= 1:
                within_one += 1
            if diff == 0:
                exact += 1

# Note: within_one above only counts cells in the non-highlighted bucket; recompute properly
within_one = 0
exact = 0
for r in records:
    for d in DIMS:
        diff = abs(r["claude"][d] - r["gpt"][d])
        if diff <= 1:
            within_one += 1
        if diff == 0:
            exact += 1

total_cells = len(records) * len(DIMS)
print(f"\nCell-level agreement: within-1 = {within_one}/{total_cells} ({within_one/total_cells:.1%}); exact = {exact}/{total_cells} ({exact/total_cells:.1%})")
print(f"≥2-point disagreements: {ge2_count}/{total_cells}; primary higher: {ge2_directional['primary_higher']}; cross higher: {ge2_directional['cross_higher']}")

fig, ax = plt.subplots(figsize=(7.5, 7.0))
ax.scatter(xs, ys, alpha=0.35, s=22, color=PRIMARY_COLOR, label=f"Within 1 pt (n={within_one})", edgecolors="none")
ax.scatter(hilite_x, hilite_y, alpha=0.85, s=42, color=HILITE_COLOR,
           label=f"≥2 pts apart (n={ge2_count}, all primary > cross)",
           edgecolors="black", linewidths=0.5)
# y = x line
lo, hi = 0.5, 3.5
ax.plot([lo, hi], [lo, hi], color=DIAG_COLOR, linestyle=":", linewidth=1.2, label="y = x")
ax.set_xlim(0.4, 3.6); ax.set_ylim(0.4, 3.6)
ax.set_xticks([1, 2, 3])
ax.set_yticks([1, 2, 3])
ax.set_xlabel("Claude (primary rater) cell score (1–3)")
ax.set_ylabel("GPT-5 (cross-lab rater) cell score (1–3)")
ax.set_title(f"Cell-level cross-rater agreement (n = {total_cells} cells)\nwithin-1 = {within_one/total_cells:.1%}", fontsize=11)
ax.legend(loc="lower right", framealpha=0.95)
ax.grid(alpha=0.25)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.set_aspect("equal")
plt.tight_layout()
out3 = FIG_DIR / "fig3_cross_rater_scatter.png"
plt.savefig(out3, dpi=200, bbox_inches="tight")
plt.close(fig)
print(f"Wrote {out3}")

print("\nDone.")
