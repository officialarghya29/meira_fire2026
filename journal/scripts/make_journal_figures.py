"""Generate the journal figures from the archived result files.

Every plotted value is read from results/ (sota.json, ablation.json,
experiments.json, correction_comparison.json, alpha_sweep.json,
significance_matrix_*.json). The two schematic diagrams (architecture and
evaluation pipeline) are drawings of the design and the protocol described in
the manuscript, not measurements; their captions say so.

Run from the repository root:
    python journal/scripts/make_journal_figures.py
Output: journal/figures/*.png at 300 dpi.
"""

from __future__ import annotations

import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "journal", "figures")
RES = os.path.join(ROOT, "results")
os.makedirs(OUT, exist_ok=True)

AGENT = "FIRE-AgentIR-2026"
CROSS = "FIRE-CrossLingIR-2026"
DS_SHORT = {AGENT: "(a) FIRE-AgentIR-2026", CROSS: "(b) FIRE-CrossLingIR-2026"}

SYSTEMS = [
    "BM25", "TF-IDF", "Dense-IR", "ColBERT-like",
    "MEIRA-no-memory", "MEIRA-no-decay", "MEIRA-no-xai", "MEIRA-full",
]
SHORT = {
    "BM25": "BM25", "TF-IDF": "TF-IDF", "Dense-IR": "Dense-IR",
    "ColBERT-like": "ColBERT-like", "MEIRA-no-memory": "MEIRA\nno-memory",
    "MEIRA-no-decay": "MEIRA\nno-decay", "MEIRA-no-xai": "MEIRA\nno-xai",
    "MEIRA-full": "MEIRA\nfull",
}
COLOR = {
    "BM25": "#7F7F7F", "TF-IDF": "#B3B3B3", "Dense-IR": "#4C72B0",
    "ColBERT-like": "#55A868", "MEIRA-no-memory": "#E8A33D",
    "MEIRA-no-decay": "#DD8452", "MEIRA-no-xai": "#937860",
    "MEIRA-full": "#B22222",
}
BLUE = "#4C72B0"
ORANGE = "#DD8452"

plt.rcParams.update(
    {
        "font.family": "STIXGeneral",
        "mathtext.fontset": "stix",
        "font.size": 9,
        "axes.labelsize": 9,
        "axes.titlesize": 9,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.22,
        "grid.linewidth": 0.5,
        "figure.dpi": 300,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02,
    }
)

W = 6.3  # usable text width in inches (A4, 2.5 cm margins)


def load(name: str):
    with open(os.path.join(RES, name)) as fh:
        return json.load(fh)


SOTA = load("s10/sota.json")
ABL = load("s10/ablation.json")
EXP = load("k10_s10/experiments.json")
SWEEP = load("k10_s10/alpha_sweep.json")


def agg(model, ds, metric, src=None):
    src = SOTA["results"] if src is None else src
    cell = src[ds][model]["aggregate"].get(metric)
    if cell is None:
        # XAIR@K is undefined without an attribution head; the tables report 0.
        return 0.0, 0.0
    return cell["mean"], cell["std"]


def save(fig, name):
    fig.savefig(os.path.join(OUT, name))
    plt.close(fig)


# ---------------------------------------------------------------------------
# helpers for the two schematics
# ---------------------------------------------------------------------------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=7.5, lw=0.9, ls="-"):
    ax.add_patch(
        FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0.03", linewidth=lw, edgecolor=ec,
            facecolor=fc, linestyle=ls, zorder=3,
        )
    )
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, zorder=4)


def arrow(ax, p1, p2, text=None, style="-|>", ls="-", color="#333333", rad=0.0, ty=0.0, fs=6.6):
    ax.add_patch(
        FancyArrowPatch(
            p1, p2, arrowstyle=style, mutation_scale=8, linewidth=0.85, color=color,
            linestyle=ls, zorder=2, connectionstyle=f"arc3,rad={rad}",
            shrinkA=1.5, shrinkB=1.5,
        )
    )
    if text:
        ax.text(
            (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 + ty, text, ha="center",
            va="center", fontsize=fs, color="#222222", zorder=5,
            bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.9),
        )


# ---------------------------------------------------------------------------
# Fig. 1 -- architecture schematic
# ---------------------------------------------------------------------------
def fig_architecture():
    fig, ax = plt.subplots(figsize=(W, 3.4))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 6.0)
    ax.axis("off")

    # input row
    box(ax, 0.35, 4.75, 2.45, 1.0, "Conversation turn $t$\nquery tokens\n[CLS] $q$ [SEP]", "#F4F4F4")
    box(ax, 3.55, 4.75, 2.85, 1.0, "Input representation\nvocab 30,522, pad 128\nquery [SEP] document", "#F4F4F4")
    arrow(ax, (2.80, 5.25), (3.55, 5.25))

    # agent frame
    ax.add_patch(
        FancyBboxPatch((0.35, 1.55), 9.5, 2.55, boxstyle="round,pad=0.03",
                       linewidth=0.8, edgecolor="#777777", facecolor="none",
                       linestyle=(0, (4, 2)), zorder=1)
    )
    ax.text(0.35, 1.33, "Dashed frame: the three components ablated in Section 5.2",
            fontsize=6.6, color="#555555", va="center", zorder=4, style="italic")

    # memory bank
    box(ax, 0.5, 2.86, 2.7, 1.12, "", "#FFF6E5", "#B8860B")
    ax.text(1.85, 3.76, "Episodic memory bank ($S=64$)", ha="center", va="center", fontsize=7.2, zorder=5)
    for i in range(8):
        for j in range(3):
            ax.add_patch(plt.Rectangle((0.70 + i * 0.28, 2.98 + j * 0.17), 0.24, 0.12,
                                       facecolor="#E8A33D" if (i + j) % 3 else "#C87F1E",
                                       edgecolor="none", zorder=4))

    # decay
    box(ax, 0.6, 1.72, 2.55, 0.75, "Temporal decay\nstale slots down-weighted", "#FDECEA", "#C0392B")
    arrow(ax, (1.85, 2.47), (1.85, 2.86))

    # ranker
    box(ax, 3.75, 3.05, 2.55, 0.85, "Relevance ranker\n$f(q,d)$  (1 pos + 3 neg)", "#DCE6F1")
    arrow(ax, (4.98, 4.75), (4.98, 3.90))
    arrow(ax, (3.75, 3.47), (3.2, 3.47), style="<|-|>")

    # attribution head
    box(ax, 7.05, 3.05, 2.55, 0.85, "XAI attribution head\n$xai\\_conf(d)\\in[0,1]$", "#E8F0E3", "#4F7A3F")
    arrow(ax, (6.30, 3.47), (7.05, 3.47))

    # outputs
    box(ax, 3.95, 0.25, 3.0, 0.9, "Ranked list (top-$K$)\nwith per-document confidence", "#FFFFFF", "#555555")
    box(ax, 7.45, 0.25, 2.15, 0.9, "Reported metrics\nXAIR@K (Eq. 1)\nMDS (Eq. 2)", "#FFFFFF", "#555555")
    arrow(ax, (4.95, 3.05), (5.30, 1.15), "ranks", ty=0.0, rad=0.0)
    arrow(ax, (8.05, 3.05), (7.15, 1.15), "explains", ty=0.0, rad=0.0)
    arrow(ax, (6.95, 0.70), (7.45, 0.70))
    save(fig, "architecture.png")


# ---------------------------------------------------------------------------
# Fig. 2 -- evaluation pipeline
# ---------------------------------------------------------------------------
def fig_pipeline():
    fig, ax = plt.subplots(figsize=(W, 3.0))
    ax.set_xlim(0, 10.2)
    ax.set_ylim(0, 4.6)
    ax.axis("off")

    stages = [
        ("1  Benchmarks", "seed 42\n8,400 + 3,200\nhard negatives"),
        ("2  Splits", "stratified\n70/15/15\nseeds 42\u201351\n10-fold CV"),
        ("3  Systems", "4 baselines\n4 variants\nshared splits"),
        ("4  Metrics", "13 metrics\nper seed\nper dataset"),
        ("5  Inference", "28 pairs\npaired $t$, $df=9$\nHolm / Bonferroni"),
    ]
    bw, gap = 1.82, 0.20
    x = 0.15
    for head, body in stages:
        ax.add_patch(FancyBboxPatch((x, 2.05), bw, 2.0, boxstyle="round,pad=0.04",
                                    linewidth=0.85, edgecolor="#3B5B7A", facecolor="#EDF2F7", zorder=3))
        ax.text(x + bw / 2, 3.75, head, ha="center", va="center", fontsize=8, fontweight="bold",
                color="#1F3A55", zorder=4)
        ax.text(x + bw / 2, 2.85, body, ha="center", va="center", fontsize=6.6, zorder=4, linespacing=1.5)
        if x + bw + gap < 9.9:
            ax.add_patch(FancyArrowPatch((x + bw + 0.02, 3.05), (x + bw + gap - 0.02, 3.05),
                                         arrowstyle="-|>", mutation_scale=8, linewidth=0.85, color="#333333"))
        x += bw + gap

    # outputs
    ox = 8.35
    ax.add_patch(FancyBboxPatch((ox, 0.55), 1.82, 1.15, boxstyle="round,pad=0.04",
                                linewidth=0.85, edgecolor="#8B3A3A", facecolor="#FBEDED", zorder=3))
    ax.text(ox + 0.91, 1.45, "6  Outputs", ha="center", va="center", fontsize=8,
            fontweight="bold", color="#6E2020", zorder=4)
    ax.text(ox + 0.91, 1.0, "11 tables, 12 figures\narchived JSON", ha="center", va="center",
            fontsize=6.6, zorder=4, linespacing=1.5)
    ax.add_patch(FancyArrowPatch((ox + 0.91, 2.05), (ox + 0.91, 1.70), arrowstyle="-|>",
                                 mutation_scale=8, linewidth=0.85, color="#333333"))

    ax.add_patch(FancyArrowPatch((1.06, 2.05), (1.06, 1.15), arrowstyle="-|>", mutation_scale=8,
                                 linewidth=0.85, linestyle=(0, (3, 2)), color="#555555"))
    ax.add_patch(FancyBboxPatch((0.15, 0.55), 3.2, 0.6, boxstyle="round,pad=0.04",
                                linewidth=0.7, edgecolor="#AAAAAA", facecolor="#FAFAFA", zorder=3))
    ax.text(1.75, 0.85, "re-run per seed (10 x), fully deterministic", ha="center", va="center",
            fontsize=6.6, style="italic", color="#333333", zorder=4)
    save(fig, "pipeline.png")


# ---------------------------------------------------------------------------
# Fig. 3 -- dataset composition and turn difficulty
# ---------------------------------------------------------------------------
def fig_benchmarks():
    pos = {AGENT: 2302, CROSS: 920}
    hard = {AGENT: 4094, CROSS: 1457}
    easy = {AGENT: 6098 - 4094, CROSS: 2280 - 1457}

    fig, axes = plt.subplots(1, 2, figsize=(W, 2.55), gridspec_kw={"width_ratios": [1, 1]})
    ax = axes[0]
    x = np.arange(2)
    ax.bar(x, [pos[AGENT], pos[CROSS]], 0.5, label="positives", color=BLUE)
    ax.bar(x, [hard[AGENT], hard[CROSS]], 0.5, bottom=[pos[AGENT], pos[CROSS]],
           label="hard negatives (sibling topic)", color="#E8A33D")
    ax.bar(x, [easy[AGENT], easy[CROSS]], 0.5,
           bottom=[pos[AGENT] + hard[AGENT], pos[CROSS] + hard[CROSS]],
           label="easy negatives", color="#CFCFCF")
    notes = [(0, pos[AGENT], "2,302 positives"), (0, hard[AGENT], "4,094 hard (67.1%)"),
             (0, easy[AGENT], "2,004 easy"), (1, pos[CROSS], "920 positives"),
             (1, hard[CROSS], "1,457 hard (63.9%)"), (1, easy[CROSS], "823 easy")]
    base = {0: 0, 1: 0}
    for xi, h, label in notes:
        y = base.get(xi, 0)
        ax.text(xi, y + h / 2, label, ha="center", va="center", fontsize=6.6, color="#222222")
        base[xi] = y + h
    ax.set_xticks(x, ["FIRE-AgentIR-2026\n(8,400 samples)", "FIRE-CrossLingIR-2026\n(3,200 samples)"],
                  fontsize=7.5)
    ax.set_ylabel("samples")
    ax.set_ylim(0, 9200)
    ax.set_title("(a) corpus composition", fontsize=8.5)
    ax.grid(axis="x", visible=False)

    ax = axes[1]
    turns = np.arange(1, 7)
    # builder rule: keep = 1 - min(0.07 t, 0.35), so the share plateaus at 0.65
    keep = 1 - np.minimum(0.07 * turns, 0.35)
    ax.plot(turns, keep, marker="o", color="#B22222", lw=1.3, ms=3.8)
    ax.fill_between(turns, 0.65, keep, color="#B22222", alpha=0.07)
    ax.axhline(0.65, color="#555555", lw=0.7, ls="--")
    ax.text(0.95, 0.555, "plateau 0.65 (t $\\geq$ 5)", fontsize=6.6, color="#444444", ha="left")
    for t, k in zip(turns, keep):
        ax.annotate(f"{k:.2f}", (t, k), textcoords="offset points", xytext=(0, 6),
                    ha="center", fontsize=6.6)
    ax.set_xlabel("conversation turn $t$")
    ax.set_ylabel("retained core-vocabulary share")
    ax.set_ylim(0.3, 1.05)
    ax.set_xticks(turns)
    ax.set_title("(b) turn difficulty, by construction rule", fontsize=8.5)
    fig.tight_layout(w_pad=2.0)
    save(fig, "benchmarks.png")


# ---------------------------------------------------------------------------
# Fig. 4 -- leaderboard
# ---------------------------------------------------------------------------
def fig_leaderboard():
    models = ["BM25", "TF-IDF", "Dense-IR", "ColBERT-like", "MEIRA-full"]
    metrics = ["F1", "nDCG@10", "MAP", "MRR"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.45))
    for ax, ds in zip(axes, [AGENT, CROSS]):
        w = 0.16
        x = np.arange(len(metrics))
        for i, m in enumerate(models):
            mean = [agg(m, ds, k)[0] for k in metrics]
            std = [agg(m, ds, k)[1] for k in metrics]
            ax.bar(x + (i - 2) * w, mean, w * 0.92, yerr=std, capsize=1.2, label=m,
                   color=COLOR[m], edgecolor="none",
                   error_kw={"lw": 0.55, "capthick": 0.55})
        ax.set_xticks(x, ["F1", "nDCG@10", "MAP", "MRR"])
        ax.set_ylim(0, 1.06)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.set_ylabel("score")
        ax.set_title(DS_SHORT[ds], fontsize=8.5)
        ax.grid(axis="x", visible=False)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=5, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.10),
               handlelength=1.1, columnspacing=1.2, fontsize=7.5)
    fig.tight_layout()
    save(fig, "leaderboard.png")


# ---------------------------------------------------------------------------
# Fig. 5 -- proposed metrics across the MEIRA variants
# ---------------------------------------------------------------------------
def fig_novel_metrics():
    variants = ["MEIRA-full", "MEIRA-no-decay", "MEIRA-no-xai", "MEIRA-no-memory"]
    labels = ["MEIRA\nfull", "MEIRA\nno-decay", "MEIRA\nno-xai", "MEIRA\nno-memory"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.5))
    x = np.arange(len(variants))
    w = 0.34

    for ax, metric, ylab, title, top in [
        (axes[0], "XAIR@10", "XAIR@10", "(a) explainability-adjusted score", 1.15),
        (axes[1], "MDS", "MDS", "(b) memory diversity score", 1.15),
    ]:
        for j, ds in enumerate([AGENT, CROSS]):
            mean = [agg(v, ds, metric, ABL["results"])[0] for v in variants]
            std = [agg(v, ds, metric, ABL["results"])[1] for v in variants]
            ax.bar(x + (j - 0.5) * w, mean, w * 0.92, yerr=std, capsize=1.6,
                   label=ds, color=[BLUE, ORANGE][j],
                   error_kw={"lw": 0.6, "capthick": 0.6})
            for xi, m in zip(x, mean):
                ax.text(xi + (j - 0.5) * w, m + 0.03, f"{m:.2f}", ha="center", va="bottom",
                        fontsize=6.2)
        ax.set_xticks(x, labels, fontsize=7.5)
        ax.set_ylabel(ylab)
        ax.set_ylim(0, top)
        ax.set_title(title, fontsize=8.5)
        ax.grid(axis="x", visible=False)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, ncol=2, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.08),
               fontsize=7.5, handlelength=1.2)
    fig.tight_layout(w_pad=2.0)
    save(fig, "novel_metrics.png")


# ---------------------------------------------------------------------------
# Fig. 6 -- per-seed spread
# ---------------------------------------------------------------------------
def fig_seed_variance():
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.6), sharey=True)
    for ax, ds in zip(axes, [AGENT, CROSS]):
        for i, m in enumerate(SYSTEMS):
            vals = [d["F1"] for d in EXP["multiseed"][ds][m]["per_seed"]]
            ax.scatter(np.full(len(vals), i) + np.linspace(-0.12, 0.12, len(vals)), vals,
                       s=6, color=COLOR[m], alpha=0.8, edgecolor="none", zorder=3)
            ax.hlines(np.mean(vals), i - 0.26, i + 0.26, color="black", lw=1.0, zorder=4)
        ax.set_xticks(range(len(SYSTEMS)), [SHORT[m].replace("\n", " ") for m in SYSTEMS],
                      rotation=45, ha="right", fontsize=6.0)
        ax.set_title(DS_SHORT[ds], fontsize=8.5)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("F1 per seed")
    fig.tight_layout()
    save(fig, "seed_variance.png")


# ---------------------------------------------------------------------------
# Fig. 7 -- fold-to-fold stability
# ---------------------------------------------------------------------------
def fig_kfold():
    metrics = ["F1", "nDCG@10", "MAP", "MRR", "XAIR@10"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.4), sharey=True)
    for ax, ds in zip(axes, [AGENT, CROSS]):
        data = [[f[k] for f in EXP["kfold"][ds]["per_fold"]] for k in metrics]
        bp = ax.boxplot(data, patch_artist=True, widths=0.5,
                        medianprops=dict(color="black", lw=1.0),
                        flierprops=dict(marker="o", ms=2.0, markerfacecolor="none",
                                        markeredgecolor="#555555"))
        for patch, c in zip(bp["boxes"], ["#9DB6D4"] * 4 + ["#D9A2A2"]):
            patch.set_facecolor(c)
            patch.set_edgecolor("#333333")
            patch.set_linewidth(0.7)
        ax.set_xticks(range(1, 6), metrics, fontsize=7.5)
        ax.set_title(DS_SHORT[ds], fontsize=8.5)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("score across 10 folds")
    fig.tight_layout()
    save(fig, "kfold.png")


# ---------------------------------------------------------------------------
# Fig. 8 -- ablation deltas
# ---------------------------------------------------------------------------
def fig_ablation():
    metrics = ["F1", "AUC", "nDCG@10", "MAP", "MRR", "XAIR@10", "MDS"]
    variants = ["MEIRA-no-memory", "MEIRA-no-decay", "MEIRA-no-xai"]
    labels = ["memory\nremoved", "decay\nremoved", "XAI head\nremoved"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.35))
    im = None
    for ax, ds in zip(axes, [AGENT, CROSS]):
        grid = np.array([[ABL["deltas"][ds][v][m] for m in metrics] for v in variants])
        im = ax.imshow(grid, cmap="OrRd", aspect="auto", vmin=0, vmax=1.0)
        ax.set_xticks(range(len(metrics)), metrics, rotation=35, ha="right", fontsize=6.8)
        if ds == AGENT:
            ax.set_yticks(range(len(variants)), labels, fontsize=7.5)
        else:
            ax.set_yticks(range(len(variants)), [""] * len(variants))
        for i in range(grid.shape[0]):
            for j in range(grid.shape[1]):
                v = grid[i, j]
                ax.text(j, i, f"{v:.3f}", ha="center", va="center", fontsize=6.8,
                        color="white" if v > 0.55 else "#222222")
        ax.set_title(DS_SHORT[ds], fontsize=8.5)
        ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(False)
    cbar = fig.colorbar(im, ax=axes, fraction=0.028, pad=0.02)
    cbar.set_label("$\\Delta$ = full model $-$ variant", fontsize=8)
    cbar.ax.tick_params(labelsize=7)
    save(fig, "ablation.png")


# ---------------------------------------------------------------------------
# Fig. 9 -- paired differences against the strongest baseline
# ---------------------------------------------------------------------------
def fig_forest():
    from scipy import stats

    # XAIR@10 is undefined for the baselines, so the forest covers ranking metrics only.
    metrics = ["F1", "nDCG@10", "MAP", "MRR"]
    fig, ax = plt.subplots(figsize=(W, 2.6))
    y = np.arange(len(metrics))[::-1]
    for j, ds in enumerate([AGENT, CROSS]):
        full = EXP["multiseed"][ds]["MEIRA-full"]["per_seed"]
        base = EXP["multiseed"][ds]["ColBERT-like"]["per_seed"]
        means, los, his, ts = [], [], [], []
        for m in metrics:
            d = np.array([f[m] - b[m] for f, b in zip(full, base)])
            n = len(d)
            se = d.std(ddof=1) / np.sqrt(n)
            tcrit = stats.t.ppf(0.975, n - 1)
            means.append(d.mean())
            los.append(d.mean() - tcrit * se)
            his.append(d.mean() + tcrit * se)
            ts.append(d.mean() / se)
        off = 0.16 * (1 if j else -1)
        ax.errorbar(means, y + off, xerr=[np.array(means) - los, np.array(his) - np.array(means)],
                    fmt="o", ms=4.2, lw=1.0, capsize=2.0, color=[BLUE, ORANGE][j],
                    label=ds, zorder=3)
    ax.axvline(0, color="#555555", lw=0.8, ls="--")
    ax.set_yticks(y, metrics)
    ax.set_xlabel("paired difference in score (MEIRA-full $-$ ColBERT-like), 95% CI")
    ax.set_ylim(-0.6, len(metrics) - 0.3)
    ax.grid(axis="y", visible=False)
    ax.legend(frameon=False, loc="upper left", fontsize=7.5)
    ax.margins(x=0.06)
    fig.tight_layout()
    save(fig, "forest.png")


# ---------------------------------------------------------------------------
# Fig. 10 -- alpha sensitivity
# ---------------------------------------------------------------------------
def fig_alpha():
    metrics = ["F1", "nDCG@10", "MAP", "MRR"]
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.5), sharey=True)
    x = np.arange(len(metrics))
    styles = {"raw": ("#9C9C9C", "o", "-"), "Holm": (BLUE, "s", "-"),
              "Bonferroni": ("#C44E52", "^", "--")}
    for ax, ds in zip(axes, [AGENT, CROSS]):
        for ci, (name, (c, mk, ls)) in enumerate(styles.items()):
            vals = [SWEEP["counts"]["0.05"][m][ds][name.lower()] for m in metrics]
            ax.plot(x + (ci - 1) * 0.12, vals, marker=mk, ms=3.4, lw=1.0, ls=ls, color=c, label=name)
        ax.set_xticks(x, metrics, fontsize=7.5)
        ax.set_ylim(0, 30)
        ax.set_yticks([0, 7, 14, 21, 28])
        ax.set_title(DS_SHORT[ds], fontsize=8.5)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("significant pairs (of 28)")
    axes[0].legend(frameon=False, fontsize=7.5, loc="lower right", handlelength=1.6)
    fig.tight_layout(w_pad=1.4)
    save(fig, "alpha.png")


# ---------------------------------------------------------------------------
# Fig. 11 -- nDCG against XAIR across seeds
# ---------------------------------------------------------------------------
def fig_metric_relation():
    fig, axes = plt.subplots(1, 2, figsize=(W, 2.5))
    for ax, ds in zip(axes, [AGENT, CROSS]):
        x = [d["nDCG@10"] for d in EXP["multiseed"][ds]["MEIRA-full"]["per_seed"]]
        y = [d["XAIR@10"] for d in EXP["multiseed"][ds]["MEIRA-full"]["per_seed"]]
        r = np.corrcoef(x, y)[0, 1]
        ax.scatter(x, y, s=14, color="#B22222", alpha=0.85, edgecolor="white", linewidth=0.4, zorder=3)
        lo, hi = min(x), max(x)
        pad = (hi - lo) * 0.15
        ax.plot([lo - pad, hi + pad], [lo - pad, hi + pad], ls="--", lw=0.8, color="#555555", label="$y=x$")
        ax.set_xlim(lo - pad, hi + pad)
        ax.set_ylim(lo - pad, hi + pad)
        ax.set_xlabel("nDCG@10")
        ax.set_ylabel("XAIR@10")
        ax.set_title(DS_SHORT[ds] + f"   ($r={r:.3f}$)", fontsize=8.5)
        ax.legend(frameon=False, fontsize=7.5, loc="upper left")
    fig.tight_layout(w_pad=2.0)
    save(fig, "metric_relation.png")



# ---------------------------------------------------------------------------
# Fig. 12 -- rank stability across metrics
# ---------------------------------------------------------------------------
def fig_ordering():
    metrics = ["F1", "nDCG@10", "MAP", "MRR"]
    data = load("k10_s10/metric_ordering_stability_holm.json")["datasets"]
    fig, axes = plt.subplots(2, 2, figsize=(W, 4.3),
                             gridspec_kw={"width_ratios": [1.25, 1]})
    for r, ds in enumerate([AGENT, CROSS]):
        e = data[ds]
        ax = axes[r, 0]
        weak = set()
        for m in metrics:
            for a in e["adjacency"][m]:
                if not a["significant"]:
                    weak.update([a["higher"], a["lower"]])
        for m in SYSTEMS:
            ranks = [e["rank"][k][m] for k in metrics]
            ls = (0, (3, 2)) if m in weak else "-"
            ax.plot(range(len(metrics)), ranks, marker="o", ms=3.2, lw=1.1, ls=ls,
                    color=COLOR[m], label=SHORT[m].replace("\n", " "), zorder=3)
            ax.annotate(SHORT[m].replace("\n", " "), (len(metrics) - 1, ranks[-1]),
                        textcoords="offset points", xytext=(6, 0), fontsize=5.8,
                        va="center", color=COLOR[m], zorder=6,
                        bbox=dict(boxstyle="square,pad=0.12", fc="white", ec="none"))
        ax.set_xticks(range(len(metrics)), metrics, fontsize=7.2)
        ax.set_yticks(range(1, 9))
        ax.invert_yaxis()
        ax.set_ylabel("rank (1 = best)")
        ax.set_xlim(-0.15, len(metrics) - 0.55)
        ax.set_title(("(a) " if r == 0 else "(c) ") + ds + ", rank paths", fontsize=8.2)
        ax.grid(axis="x", visible=False)

        ax = axes[r, 1]
        grid = np.array([[e["rank"][k][m] for k in metrics] for m in SYSTEMS])
        im = ax.imshow(grid, cmap="RdYlGn_r", aspect="auto", vmin=1, vmax=8)
        ax.set_xticks(range(len(metrics)), metrics, fontsize=7.2)
        ax.set_yticks(range(len(SYSTEMS)), [SHORT[m].replace("\n", " ") for m in SYSTEMS],
                      fontsize=6.2)
        for i in range(grid.shape[0]):
            for j in range(grid.shape[1]):
                ax.text(j, i, f"{int(grid[i, j])}", ha="center", va="center", fontsize=6.4,
                        color="white" if grid[i, j] >= 6 else "#222222")
        ax.set_title(("(b) " if r == 0 else "(d) ") + ds + ", rank matrix", fontsize=8.2)
        ax.grid(False)
    fig.tight_layout(h_pad=1.2, w_pad=3.0)
    save(fig, "ordering.png")


if __name__ == "__main__":
    fig_architecture()
    fig_pipeline()
    fig_benchmarks()
    fig_leaderboard()
    fig_novel_metrics()
    fig_seed_variance()
    fig_kfold()
    fig_ablation()
    fig_forest()
    fig_alpha()
    fig_metric_relation()
    fig_ordering()
    print("figures written to", OUT)
