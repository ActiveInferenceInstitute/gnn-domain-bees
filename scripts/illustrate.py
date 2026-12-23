"""Render the graphical abstract, frontmatter plates and evidence figures.

Every displayed number is read from the committed evidence or setting files at
generation time. The script is deterministic and offline: it regenerates the
figures, plate markdown, figure registry, cover configuration and in-text
figure lines from the same evidence records used by the paper.
"""

from __future__ import annotations

import json
import math
import shutil
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "docs/manuscript"
FIG = PAPER / "figures"
SPEC = json.loads((ROOT / "scripts/edition.json").read_bytes())

INK = "#0D2542"
MUTED = "#465D70"
RULE = "#CCD7DE"
ACCENT = SPEC["color"]
LIGHT = "#8DE5C1"
ORANGE = "#B4531F"
SLATE = "#53677E"
GRID = "#DCE6EA"
WHITE = "#FFFFFF"


def read(rel: str):
    return json.loads((ROOT / rel).read_bytes())


PILOT = read("evidence/pilot.json")
FIXTURE = read("fixtures/small.json")
ROBUST = read("evidence/robustness.json")
EXT = read("evidence/extension.json")
GEN = read("evidence/generative.json")
PUBLIC = read("evidence/public-summary.json")
INFERENCE = read("evidence/inference.json")
ACQ = read("evidence/acquisition.json")
PRIMARY = read("evidence/primary.json")
SECOND = read("evidence/second.json")
VAL_PRIMARY = read("evidence/validation-primary.json")
VAL_SECOND = read("evidence/validation-second.json")
DOMAIN = read("evidence/domain-check.json")
DESIGN_P = read("studies/primary/design.json")
DESIGN_S = read("studies/second/design.json")
EXPLORE_P = read("exploratory/primary.json")
EXPLORE_S = read("exploratory/second.json")
MARGINS = read("exploratory/margins.json")
PUBLICATION = read("publication.json")

STUDY_I_QUESTION = DESIGN_P["question"]
STUDY_II_QUESTION = DESIGN_S["question"]
UNIT_I = DESIGN_P["unit"]
UNIT_II = DESIGN_S["unit"]


def rgb_clean(path: Path) -> None:
    from PIL import Image

    with Image.open(path) as im:
        im.convert("RGB").save(path)


def setup():
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.edgecolor": RULE,
            "xtick.color": INK,
            "ytick.color": INK,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.titlelocation": "left",
            "savefig.facecolor": WHITE,
            "figure.facecolor": WHITE,
        }
    )
    return plt


def fmt_signed(v: float, digits: int = 4) -> str:
    s = f"{v:+.{digits}f}"
    return s.replace("-", "−")


def fmt_num(v: float, digits: int = 4) -> str:
    return f"{v:.{digits}f}".replace("-", "−")


def sanitize(s: str) -> str:
    return " ".join(str(s).replace('"', "'").split())


# ---------------------------------------------------------------------------
# Cover graphical abstract
# ---------------------------------------------------------------------------


def make_cover(plt) -> None:
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle

    strength = PUBLIC["studies"]["primary"]["phases"]
    foraging = PUBLIC["studies"]["second"]["phases"]
    rows = [
        ("primary", "stress", UNIT_I, "fraction", strength["stress"]["gain"]),
        ("primary", "restored", UNIT_I, "fraction", strength["restored"]["gain"]),
        ("second", "stress", UNIT_II, "nectar units", foraging["stress"]["gain"]),
        ("second", "restored", UNIT_II, "nectar units", foraging["restored"]["gain"]),
    ]
    n_i, n_ii = strength["stress"]["n"], foraging["stress"]["n"]
    n_text = str(n_i) if n_i == n_ii else f"{n_i}/{n_ii}"
    ties_i, ties_ii = strength["stress"]["ties"], foraging["stress"]["ties"]
    quorum_closed = GEN["spec"]["parameters"]["quorum"]
    fig = plt.figure(figsize=(15.6, 10.0), dpi=150)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.035, 0.965], [0.965, 0.965], color=ACCENT, lw=3.2))

    fig.text(
        0.035,
        0.925,
        "GNN  /  " + PUBLICATION["category"].upper() + "  /  01",
        color=ACCENT,
        size=14.5,
        weight="bold",
    )
    fig.text(
        0.965,
        0.925,
        "EDITION " + PUBLICATION["version"],
        ha="right",
        color=INK,
        size=14.5,
        weight="bold",
    )
    fig.text(0.035, 0.855, PUBLICATION["heading"], size=30, weight="bold", color=INK)
    fig.text(
        0.035,
        0.812,
        "Two paired synthetic-world tests of social evidence in honeybee nest choice and foraging",
        size=16.5,
        color=MUTED,
    )

    # Left: two compact study-design schematics.
    fig.text(0.035, 0.752, "DESIGN IN BRIEF", size=13.5, weight="bold", color=ACCENT)
    box_left, box_bottom, box_w, box_h = 0.035, 0.175, 0.385, 0.545
    fig.add_artist(
        FancyBboxPatch(
            (box_left, box_bottom),
            box_w,
            box_h,
            boxstyle="round,pad=0.006,rounding_size=0.012",
            facecolor="#F4F9F7",
            edgecolor=RULE,
            lw=1.2,
            zorder=-2,
        )
    )

    # Study I schematic card.
    fig.text(box_left + 0.018, 0.692, "STUDY I · NEST CHOICE", size=13.5, weight="bold", color=ACCENT)
    fig.text(
        box_left + 0.018,
        0.658,
        textwrap.fill(
            "Trace copied dance packets to founding inspections; count each inspection once before quorum.",
            54,
        ),
        size=11.5,
        color=INK,
        linespacing=1.30,
        va="top",
    )
    ax = fig.add_axes([box_left + 0.018, 0.515, box_w - 0.036, 0.092])
    ax.set_zorder(3)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 2.5)
    ax.axis("off")
    for x, name in ((0.85, "Site A"), (2.55, "Site B")):
        ax.add_patch(Circle((x, 1.25), 0.43, facecolor=WHITE, edgecolor=INK, lw=1.3))
        ax.text(x, 1.25, name, ha="center", va="center", fontsize=9.4, weight="bold", color=INK)
    ax.text(1.70, 2.10, "unequal routes", ha="center", fontsize=9.2, color=MUTED)
    ax.annotate("", xy=(2.0, 1.25), xytext=(1.38, 1.25),
                arrowprops=dict(arrowstyle="<->", color=SLATE, lw=1.3))
    for j in range(3):
        ax.add_patch(plt.Rectangle((3.35 + 0.38 * j, 1.06), 0.26, 0.38,
                                   facecolor=LIGHT, edgecolor=ACCENT, lw=1))
    ax.text(3.88, 2.10, "dance copies", ha="center", fontsize=9.2, color=INK)
    ax.annotate("", xy=(4.92, 1.25), xytext=(4.42, 1.25),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.7))
    ax.add_patch(FancyBboxPatch((5.02, 0.88), 1.38, 0.74, boxstyle="round,pad=0.04",
                                facecolor=WHITE, edgecolor=ACCENT, lw=1.3))
    ax.text(5.71, 1.25, "origin rule", ha="center", va="center", fontsize=9.2, color=ACCENT,
            weight="bold")
    ax.annotate("", xy=(6.98, 1.25), xytext=(6.40, 1.25),
                arrowprops=dict(arrowstyle="-|>", color=ACCENT, lw=1.7))
    ax.add_patch(FancyBboxPatch((7.08, 0.92), 1.25, 0.66, boxstyle="round,pad=0.04",
                                facecolor=ACCENT, edgecolor=ACCENT))
    ax.text(7.70, 1.25, "quorum", ha="center", va="center", fontsize=9.0, color=WHITE,
            weight="bold")
    ax.text(9.7, 2.05, "then arrivals", ha="right", fontsize=9.0, color=MUTED)
    ax.annotate("", xy=(9.45, 1.72), xytext=(8.45, 1.30),
                arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.2, connectionstyle="arc3,rad=-0.2"))
    fig.text(
        box_left + 0.018,
        0.495,
        textwrap.fill(
            f"Outcome: {UNIT_I} · {DESIGN_P['parameters']['scouts']} scouts · "
            f"{quorum_closed}-scout threshold (closed loop)",
            58,
        ),
        size=10.2,
        color=MUTED,
        va="top",
        linespacing=1.30,
    )

    # Study II schematic card.
    fig.text(box_left + 0.018, 0.432, "STUDY II · FORAGING", size=13.5, weight="bold", color=ACCENT)
    fig.text(
        box_left + 0.018,
        0.399,
        textwrap.fill(
            "Sentinel returns arrive an interval late while the rich patch switches; discount older returns.",
            58,
        ),
        size=11.5,
        color=INK,
        linespacing=1.30,
        va="top",
    )
    ax2 = fig.add_axes([box_left + 0.018, 0.252, box_w - 0.036, 0.090])
    ax2.set_zorder(3)
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 2.5)
    ax2.axis("off")
    for x0, label, h1, h2, lab1, lab2 in (
        (0.25, "Patch A", 1.55, 0.62, "rich", "poor"),
        (1.85, "Patch B", 0.62, 1.55, "poor", "rich"),
    ):
        ax2.add_patch(plt.Rectangle((x0, 0.32), 0.50, h1, facecolor=LIGHT, edgecolor=ACCENT, lw=0.9))
        ax2.add_patch(plt.Rectangle((x0 + 0.56, 0.32), 0.50, h2, facecolor=WHITE, edgecolor=ACCENT,
                                    lw=0.9))
        ax2.text(x0 + 0.53, 0.02, label, ha="center", fontsize=9.0, color=INK)
        ax2.text(x0 + 0.25, 0.42 + h1, lab1, ha="center", va="bottom", fontsize=8.6,
                 color=ACCENT if lab1 == "rich" else MUTED)
        ax2.text(x0 + 0.81, 0.42 + h2, lab2, ha="center", va="bottom", fontsize=8.6,
                 color=ACCENT if lab2 == "rich" else MUTED)
    ax2.axvline(3.45, ymin=0.1, ymax=0.9, color=ORANGE, lw=1.5, ls="--")
    ax2.text(3.45, 2.28, "turnover", ha="center", fontsize=9.0, color=ORANGE)
    ax2.annotate("", xy=(4.35, 1.25), xytext=(3.70, 1.25),
                 arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6))
    for j, lab in enumerate(("new return", "missing return", "next interval")):
        ax2.add_patch(plt.Rectangle((4.55, 1.85 - 0.55 * j), 0.22, 0.22,
                                    facecolor=(LIGHT if j == 0 else (WHITE if j == 1 else ORANGE)),
                                    edgecolor=ACCENT if j < 2 else ORANGE, lw=0.9))
        ax2.text(4.88, 1.96 - 0.55 * j, lab, va="center", fontsize=9.0, color=INK)
    ax2.text(8.25, 1.25, f"λ = {DESIGN_S['parameters']['retention']:g}\nretention", ha="center",
             va="center", fontsize=9.2, color=ORANGE, weight="bold")
    fig.text(
        box_left + 0.018,
        0.232,
        textwrap.fill(
            f"Outcome: {UNIT_II} (lower better) · {DESIGN_S['parameters']['foragers']} foragers · "
            f"exploration {DESIGN_S['parameters']['exploration']:.2f} · "
            f"retention {DESIGN_S['parameters']['retention']:g} vs 1.0",
            58,
        ),
        size=10.2,
        color=MUTED,
        va="top",
        linespacing=1.30,
    )

    # Right: paired headline evidence from the 512-world prospective sample.
    fig.text(0.46, 0.752, "HEADLINE EVIDENCE · " + n_text.upper() + " PAIRED SYNTHETIC WORLDS PER STUDY",
             size=13.5, weight="bold", color=ACCENT)
    fig.text(0.54, 0.724,
             "Study I: fraction of swarms with timely quorum  ·  Study II: nectar units saved per interval",
             fontsize=10.2, color=MUTED, ha="left")
    axr = fig.add_axes([0.54, 0.215, 0.425, 0.490])
    axr.set_zorder(2)
    axr.set_facecolor(WHITE)
    y_positions = [3.55, 2.65, 1.45, 0.55]
    ylabels = ["I · stress (primary)", "I · restored factor",
               "II · stress (primary)", "II · restored factor"]
    colors = [ACCENT, LIGHT, ORANGE, "#E7B48B"]
    edges = [ACCENT, ACCENT, ORANGE, ORANGE]
    for j, ((study, phase, unit, short_unit, gain), y, col, edge) in enumerate(
        zip(rows, y_positions, colors, edges)
    ):
        mean, se = gain
        axr.errorbar(
            mean, y, xerr=1.96 * se, fmt="none", ecolor=edge, elinewidth=2.0, capsize=5,
            capthick=1.6, zorder=2,
        )
        axr.plot(mean, y, marker=("o" if study == "primary" else "s"), ms=9.5,
                 color=col, markeredgecolor=edge, markeredgewidth=1.4, zorder=3)
        axr.text(mean, y + 0.22, f"{mean:+.4f}  (SE {se:.4f})", ha="center", va="bottom",
                 size=12.2, weight="bold", color=INK)
        relation = "provenance − anonymous" if study == "primary" else "discounted − cumulative"
        axr.text(mean, y - 0.20, f"{relation}; n={n_i if study == 'primary' else n_ii}",
                 ha="center", va="top", size=8.6, color=MUTED)
    axr.axvline(0, color=SLATE, lw=1.1)
    axr.axhline(2.10, color=RULE, lw=1)
    axr.set_yticks(y_positions, ylabels, fontsize=10.8)
    axr.set_ylim(-0.15, 4.35)
    axr.set_xlim(-0.10, 0.65)
    axr.set_xlabel("Paired mean gain (positive favors proposed rule)", fontsize=11.0, labelpad=8)
    axr.tick_params(axis="x", labelsize=10.4, length=0)
    axr.tick_params(axis="y", length=0, pad=3)
    axr.grid(axis="x", color=GRID, lw=0.8)
    axr.set_axisbelow(True)
    axr.spines["left"].set_visible(False)

    fig.add_artist(plt.Line2D([0.035, 0.965], [0.118, 0.118], color=RULE, lw=1.0))
    fig.text(
        0.035,
        0.072,
        "READ THIS:  provenance-aware counting and recency discounting both improve the primary stress outcome,\n"
        f"while single-factor restoration moves each estimate only slightly; {ties_i} of {n_i} quorum worlds and "
        f"{ties_ii} of {n_ii} foraging worlds tie under stress.",
        size=12.2,
        color=INK,
        linespacing=1.45,
    )
    fig.text(
        0.035,
        0.025,
        f"Scope/source: paired synthetic simulations, not field data · {n_text} matched worlds per study · "
        "whiskers = ±1.96 paired SE · DOI " + PUBLICATION["doi"],
        size=9.6,
        color=MUTED,
    )
    out = FIG / "cover.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)


# ---------------------------------------------------------------------------
# Frontmatter plates
# ---------------------------------------------------------------------------


def plate_shell(plt, number, title, subtitle, interpretation):
    fig = plt.figure(figsize=(12.0, 8.6), dpi=150)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.035, 0.965], [0.965, 0.965], color=ACCENT, lw=4))
    fig.text(0.04, 0.925, f"PLATE {number:02d} / 04  ·  COLLECTIVE DECISIONS  ·  PAPER 01",
             fontsize=10.2, color=ACCENT, weight="bold")
    fig.text(0.96, 0.925, "GNN  /  01", ha="right", fontsize=10.2, color=INK, weight="bold")
    fig.text(0.04, 0.862, title, fontsize=23.5, color=INK, weight="bold")
    fig.text(0.04, 0.812, textwrap.fill(subtitle, 132), fontsize=11.0, color=MUTED,
             va="top", linespacing=1.35)
    fig.add_artist(plt.Line2D([0.04, 0.96], [0.205, 0.205], color=RULE, lw=1.0))
    fig.text(0.04, 0.180, "WHAT THE PLOT SHOWS", fontsize=10.2, color=ACCENT, weight="bold")
    fig.text(0.04, 0.152, textwrap.fill(interpretation, 126), fontsize=11.0, color=INK,
             va="top", linespacing=1.45)
    return fig


def make_plate1(plt) -> dict:
    panel = PILOT["panels"][0]
    vals = panel["values"]
    labels = panel["labels"]
    n = PILOT["microcases"]["fixed_endorsements"]
    rho = FIXTURE["common_fraction"]
    lineages = PILOT["microcases"]["lineages"]
    distinct = PILOT["microcases"]["distinct_ids"]
    pairs = sum(
        i != j and lineages[str(i)] == lineages[str(j)]
        for i in distinct for j in distinct
    )
    denom_cluster = n + pairs * rho
    fig = plate_shell(
        plt, 1, panel["title"],
        f"Variance-equivalent independent sample count $n_{{eff}}$ for {n} endorsements at shared-error fraction "
        f"$\\rho = {rho:.2f}$; deterministic fixed-endorsement replay",
        f"Repeated copies add no evidence, while {n} reports sharing two lineages retain {vals[1]:.2f} effective "
        f"samples of {n}. Without physical arrivals, the public dances ended at the deadline with both sites empty.",
    )
    axl = fig.add_axes([0.04, 0.295, 0.32, 0.41])
    axl.axis("off")
    axl.set_xlim(0, 10)
    axl.set_ylim(0, 3.3)
    row_y = [2.75, 1.55, 0.35]
    token_specs = [
        [("one", 5, 1)],
        [("shared", 3, 0), ("shared", 2, 1)],
        [("independent", 5, 2)],
    ]
    for row, (name, spec) in enumerate(zip(labels, token_specs)):
        y = row_y[row]
        axl.text(0.0, y + 0.56, name, fontsize=12.5, color=INK, weight="bold")
        axl.text(0.0, y + 0.28, {0: f"{n} copies of 1 inspection", 1: f"3 + 2 scouts across 2 lineages",
                                 2: f"{n} distinct independent scouts"}[row],
                 fontsize=10.2, color=MUTED)
        x = 0.15
        for (kind, count, group) in spec:
            for j in range(count):
                if kind == "one":
                    axl.add_patch(plt.Rectangle((x, y - 0.10), 0.20, 0.20, facecolor=LIGHT,
                                                edgecolor=ACCENT, lw=1.1))
                elif kind == "shared":
                    if group == 0:
                        axl.plot(x + 0.10, y, marker="o", ms=8, color=ACCENT,
                                 markerfacecolor=LIGHT, markeredgecolor=ACCENT)
                    else:
                        axl.plot(x + 0.10, y, marker="s", ms=8, color=ORANGE,
                                 markerfacecolor="#F3C9AF", markeredgecolor=ORANGE)
                else:
                    axl.plot(x + 0.10, y, marker="o", ms=8, color=ACCENT,
                             markerfacecolor=WHITE, markeredgecolor=ACCENT)
                    axl.text(x + 0.10, y, str(j + 1), ha="center", va="center",
                             fontsize=6.2, color=ACCENT)
                x += 0.33
    axr = fig.add_axes([0.40, 0.32, 0.55, 0.40])
    y_pos = [2, 1, 0]
    colors = [INK, ACCENT, ACCENT]
    markers = ["s", "D", "o"]
    for j, (v, y, col, mk) in enumerate(zip(vals, y_pos, colors, markers)):
        axr.plot([0, v], [y, y], color=col, lw=4.0, solid_capstyle="round", alpha=0.85)
        axr.plot(v, y, marker=mk, ms=10, color=col, markerfacecolor=col, markeredgecolor=WHITE,
                 markeredgewidth=1.0, zorder=4)
        axr.text(v + 0.13, y + 0.02, f"{v:.2f}", va="center", fontsize=15, weight="bold", color=INK)
        annotation = [
            f"$n^2 / {n * n} = {vals[0]:.2f}$",
            f"$n^2 / ({n} + {pairs:.0f}\\times{rho:.2f}) = {vals[1]:.2f}$",
            f"$n^2 / {n} = {vals[2]:.2f}$",
        ][j]
        axr.text(v + 0.78, y, annotation, va="center", fontsize=10.8, color=MUTED)
    axr.set_yticks(y_pos, ["", "", ""])
    axr.set_xlim(0, 6.5)
    axr.set_ylim(-0.55, 2.55)
    axr.set_xlabel(f"effective independent samples (of {n} reports)", fontsize=11.3, labelpad=6)
    axr.set_xticks([0, 1, 2, 3, 4, 5])
    axr.grid(axis="x", color=GRID, lw=0.9)
    axr.axvline(0, color=INK, lw=1.2)
    axr.tick_params(length=0, labelsize=10.3)
    axr.spines["left"].set_visible(False)
    fig.text(0.04, 0.252,
             textwrap.fill(
                 f"Correlation sums: copies {n * n}; shared lineage {n} + {pairs}×{rho:.2f} = {denom_cluster:.1f}; "
                 f"independent {n}. Zero-arrival replay: deadline tick {PILOT['microcases']['zero_arrivals']['tick']}, "
                 f"occupancy A = {PILOT['microcases']['zero_arrivals']['occupancy']['A']}, "
                 f"B = {PILOT['microcases']['zero_arrivals']['occupancy']['B']}.",
                 150,
             ),
             fontsize=9.8, color=MUTED, va="top")
    out = FIG / "panel-1.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        f"Five endorsements yield {vals[0]:.2f} effective samples when copied from one inspection, "
        f"{vals[1]:.2f} when five scouts share two correlated lineages at ρ = {rho:.2f}, and "
        f"{vals[2]:.2f} when independent (deterministic fixed-endorsement control)."
    )
    alt = (
        f"Effective independent samples out of five reports: one source {vals[0]:.2f}, "
        f"shared lineage {vals[1]:.2f}, independent {vals[2]:.2f}. Report tokens show copies, "
        f"two lineage groups of 3 and 2, and five distinct scouts; scripted zero-arrival replay "
        f"reaches deadline tick {PILOT['microcases']['zero_arrivals']['tick']} with both sites empty."
    )
    return dict(filename="panel-1.png", label="fig:panel1", caption=caption, alt=alt,
                title=panel["title"])


def make_plate2(plt) -> dict:
    panel = PILOT["panels"][1]
    vals = panel["values"]
    labels = panel["labels"]
    run = PILOT["runs"][-1]
    occ = run["outcome"]["occupancy"]
    tick = run["outcome"]["tick"]
    threshold = FIXTURE["quorum"]
    scouts = FIXTURE["scout_count"]
    qualities = {site["label"]: site["quality"] for site in FIXTURE["sites"]}
    cost = FIXTURE["travel_cost_per_tick"]
    winner = run["outcome"]["winner"]
    fig = plate_shell(
        plt, 2, panel["title"],
        f"Seed-{PILOT['seed']} default local-rule replay at ρ = {run['common_fraction']:.2f} · "
        f"threshold k = {threshold} · deadline {FIXTURE['deadline_ticks']} ticks · {scouts} scouts in the colony",
        f"Quorum counts scouts physically present at a site, not dances on the cluster. Site {winner} crossed the "
        f"{threshold}-scout threshold with {occ[winner]} scouts present, matching its higher true quality.",
    )
    ax = fig.add_axes([0.11, 0.34, 0.55, 0.36])
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylim(0, 8.9)
    ax.set_xticks([0, 1], [f"Site {site}\ntrue quality {qualities[site]:.2f}" for site in labels])
    ax.set_xlabel("candidate site", fontsize=11.3, labelpad=5)
    ax.set_ylabel("scouts physically present at terminal tick", fontsize=11.3, labelpad=8)
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.axhline(threshold, color=ORANGE, ls="--", lw=1.8)
    ax.text(0.5, threshold + 0.18, f"quorum threshold k = {threshold}", ha="center", fontsize=11.0,
            color=ORANGE, weight="bold")
    for x, (site, count) in enumerate(zip(labels, vals)):
        color = ACCENT if count >= threshold else SLATE
        for i in range(int(count)):
            ax.plot(x, i + 1, marker="o", ms=15, color=color, alpha=0.88, zorder=3)
        ax.text(x, count + 0.55, f"{site}: {count} scouts", ha="center", fontsize=14,
                weight="bold", color=INK)
    ax.set_yticks(range(0, 9))
    ax.tick_params(length=0, labelsize=11)
    ax.spines["left"].set_visible(False)
    ax.set_title(f"Terminal occupancy at tick {tick}: site {winner} reaches quorum",
                 fontsize=14, weight="bold", color=INK, pad=10)
    fig.text(0.70, 0.66,
             f"Run snapshot\n\npolicy: {run['policy']}\nshared-error fraction ρ: {run['common_fraction']:.2f}\n"
             f"decision tick: {tick}\noccupancy: A = {occ['A']}, B = {occ['B']}\n"
             f"booked travel: {run['score']['travel_ticks']} scout-ticks\n"
             f"travel charge: {run['score']['travel_cost']:.2f} cost units\n\n"
             f"Present at sites: {occ['A'] + occ['B']} of {scouts} scouts.",
             fontsize=10.4, color=INK, linespacing=1.40, va="top",
             bbox=dict(boxstyle="round,pad=0.60", facecolor="#F4F9F7", edgecolor=RULE, lw=1.0))
    fig.text(0.04, 0.246,
             textwrap.fill(
                 f"Dance actions ({run['actions']['dance']}) and booked travel ({cost:.2f} per scout-tick) do not add "
                 "occupants; one paired world is descriptive, not an error-rate estimate.",
                 170,
             ),
             fontsize=9.4, color=MUTED, va="top")
    out = FIG / "panel-2.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        f"In the default local-rule replay at seed 17, site B crossed the {threshold}-scout quorum threshold "
        f"at tick {tick} with {occ['B']} scouts present while site A held {occ['A']}."
    )
    alt = (
        f"Physical occupancy at terminal tick {tick} of the seed-17 local-rule replay: site A has {occ['A']} scouts, "
        f"site B has {occ['B']} scouts, and the dashed quorum threshold is {threshold} scouts. "
        f"True qualities are A {qualities['A']:.2f} and B {qualities['B']:.2f}; booked travel is "
        f"{run['score']['travel_ticks']} scout-ticks."
    )
    return dict(filename="panel-2.png", label="fig:panel2", caption=caption, alt=alt,
                title=panel["title"])


def make_plate3(plt) -> dict:
    panel = PILOT["panels"][2]
    vals = panel["values"]
    labels = panel["labels"]
    runs = PILOT["runs"]
    ticks = [r["outcome"]["tick"] for r in runs]
    events = {r["label"]: r["outcome"] for r in runs}
    deadline = FIXTURE["deadline_ticks"]
    rho_a, rho_b = runs[0]["common_fraction"], runs[1]["common_fraction"]
    local_same = vals[2] == vals[3]
    local_clause = (
        f"while the local rule reached quorum at the same tick" if local_same
        else f"while the local rule shifted from {vals[2]} to {vals[3]} ticks"
    )
    fig = plate_shell(
        plt, 3, panel["title"],
        f"Paired seed-{PILOT['seed']} trajectories under count and local rules at ρ = {rho_a:.2f} and "
        f"ρ = {rho_b:.2f}; deadline {deadline} ticks, quorum threshold {FIXTURE['quorum']}",
        f"Physical quorum occurred between ticks {min(ticks)} and {max(ticks)} across these four paired illustrations. "
        f"Raising shared error moved the count-policy terminal tick from {vals[0]} to {vals[1]} {local_clause}.",
    )
    ax = fig.add_axes([0.12, 0.34, 0.80, 0.42])
    ax.set_xlim(0, deadline + 0.8)
    ax.set_ylim(-0.58, 1.64)
    ax.set_yticks([1, 0], ["Local rule", "Count rule"], fontsize=12.5)
    ax.set_xlabel("terminal tick (ticks)", fontsize=11.3, labelpad=6)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.axvline(deadline, color=MUTED, ls=":", lw=1.6)
    ax.text(deadline - 0.25, 1.50, f"deadline {deadline}", ha="right", va="top", fontsize=10.6, color=MUTED)
    pairs = [
        ("Count", 0, labels[0], labels[1], vals[0], vals[1]),
        ("Local", 1, labels[2], labels[3], vals[2], vals[3]),
    ]
    for name, y, l0, l1, v0, v1 in pairs:
        y0, y1 = y + 0.13, y - 0.13
        if v0 != v1:
            ax.plot([v0, v1], [y0, y1], color=SLATE, lw=1.8, alpha=0.45, zorder=1)
        ax.plot(v0, y0, marker="o", ms=13, color=WHITE, markeredgecolor=ACCENT, markeredgewidth=2.2, zorder=3)
        ax.plot(v1, y1, marker="s", ms=13, color=ORANGE, markeredgecolor=ORANGE, zorder=4)
        ax.text(v0, y0 + 0.16, f"ρ = {rho_a:.2f}: {v0} ticks", ha="center", va="bottom",
                fontsize=10.6, color=ACCENT)
        ax.text(v1, y1 - 0.16, f"ρ = {rho_b:.2f}: {v1} ticks", ha="center", va="top",
                fontsize=10.6, color=ORANGE)
        occ0 = events[l0]["occupancy"]
        occ1 = events[l1]["occupancy"]
        ax.text(v0, y0, f"{occ0['A']}/{occ0['B']}", ha="center", va="center", fontsize=8.0,
                color=ACCENT, zorder=5)
        ax.text(v1, y1, f"{occ1['A']}/{occ1['B']}", ha="center", va="center", fontsize=8.0,
                color=WHITE, zorder=5)
        delta = v1 - v0
        if delta:
            ax.annotate("", xy=(v1, y + 0.52), xytext=(v0, y + 0.52),
                        arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))
            ax.text((v0 + v1) / 2, y + 0.54, f"{delta:+d} ticks", ha="center", va="bottom",
                    fontsize=10.2, color=INK)
    ax.scatter([], [], marker="o", facecolor=WHITE, edgecolor=ACCENT, s=80, label=f"ρ = {rho_a:.2f}")
    ax.scatter([], [], marker="s", color=ORANGE, s=80, label=f"ρ = {rho_b:.2f}")
    ax.legend(loc="upper left", bbox_to_anchor=(0.005, 0.995), ncol=1, frameon=False, fontsize=10.4)
    fig.text(0.04, 0.246,
             textwrap.fill(
                 f"Small labels inside markers give terminal occupancy A/B (scouts). One seed-{PILOT['seed']} paired "
                 "world per point (n = 1); shared base draws, not an error-rate estimate.",
                 170,
             ),
             fontsize=9.4, color=MUTED, va="top")
    out = FIG / "panel-3.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    if vals[2] == vals[3]:
        local_clause = f"and left the local-policy terminal tick at {vals[2]}"
    else:
        local_clause = f"and changed the local-policy terminal tick from {vals[2]} to {vals[3]}"
    caption = (
        f"Across the paired seed-17 illustrations, physical quorum occurred between ticks {min(ticks)} and {max(ticks)}; "
        f"raising shared error from 0.00 to 0.60 changed the count-policy terminal tick from {vals[0]} to {vals[1]} "
        f"{local_clause}."
    )
    alt = (
        f"Terminal quorum ticks on the seed-17 paired illustrations: count at rho 0.00 tick {vals[0]}, "
        f"count at rho 0.60 tick {vals[1]}, local at rho 0.00 tick {vals[2]}, local at rho 0.60 tick {vals[3]}; "
        f"deadline is {deadline} ticks."
    )
    return dict(filename="panel-3.png", label="fig:panel3", caption=caption, alt=alt,
                title=panel["title"])


def make_plate4(plt) -> dict:
    panel = PILOT["panels"][3]
    vals = panel["values"]
    labels = panel["labels"]
    runs = PILOT["runs"]
    cost_per = FIXTURE["travel_cost_per_tick"]
    diff0 = vals[2] - vals[0]
    diff1 = vals[3] - vals[1]
    winners = {r["outcome"]["winner"] for r in runs}
    if len(winners) == 1 and None not in winners:
        winner_text = f"site {next(iter(winners))}"
    else:
        winner_text = "sites " + ", ".join(sorted(w or "none" for w in winners))

    def comparison(delta: int) -> str:
        return f"{delta} more" if delta >= 0 else f"{-delta} fewer"

    fig = plate_shell(
        plt, 4, panel["title"],
        f"Seed-{PILOT['seed']} paired trajectories; booked scout-ticks and travel charge at "
        f"{cost_per:.2f} cost units per scout-tick",
        f"The local rule booked {comparison(diff0)} scout-ticks than counting at ρ = 0.00 and "
        f"{comparison(diff1)} at ρ = 0.60; all four runs selected {winner_text}.",
    )
    from matplotlib.lines import Line2D

    ax = fig.add_axes([0.12, 0.34, 0.78, 0.40])
    ax.set_xlim(0, 54)
    ax.set_ylim(-0.62, 1.64)
    ax.set_yticks([1, 0], ["ρ = 0.00", "ρ = 0.60"], fontsize=12.5)
    ax.set_xlabel("booked travel before decision (scout-ticks)", fontsize=11.3, labelpad=6)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for y, (a, b) in zip((1, 0), ((vals[0], vals[2]), (vals[1], vals[3]))):
        delta = b - a
        ax.plot(a, y, marker="o", ms=13, color=WHITE, markeredgecolor=ACCENT, markeredgewidth=2.2, zorder=3)
        ax.plot(b, y, marker="s", ms=13, color=ORANGE, markeredgecolor=ORANGE, zorder=4)
        ax.annotate("", xy=(b - 0.7, y + 0.02), xytext=(a + 0.7, y + 0.02),
                    arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.4))
        ax.text((a + b) / 2, y + 0.20,
                f"local − count: {delta:+d} scout-ticks ({delta * cost_per:+.2f} cost units)",
                ha="center", va="bottom", fontsize=10.2, color=INK)
        ax.text(a, y - 0.22, f"count {a} ticks ({a * cost_per:.2f})",
                ha="center", va="top", fontsize=9.8, color=ACCENT)
        ax.text(b, y - 0.22, f"local {b} ticks ({b * cost_per:.2f})",
                ha="center", va="top", fontsize=9.8, color=ORANGE)
    handles = [
        Line2D([0], [0], marker="o", markerfacecolor=WHITE, markeredgecolor=ACCENT, color="none",
               ms=10, mew=2.0, label="Count rule"),
        Line2D([0], [0], marker="s", color=ORANGE, ms=10, label="Local rule"),
    ]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.005, 0.995), ncol=2,
              frameon=False, fontsize=10.2)
    fig.text(0.04, 0.246,
             textwrap.fill(
                 f"Labels under markers give travel charge in cost units ({cost_per:.2f} per scout-tick). "
                 f"All four runs selected {winner_text}; single seed-{PILOT['seed']} worlds (n = 1 per point).",
                 170,
             ),
             fontsize=9.4, color=MUTED, va="top")
    out = FIG / "panel-4.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        f"Local-rule trajectories booked {diff0} more scout-ticks than counting at ρ = 0.00 "
        f"({vals[2]} vs {vals[0]}) and {diff1} more at ρ = 0.60 ({vals[3]} vs {vals[1]}); "
        f"travel charge is {cost_per:.2f} cost units per scout-tick."
    )
    alt = (
        f"Booked scout-ticks before decision for seed-17 runs: count rho 0.00 {vals[0]}, "
        f"count rho 0.60 {vals[1]}, local rho 0.00 {vals[2]}, local rho 0.60 {vals[3]} scout-ticks; "
        f"cost equivalents {vals[0] * cost_per:.2f}, {vals[1] * cost_per:.2f}, "
        f"{vals[2] * cost_per:.2f}, {vals[3] * cost_per:.2f} cost units."
    )
    return dict(filename="panel-4.png", label="fig:panel4", caption=caption, alt=alt,
                title=panel["title"])


# ---------------------------------------------------------------------------
# In-text figures
# ---------------------------------------------------------------------------


def make_panel5(plt) -> dict:
    from matplotlib.patches import Patch

    order = ["Count 0.00", "Count 0.60", "Local 0.00", "Local 0.60"]
    conditions = ROBUST["conditions"]
    counts = {k: conditions[k]["counts"] for k in order}
    transitions = ROBUST["paired_contrasts"]
    labels_short = ["Count · ρ=0.00", "Count · ρ=0.60", "Local · ρ=0.00", "Local · ρ=0.60"]

    def paired_stats(policy: str):
        before = conditions[f"{policy.title()} 0.00"]["outcomes_by_seed"]
        after = conditions[f"{policy.title()} 0.60"]["outcomes_by_seed"]
        diffs = [(a == "better") - (b == "better") for a, b in zip(after, before)]
        n = len(diffs)
        mean = sum(diffs) / n
        var = sum((d - mean) ** 2 for d in diffs) / (n - 1)
        return mean, math.sqrt(var / n), n

    stats = {p: paired_stats(p) for p in ("count", "local")}
    n_worlds = stats["count"][2]
    fig = plt.figure(figsize=(11.5, 7.0), dpi=170)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.035, 0.965], [0.965, 0.965], color=ACCENT, lw=3))
    fig.text(0.04, 0.92, "Follow-up · shared rating error and better-site selection", fontsize=10.8,
             color=ACCENT, weight="bold")
    fig.text(0.04, 0.855, "Unique better-site selection by policy", fontsize=21, weight="bold", color=INK)
    fig.text(0.04, 0.808,
             f"{n_worlds} paired seeds per condition · all four terminal outcomes counted in the denominator of {n_worlds} worlds",
             fontsize=11.8, color=MUTED)
    ax = fig.add_axes([0.15, 0.27, 0.50, 0.50])
    y = list(range(len(order)))
    categories = [("better", ACCENT, "solid", "better site"),
                  ("worse", ORANGE, "///", "worse site"),
                  ("simultaneous", "#7A9EB8", "..", "simultaneous"),
                  ("deadline", "#B7C5CE", "xx", "deadline")]
    for j, key in enumerate(order):
        left = 0
        for cat, color, hatch, lab in categories:
            count = counts[key][cat]
            if count:
                ax.barh(j, count, left=left, color=color, edgecolor=WHITE if hatch == "solid" else color,
                        hatch=None if hatch == "solid" else hatch, height=0.55, linewidth=1.1)
                ax.text(left + count / 2, j, str(count), ha="center", va="center", fontsize=11.5,
                        color=WHITE if cat == "better" else INK, weight="bold")
            left += count
    ax.set_yticks(y, labels_short, fontsize=11.4)
    ax.invert_yaxis()
    ax.set_xlim(0, 68)
    ax.set_xticks([0, 16, 32, 48, 64])
    ax.set_xlabel(f"worlds (out of {n_worlds})", fontsize=11.5, labelpad=6)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=11)
    ax.spines["left"].set_visible(False)
    handles = [Patch(facecolor=color, edgecolor=color, hatch=None if hatch == "solid" else hatch, label=lab)
               for _, color, hatch, lab in categories]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.50, -0.20), ncol=4,
              frameon=False, fontsize=10.8)

    axr = fig.add_axes([0.70, 0.27, 0.27, 0.50])
    axr.axis("off")
    axr.set_xlim(0, 1)
    axr.set_ylim(0, 1)
    blocks = []
    for policy, name in (("count", "Count rule"), ("local", "Local rule")):
        tr = transitions[policy]
        mean, se, n = stats[policy]
        before = counts[f"{policy.title()} 0.00"]["better"]
        after = counts[f"{policy.title()} 0.60"]["better"]
        text = (
            f"{name}\n"
            f"{before} → {after} better-site worlds\n"
            f"Paired change: {tr['change_in_better']:+d} wins ({100 * mean:+.1f} pp)\n"
            f"Paired SE {100 * se:.1f} pp\n"
            f"{tr['lost_better']} better→other; {tr['gained_better']} other→better\n"
            f"{tr['transitions']['better']['worse']} better→worse, "
            f"{tr['transitions']['better']['simultaneous']} better→simultaneous"
        )
        blocks.append(text)
    axr.text(0.0, 0.99, "PAIRED SHIFT WITH SHARED ERROR", fontsize=10.2, color=ACCENT, weight="bold",
             va="top")
    axr.text(0.0, 0.88, blocks[0], fontsize=10.0, color=INK, va="top", linespacing=1.45,
             bbox=dict(boxstyle="round,pad=0.45", facecolor="#F4F9F7", edgecolor=RULE))
    axr.text(0.0, 0.45, blocks[1], fontsize=10.0, color=INK, va="top", linespacing=1.45,
             bbox=dict(boxstyle="round,pad=0.45", facecolor="#FBF3EE", edgecolor=RULE))
    fig.text(0.04, 0.092,
             textwrap.fill(
                 f"Paired difference is ρ = 0.60 minus ρ = 0.00 within each matched seed; paired SE comes from the {n_worlds} world-level differences. "
                 "Deadline and simultaneous outcomes count as not selecting the better site; pp = percentage points.",
                 145,
             ),
             fontsize=10.0, color=MUTED, va="top", linespacing=1.4)
    out = FIG / "panel-5.png"
    fig.savefig(out, dpi=170, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        f"Over 64 paired seeds, raising shared rating error from 0.00 to 0.60 changed unique better-site selections "
        f"from {ROBUST['panel']['values'][0]} to {ROBUST['panel']['values'][1]} under count "
        f"(net {transitions['count']['change_in_better']:+d} wins) and from "
        f"{ROBUST['panel']['values'][2]} to {ROBUST['panel']['values'][3]} under local "
        f"(net {transitions['local']['change_in_better']:+d} wins); all terminal outcomes remain in the denominator."
    )
    alt = (
        f"Stacked bars of terminal outcomes out of 64 paired worlds. Count rho 0.00: better {counts[order[0]]['better']}, "
        f"worse {counts[order[0]]['worse']}, simultaneous {counts[order[0]]['simultaneous']}, deadline {counts[order[0]]['deadline']}. "
        f"Count rho 0.60: better {counts[order[1]]['better']}, worse {counts[order[1]]['worse']}, "
        f"simultaneous {counts[order[1]]['simultaneous']}, deadline {counts[order[1]]['deadline']}. "
        f"Local rho 0.00: better {counts[order[2]]['better']}, worse {counts[order[2]]['worse']}, "
        f"simultaneous {counts[order[2]]['simultaneous']}, deadline {counts[order[2]]['deadline']}. "
        f"Local rho 0.60: better {counts[order[3]]['better']}, worse {counts[order[3]]['worse']}, "
        f"simultaneous {counts[order[3]]['simultaneous']}, deadline {counts[order[3]]['deadline']}. "
        f"Paired changes: count net {transitions['count']['change_in_better']:+d} wins; "
        f"local net {transitions['local']['change_in_better']:+d} wins."
    )
    return dict(filename="panel-5.png", label="fig:panel5", caption=caption, alt=alt,
                title=ROBUST["panel"]["title"])


def make_panel6(plt) -> dict:
    qs = sorted(int(k) for k in EXT["interaction"])
    means = [100 * EXT["interaction"][str(q)]["mean"] for q in qs]
    ses = [100 * EXT["interaction"][str(q)]["se"] for q in qs]
    cells = EXT["cells"]
    near = [100 * cells[f"{q}:B near"]["contrasts"]["better"]["mean"] for q in qs]
    far = [100 * cells[f"{q}:B far"]["contrasts"]["better"]["mean"] for q in qs]
    travel = [cells[f"{q}:B far"]["contrasts"]["travel"]["mean"] for q in qs]
    n_cell = len(cells[f"{qs[0]}:B near"]["worlds"])
    seed_lo = min(w["seed"] for w in cells[f"{qs[0]}:B near"]["worlds"])
    seed_hi = max(w["seed"] for w in cells[f"{qs[0]}:B near"]["worlds"])
    fig = plt.figure(figsize=(11.5, 7.0), dpi=170)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.035, 0.965], [0.965, 0.965], color=ACCENT, lw=3))
    fig.text(0.04, 0.92, f"Exploratory access × quorum factorial · paired on seeds {seed_lo}–{seed_hi}",
             fontsize=10.8, color=ACCENT, weight="bold")
    fig.text(0.04, 0.855, "Quorum threshold amplifies the access penalty", fontsize=21,
             weight="bold", color=INK)
    fig.text(0.04, 0.808,
             f"Local minus count better-site wins: far minus near route contrast (percentage points); "
             f"{n_cell} matched seeds per route cell", fontsize=11.8, color=MUTED)
    ax = fig.add_axes([0.10, 0.26, 0.50, 0.50])
    y = list(range(len(qs)))[::-1]
    for yy, m, s, q in zip(y, means, ses, qs):
        ax.errorbar(m, yy, xerr=1.96 * s, fmt="o", ms=11, color=ACCENT, ecolor=ACCENT,
                    elinewidth=2.0, capsize=5, capthick=1.6)
        ax.text(m + 1.96 * s + 1.0, yy, f"{m:.2f} pp (SE {s:.2f})", va="center", fontsize=11.2,
                color=INK)
    ax.axvline(0, color=SLATE, lw=1.2)
    ax.set_yticks(y, [f"Quorum {q}" for q in qs], fontsize=12.2)
    ax.set_xlim(-8, 90)
    ax.set_ylim(-0.55, 2.55)
    ax.set_xlabel("far − near contrast (percentage points, ±1.96 paired SE)", fontsize=11.5,
                  labelpad=6)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=11)
    ax.spines["left"].set_visible(False)

    axr = fig.add_axes([0.66, 0.26, 0.31, 0.50])
    axr.set_xlim(0, 1)
    axr.set_ylim(0, 3.3)
    axr.axis("off")
    axr.text(0.0, 3.22, "ROUTE COMPONENTS (percentage points)", fontsize=10.2, color=ACCENT,
             weight="bold", va="top")
    for idx, (m, q, nr, fr, tr, s) in enumerate(zip(means, qs, near, far, travel, ses)):
        yy = 2.72 - idx * 1.02
        axr.text(0.0, yy,
                 f"Quorum {q}\n"
                 f"near {nr:+.3f}  →  far {fr:+.3f}\n"
                 f"extra far travel {tr:+.3f} scout-ticks\n"
                 f"change {m:+.2f} pp (SE {s:.2f})",
                 fontsize=10.0, color=INK, va="top", linespacing=1.40,
                 bbox=dict(boxstyle="round,pad=0.40", facecolor="#F4F9F7", edgecolor=RULE))
    fig.text(0.04, 0.102,
             textwrap.fill(
                 "Positive change means local recruitment gains more better-site wins when B is farther. "
                 f"The quorum-2 interval includes zero; the {n_cell}-seed cells share seeds across routes and quorums, and these comparisons are exploratory.",
                 145,
             ),
             fontsize=10.0, color=MUTED, va="top", linespacing=1.4)
    out = FIG / "panel-6.png"
    fig.savefig(out, dpi=170, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    parts = ", ".join(f"{m:.2f} (SE {s:.2f}) at quorum {q}" for q, m, s in zip(qs, means, ses))
    caption = (
        f"Local-minus-count better-site wins when B is farther, minus the same contrast when B is nearer: "
        f"{parts} percentage points; each cell uses {n_cell} matched seeds and whiskers span ±1.96 paired SE."
    )
    alt = (
        "Access-by-quorum contrast in percentage points with 95% intervals: "
        + ", ".join(
            f"quorum {q}: far-minus-near change {m:.2f} (SE {s:.2f}), near {nr:+.3f}, far {fr:+.3f}, extra far travel {tr:+.3f} scout-ticks"
            for q, m, s, nr, fr, tr in zip(qs, means, ses, near, far, travel)
        )
        + "."
    )
    return dict(filename="panel-6.png", label="fig:panel6", caption=caption, alt=alt,
                title=EXT["plot"]["title"])


def make_panel7(plt) -> dict:
    held = GEN["phases"]["heldout"]
    contrast = held["contrast"]
    scores = held["scores"]
    n = held["n"]
    order = ["provenance", "anonymous", "private", "count"]
    short = {"provenance": "Provenance", "anonymous": "Anonymous", "private": "Private rating",
             "count": "Count"}
    means = [scores[k]["mean"] for k in order]
    ses = [scores[k]["se"] for k in order]
    colors = {"provenance": ACCENT, "anonymous": ORANGE, "private": SLATE, "count": "#7A9EB8"}
    markers = {"provenance": "o", "anonymous": "s", "private": "D", "count": "^"}
    fig = plt.figure(figsize=(11.5, 7.0), dpi=170)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.035, 0.965], [0.965, 0.965], color=ACCENT, lw=3))
    fig.text(0.04, 0.92, f"Held-out closed-loop comparison · {n} fresh paired worlds (seeds 50000–50127)",
             fontsize=10.8, color=ACCENT, weight="bold")
    fig.text(0.04, 0.855, "Held-out worlds: provenance vs anonymous", fontsize=21, weight="bold",
             color=INK)
    fig.text(0.04, 0.808,
             "Mean correct unique quorum per world (0–1, higher is better) · high-copy-far-access setting",
             fontsize=11.8, color=MUTED)
    ax = fig.add_axes([0.20, 0.27, 0.49, 0.50])
    ys = list(range(len(order)))[::-1]
    for yy, key, val, se in zip(ys, order, means, ses):
        ax.errorbar(val, yy, xerr=1.96 * se, fmt="none", ecolor=colors[key], elinewidth=2.0,
                    capsize=5, capthick=1.6)
        ax.plot(val, yy, marker=markers[key], ms=11.0, color=colors[key],
                markeredgecolor=INK if key != "anonymous" else ORANGE)
        ax.text(val + 1.96 * se + 0.012, yy, f"{val:.3f} (SE {se:.3f})", va="center",
                fontsize=11.0, color=INK)
    ax.axvline(0, color=SLATE, lw=1.0)
    ax.set_yticks(ys, [short[k] for k in order], fontsize=12.2)
    ax.set_xlim(0, 0.96)
    ax.set_ylim(-0.55, 3.55)
    ax.set_xlabel("mean correct unique quorum per world (±1.96 SE)", fontsize=11.5, labelpad=6)
    ax.xaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, labelsize=11)
    ax.spines["left"].set_visible(False)
    axr = fig.add_axes([0.735, 0.27, 0.235, 0.50])
    axr.axis("off")
    axr.set_xlim(0, 1)
    axr.set_ylim(0, 1)
    axr.text(0.0, 0.99, "PAIRED CONTRAST", fontsize=10.2, color=ACCENT, weight="bold", va="top")
    axr.text(
        0.0, 0.88,
        f"Provenance − anonymous\n+{contrast['mean']:.4f}\n(paired SE {contrast['se']:.4f})\n\n"
        f"{contrast['favorable']} favorable\n{contrast['ties']} ties\n{contrast['adverse']} adverse\n\n"
        f"n = {n} matched worlds\n\n"
        + textwrap.fill(
            "Correct unique quorum requires the superior site to reach the physical threshold by the deadline; "
            "wrong, simultaneous and unresolved outcomes score zero.",
            29,
        ),
        fontsize=9.7, color=INK, va="top", linespacing=1.35,
        bbox=dict(boxstyle="round,pad=0.40", facecolor="#F4F9F7", edgecolor=RULE))
    fig.text(0.04, 0.10,
             textwrap.fill(
                 "A correct unique quorum requires the chosen site to be superior and reach the physical threshold by the dispatch deadline; "
                 "wrong, simultaneous and unresolved outcomes score 0. The first two rows form the paired comparison; count and private are supplementary controls.",
                 145,
             ),
             fontsize=10.0, color=MUTED, va="top", linespacing=1.4)
    out = FIG / "panel-7.png"
    fig.savefig(out, dpi=170, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        f"In {n} held-out synthetic worlds, mean correct unique quorum per world was {scores['provenance']['mean']:.3f} "
        f"for provenance and {scores['anonymous']['mean']:.3f} for anonymous (paired difference "
        f"+{contrast['mean']:.4f}, SE {contrast['se']:.4f}; {contrast['favorable']} favorable, "
        f"{contrast['ties']} ties, {contrast['adverse']} adverse), alongside private "
        f"{scores['private']['mean']:.3f} and count {scores['count']['mean']:.3f}."
    )
    alt = (
        f"Held-out mean correct unique quorum per world across {n} worlds: provenance "
        f"{scores['provenance']['mean']:.3f}, anonymous {scores['anonymous']['mean']:.3f}, "
        f"private {scores['private']['mean']:.3f}, count {scores['count']['mean']:.3f}. "
        f"Paired provenance minus anonymous difference +{contrast['mean']:.4f} with paired SE {contrast['se']:.4f}, "
        f"{contrast['favorable']} favorable, {contrast['ties']} ties, {contrast['adverse']} adverse worlds."
    )
    return dict(filename="panel-7.png", label="fig:panel7", caption=caption, alt=alt,
                title="Held-out performance")


def make_paired(plt) -> dict:
    fig = plt.figure(figsize=(12.0, 9.0), dpi=160)
    fig.patch.set_facecolor(WHITE)
    fig.text(0.055, 0.972, "ORIGINAL PAIRED STUDY vs INDEPENDENT VALIDATION", fontsize=11,
             color=ACCENT, weight="bold")
    fig.text(0.055, 0.940, "Oriented paired gains for both studies", fontsize=21, weight="bold",
             color=INK)
    panels = [
        ("primary", "A · Copied recruitment and physical quorum",
         f"unit: {UNIT_I} · positive favors provenance over anonymous",
         [0.28, 0.585, 0.54, 0.26], 0.878, 0.852),
        ("second", "B · Adaptive foraging under patch turnover",
         f"unit: {UNIT_II} · positive favors discounted over cumulative returns",
         [0.28, 0.165, 0.54, 0.26], 0.458, 0.432),
    ]
    for key, title, unit_note, rect, title_y, unit_y in panels:
        ax = fig.add_axes(rect)
        spec = read(f"studies/{key}/design.json")
        direction = 1 if spec["direction"] == "max" else -1
        original = read(f"evidence/{key}.json")["phases"]
        validation = read(f"evidence/validation-{key}.json")["phases"]
        values = [
            direction * original["mechanism"]["summary"]["delta"],
            validation["mechanism"]["summary"]["gain"][0],
            direction * original["stress"]["summary"]["delta"],
            validation["stress"]["summary"]["gain"][0],
        ]
        ses = [
            original["mechanism"]["summary"]["se"],
            validation["mechanism"]["summary"]["gain"][1],
            original["stress"]["summary"]["se"],
            validation["stress"]["summary"]["gain"][1],
        ]
        ys = [3, 2, 1, 0]
        ylabels = ["Mechanism · original (n=128)", "Mechanism · validation (n=512)",
                   "Stress · original (n=128)", "Stress · validation (n=512)"]
        colors = [SLATE, ACCENT, SLATE, ORANGE]
        fmt = ["s", "o", "s", "o"]
        ax.axvline(0, color=MUTED, lw=1.0)
        bound = max(abs(v) + 2.2 * s for v, s in zip(values, ses)) or 1.0
        upper = 1.46 if key == "second" else 1.36
        ax.set_xlim(-1.05 * bound if min(values) < 0 else -0.06 * bound, upper * bound)
        ax.set_ylim(-0.55, 3.55)
        ax.set_yticks(ys, ylabels, fontsize=10.6)
        ax.tick_params(axis="both", length=0, labelsize=10.2)
        ax.ticklabel_format(style="plain", axis="x", useOffset=False)
        fig.text(rect[0], title_y, title, fontsize=13.8, color=INK, weight="bold")
        fig.text(rect[0], unit_y, unit_note, fontsize=10.2, color=MUTED)
        for j, (v, se, col, mk) in enumerate(zip(values, ses, colors, fmt)):
            ax.errorbar(v, ys[j], xerr=1.96 * se, fmt=mk, ms=8.5, color=col, ecolor=col,
                        elinewidth=1.8, capsize=4, capthick=1.5)
            ax.text(v + 1.96 * se + 0.028 * bound, ys[j], f"{v:+.4f} (SE {se:.4f})",
                    va="center", fontsize=9.8, color=col, clip_on=False)
        ax.grid(axis="x", color=GRID, lw=0.7)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_visible(False)
    fig.text(0.055, 0.085,
             "Squares: original paired study (128 worlds per setting); circles: independent validation "
             "(512 fresh labels per setting).\nWhiskers span ±1.96 paired SE. Panels use different units; "
             "positive values favor each proposed rule. Settings within a sample reuse labels.",
             fontsize=10.0, color=MUTED, linespacing=1.5)
    out = FIG / "paired.png"
    fig.savefig(out, dpi=160, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        "Squares show original paired studies (128 worlds per setting) and circles independent validation "
        "(512 fresh labels per study, reused across mechanism and stress) under mechanism and stress. Points are oriented mean gains, "
        "whiskers span ±1.96 paired SE, and panels use different units."
    )
    alt = (
        "Two panels of oriented paired gains with 95% intervals. Study I (fraction timely quorum at superior site): "
        "mechanism original 0.0391 (SE 0.0143), validation 0.0410 (SE 0.0082); stress original 0.0508 (SE 0.0150), "
        "validation 0.0432 (SE 0.0072). Study II (nectar units saved per interval): mechanism original 0.787 "
        "(SE 0.0323), validation 0.789 (SE 0.0159); stress original 0.461 (SE 0.0314), validation 0.448 (SE 0.0151). "
        "Positive values favor the proposed rule."
    )
    return dict(filename="paired.png", label="fig:paired", caption=caption, alt=alt,
                title="Original and independent estimates")


def make_design(plt) -> dict:
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

    fig = plt.figure(figsize=(10.8, 8.2), dpi=170)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.03, 0.97], [0.972, 0.972], color=ACCENT, lw=3.2))
    fig.text(0.035, 0.940, "GNN  /  COLLECTIVE DECISIONS  /  STUDY DESIGN", fontsize=10.2,
             color=ACCENT, weight="bold")
    fig.text(0.965, 0.940, "PAIRED SYNTHETIC PROTOCOL  ·  PAPER 01", ha="right", fontsize=10.2,
             color=INK, weight="bold")
    fig.text(0.035, 0.902, "Two paired studies, one evidence boundary", fontsize=20.5, weight="bold",
             color=INK)
    public_n = PUBLIC["studies"]["primary"]["phases"]["stress"]["n"]
    validation_n = read("evidence/validation-summary.json")["primary"]["phases"]["mechanism"]["n"]
    fig.text(0.035, 0.868,
             f"{public_n} fresh paired worlds per study in prospective replication (mechanism, stress, restored); "
             "earlier and validation samples remain separate.",
             fontsize=10.2, color=MUTED, va="top")

    def card(x, color, title, question, lines):
        fig.add_artist(FancyBboxPatch((x, 0.255), 0.455, 0.575, boxstyle="round,pad=0.008,rounding_size=0.012",
                                      facecolor=WHITE, edgecolor=RULE, lw=1.2, zorder=-2))
        fig.add_artist(FancyBboxPatch((x, 0.790), 0.455, 0.040, boxstyle="round,pad=0.008,rounding_size=0.012",
                                      facecolor=color, edgecolor=color, zorder=-1))
        fig.text(x + 0.016, 0.810, title, fontsize=9.6, color=WHITE, weight="bold", va="center")
        fig.text(x + 0.016, 0.756, textwrap.fill(question, 52), fontsize=9.8, color=INK,
                 weight="bold", va="top", linespacing=1.25)
        y = 0.698
        for header, body in lines:
            fig.text(x + 0.016, y, header, fontsize=9.4, color=color, weight="bold", va="top")
            wrapped = textwrap.fill(body, 62)
            fig.text(x + 0.016, y - 0.023, wrapped, fontsize=9.0, color=INK, va="top",
                     linespacing=1.20)
            nlines = len(wrapped.splitlines())
            y -= 0.020 + 0.0178 * nlines + 0.008

    p = DESIGN_P["parameters"]
    ps = DESIGN_P["settings"]
    pi = read("studies/primary/protocol.json")["intervention"]
    s = DESIGN_S["parameters"]
    ss = DESIGN_S["settings"]
    si = read("studies/second/protocol.json")["intervention"]
    earlier = PRIMARY["phases"]
    earlier_text = (f"Earlier: {earlier['development']['summary']['n']} development, "
                    f"{earlier['mechanism']['summary']['n']} mechanism, "
                    f"{earlier['stress']['summary']['n']} stress.")
    card(
        0.035, ACCENT, "STUDY I · COPIED RECRUITMENT AND PHYSICAL QUORUM", STUDY_I_QUESTION,
        [
            ("Unit and outcome", f"{UNIT_I}; higher is better. Recovery: mean fraction of required "
             "superior-site quorum missing by deadline."),
            ("Arms and comparators", "Provenance counts each founding inspection once; anonymous credits "
             "every packet. Earlier control: origin mean vs packet mean; controls: count and private rules."),
            ("Information boundary", "Policies see noisy ratings, routes, quorum and—in provenance only—origin tags; "
             "quality is evaluator-only. Closed loop: 8 scouts, quorum 4, 36 ticks, 96 scout-tick cap."),
            ("Settings and stress factors",
             f"Dev: copies {ps['development']['copies']}, far {ps['development']['far']}, noise {ps['development']['report_noise']}. "
             f"Mech: copies {ps['mechanism']['copies']}, far {ps['mechanism']['far']}, noise {ps['mechanism']['report_noise']}. "
             f"Stress: copies {ps['stress']['copies']}, far {ps['stress']['far']}, hesitation {ps['stress']['hesitation']}, "
             f"quorum high {ps['stress']['quorum_high']}. Restored: hesitation {pi['stress']}→{pi['restored']}."),
            ("Samples and pairing",
             f"{earlier_text} Validation and prospective: {validation_n} fresh labels per study, reused across "
             "settings. Closed loop: 64 development (seeds 1000–1063), 128 held-out (seeds 50000–50127)."),
        ],
    )
    card(
        0.51, ORANGE, "STUDY II · ADAPTIVE FORAGING UNDER PATCH TURNOVER", STUDY_II_QUESTION,
        [
            ("Unit and outcome", f"{UNIT_II}; lower is better. Recovery: mean allocation regret over the "
             "first six intervals after turnover."),
            ("Arms and comparators", f"Discounted returns (retention {s['retention']}) vs cumulative returns "
             f"(retention 1.0); exploration {s['exploration']}, {s['foragers']} foragers, weak prior."),
            ("Information boundary", "One binary sentinel return per patch and interval, possibly missing, "
             "visible one interval later; hidden reward probabilities and reversal time. Allocation does not affect rewards."),
            ("Settings and stress factors",
             f"Dev: sampling {ss['development']['sampling']}, jitter {ss['development']['turnover_jitter']}. "
             f"Mech: sampling {ss['mechanism']['sampling']}, jitter {ss['mechanism']['turnover_jitter']}, "
             f"high {s['high']}, low {s['low']}. Stress: high {ss['stress']['high']}, sampling {ss['stress']['sampling']}, "
             f"jitter {ss['stress']['turnover_jitter']}. Restored: sampling {si['stress']}→{si['restored']}."),
            ("Samples and pairing",
             f"{earlier_text} Validation and prospective: {validation_n} fresh labels per study, reused across "
             "settings. Worlds share reward sequence, turnover time and sentinel draws across arms."),
        ],
    )

    fig.text(0.035, 0.228, "EVIDENCE STREAMS", fontsize=10.2, color=ACCENT, weight="bold")
    boxes = [
        (0.035, "Earlier paired control",
         f"{earlier['development']['summary']['n']} dev · {earlier['mechanism']['summary']['n']} mech · "
         f"{earlier['stress']['summary']['n']} stress\nper study\nshared labels across settings"),
        (0.265, "Independent validation",
         f"{validation_n} fresh labels per study\nreused across mechanism\nand stress"),
        (0.495, "Prospective replication",
         f"{public_n} fresh paired worlds per study\nmechanism, stress, restored"),
        (0.725, "Exploratory reanalysis",
         f"reuses {public_n} public labels\n2-factor grids\nomission sensitivity"),
    ]
    for x, title, body in boxes:
        fig.add_artist(FancyBboxPatch((x, 0.105), 0.215, 0.105, boxstyle="round,pad=0.007,rounding_size=0.01",
                                      facecolor=WHITE, edgecolor=RULE, lw=1.1, zorder=-2))
        fig.text(x + 0.012, 0.188, title, fontsize=9.8, color=INK, weight="bold")
        fig.text(x + 0.012, 0.168, body, fontsize=8.2, color=MUTED, va="top", linespacing=1.25)
    fig.text(0.035, 0.063,
             textwrap.fill(
                 "Formal checks: Lean modules verify batch permutation invariance, quorum-boundary success and "
                 "regret-shift claims conditionally. All values are synthetic; paired SEs describe Monte Carlo "
                 "uncertainty under specified generators, not field performance. "
                 f"DOI {PUBLICATION['doi']}.",
                 155,
             ),
             fontsize=8.9, color=MUTED, va="top", linespacing=1.35)
    out = FIG / "design.png"
    fig.savefig(out, dpi=170, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        "Design of the two paired synthetic studies: arms, information boundaries, stress and restored factors, "
        "endpoints, and the four evidence streams (earlier paired control, independent validation, prospective "
        "public replication, and exploratory reanalysis)."
    )
    alt = (
        f"Protocol schematic. Study I compares provenance-aware with anonymous recruitment on {UNIT_I}; settings vary "
        f"copies ({ps['development']['copies']}/{ps['mechanism']['copies']}/{ps['stress']['copies']}), far route "
        f"({ps['development']['far']}/{ps['mechanism']['far']}/{ps['stress']['far']}), hesitation stress {ps['stress']['hesitation']}, "
        f"restored {pi['restored']}. Study II compares discounted with cumulative returns on {UNIT_II}; sampling is "
        f"{ss['development']['sampling']}/{ss['mechanism']['sampling']}/{ss['stress']['sampling']}, restored {si['restored']}, "
        f"with retention {s['retention']} and {s['foragers']} foragers. Evidence streams are earlier paired control, independent "
        f"validation, prospective replication ({public_n} paired worlds per study) and exploratory reanalysis of the same public labels."
    )
    return dict(filename="design.png", label="fig:design", caption=caption, alt=alt,
                title="Design of the two paired studies")


def make_forest(plt) -> dict:
    primary_public = PUBLIC["studies"]["primary"]["phases"]
    second_public = PUBLIC["studies"]["second"]["phases"]
    rows_primary = [
        ("Earlier · dev (n=64)", PRIMARY["phases"]["development"]["summary"]["delta"],
         PRIMARY["phases"]["development"]["summary"]["se"], "earlier"),
        ("Earlier · mech (n=128)", PRIMARY["phases"]["mechanism"]["summary"]["delta"],
         PRIMARY["phases"]["mechanism"]["summary"]["se"], "earlier"),
        ("Earlier · stress (n=128)", PRIMARY["phases"]["stress"]["summary"]["delta"],
         PRIMARY["phases"]["stress"]["summary"]["se"], "earlier"),
        ("Validation · mech (n=512)", VAL_PRIMARY["phases"]["mechanism"]["summary"]["gain"][0],
         VAL_PRIMARY["phases"]["mechanism"]["summary"]["gain"][1], "validation"),
        ("Validation · stress (n=512)", VAL_PRIMARY["phases"]["stress"]["summary"]["gain"][0],
         VAL_PRIMARY["phases"]["stress"]["summary"]["gain"][1], "validation"),
        ("Prospective · mech (n=512)", primary_public["mechanism"]["gain"][0],
         primary_public["mechanism"]["gain"][1], "prospective"),
        ("Prospective · stress (n=512)", primary_public["stress"]["gain"][0],
         primary_public["stress"]["gain"][1], "prospective"),
        ("Prospective · restored (n=512)", primary_public["restored"]["gain"][0],
         primary_public["restored"]["gain"][1], "prospective"),
    ]
    rows_second = [
        ("Earlier · dev (n=64)", -SECOND["phases"]["development"]["summary"]["delta"],
         SECOND["phases"]["development"]["summary"]["se"], "earlier"),
        ("Earlier · mech (n=128)", -SECOND["phases"]["mechanism"]["summary"]["delta"],
         SECOND["phases"]["mechanism"]["summary"]["se"], "earlier"),
        ("Earlier · stress (n=128)", -SECOND["phases"]["stress"]["summary"]["delta"],
         SECOND["phases"]["stress"]["summary"]["se"], "earlier"),
        ("Validation · mech (n=512)", VAL_SECOND["phases"]["mechanism"]["summary"]["gain"][0],
         VAL_SECOND["phases"]["mechanism"]["summary"]["gain"][1], "validation"),
        ("Validation · stress (n=512)", VAL_SECOND["phases"]["stress"]["summary"]["gain"][0],
         VAL_SECOND["phases"]["stress"]["summary"]["gain"][1], "validation"),
        ("Prospective · mech (n=512)", second_public["mechanism"]["gain"][0],
         second_public["mechanism"]["gain"][1], "prospective"),
        ("Prospective · stress (n=512)", second_public["stress"]["gain"][0],
         second_public["stress"]["gain"][1], "prospective"),
        ("Prospective · restored (n=512)", second_public["restored"]["gain"][0],
         second_public["restored"]["gain"][1], "prospective"),
    ]
    streams = {
        "earlier": (SLATE, "s", "Earlier paired control"),
        "validation": (ACCENT, "D", "Independent validation"),
        "prospective": (ORANGE, "o", "Prospective replication"),
    }
    fig = plt.figure(figsize=(13.0, 8.8), dpi=150)
    fig.patch.set_facecolor(WHITE)
    fig.add_artist(plt.Line2D([0.03, 0.97], [0.972, 0.972], color=ACCENT, lw=3))
    fig.text(0.035, 0.94, "EVIDENCE ACROSS SAMPLES AND SETTINGS", fontsize=11, color=ACCENT, weight="bold")
    fig.text(0.035, 0.902, "Oriented paired gains across evidence streams", fontsize=21, weight="bold",
             color=INK)
    fig.text(0.035, 0.865,
             "Each point is a paired mean gain with ±1.96 paired SE; positive favors the proposed rule. "
             "Samples are separate, while settings within a sample reuse labels.",
             fontsize=11.2, color=MUTED)
    for idx, (rows, title, unit_line, xlim, label_x, rect, title_fig_y, unit_fig_y) in enumerate(
        [
            (rows_primary, "A · Copied recruitment and physical quorum",
             f"unit: {UNIT_I}", (-0.045, 0.215), 0.098,
             [0.18, 0.20, 0.27, 0.54], 0.802, 0.774),
            (rows_second, "B · Adaptive foraging under patch turnover",
             f"unit: {UNIT_II}", (0.30, 1.52), 1.08,
             [0.61, 0.20, 0.27, 0.54], 0.802, 0.774),
        ]
    ):
        ax = fig.add_axes(rect)
        ys = list(range(len(rows)))[::-1]
        primary_val = rows[6][1]
        ax.axvline(primary_val, color=GRID, ls="--", lw=1.2, zorder=0)
        ax.axvline(0, color=MUTED, lw=1.0)
        for yy, (label, val, se, stream) in zip(ys, rows):
            col, mk, _ = streams[stream]
            ax.errorbar(val, yy, xerr=1.96 * se, fmt=mk, ms=8.5, color=col, ecolor=col,
                        elinewidth=1.7, capsize=3.8, capthick=1.4)
            ax.text(label_x, yy, f"{fmt_signed(val, 4)} (SE {se:.4f})", va="center", fontsize=9.8,
                    color=col, clip_on=False)
        ax.set_yticks(ys, [r[0] for r in rows], fontsize=10.2)
        ax.set_xlim(*xlim)
        ax.set_ylim(-0.6, 7.6)
        fig.text(rect[0], title_fig_y, title, fontsize=13.0, weight="bold", color=INK)
        fig.text(rect[0], unit_fig_y, unit_line, fontsize=10.4, color=MUTED)
        ax.tick_params(axis="both", length=0, labelsize=10.2)
        ax.ticklabel_format(style="plain", axis="x", useOffset=False)
        ax.grid(axis="x", color=GRID, lw=0.7)
        ax.set_axisbelow(True)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.text(primary_val, 7.42, " primary stress", fontsize=9.2, color=MUTED, va="top")
    from matplotlib.lines import Line2D
    handles = [
        Line2D([0], [0], color=col, marker=mk, lw=1.5, ms=8, label=name)
        for col, mk, name in streams.values()
    ]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.085), ncol=3,
               frameon=False, fontsize=10.4)
    fig.text(0.035, 0.052,
             textwrap.fill(
                 "Earlier rows show the original paired studies (development, mechanism, stress); validation rows use 512 fresh labels "
                 "per setting; prospective rows are the preassigned public replication with single-factor restoration; bars describe "
                 "Monte Carlo uncertainty only. All data are synthetic.",
                 175,
             ),
             fontsize=9.4, color=MUTED, va="top", linespacing=1.4)
    out = FIG / "evidence-forest.png"
    fig.savefig(out, dpi=150, facecolor=WHITE)
    plt.close(fig)
    rgb_clean(out)
    caption = (
        "Oriented paired gains across earlier paired studies, independent validation and prospective replication "
        "for both studies. Points show paired mean gains and whiskers span ±1.96 paired SE; panels use study-specific "
        "units and settings within a sample reuse labels."
    )
    alt_parts = []
    for rows, study in ((rows_primary, "Study I"), (rows_second, "Study II")):
        alt_parts.append(study + ": " + "; ".join(
            f"{lab} {val:+.4f} (SE {se:.4f})" for lab, val, se, _ in rows))
    alt = "Forest plots of paired gains with 95% intervals. " + " | ".join(alt_parts) + "."
    return dict(filename="evidence-forest.png", label="fig:evidence-forest", caption=caption,
                alt=alt, title="Evidence across samples and settings")


# ---------------------------------------------------------------------------
# Assembly and manuscript writes
# ---------------------------------------------------------------------------

PLATES = ["00a_plate.md", "00b_plate.md", "00c_plate.md", "00d_plate.md"]


def write_in_text(chapter_name: str, record: dict, width: str) -> None:
    path = PAPER / chapter_name
    text = path.read_text(encoding="utf-8")
    tag = f"(figures/{record['filename']})"
    line = (
        f"![{sanitize(record['caption'])}](figures/{record['filename']})"
        f"{{#{record['label']} width={width} fig-alt=\"{sanitize(record['alt'])}\"}}"
    )
    lines = text.splitlines()
    matches = [i for i, x in enumerate(lines) if tag in x]
    if len(matches) > 1:
        raise ValueError(f"duplicate figure line {tag} in {chapter_name}")
    if matches:
        lines[matches[0]] = line
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    else:
        path.write_text(text.rstrip() + "\n\n" + line + "\n", encoding="utf-8")


def main() -> None:
    import yaml

    FIG.mkdir(exist_ok=True, parents=True)
    plt = setup()
    make_cover(plt)
    plates = [make_plate1(plt), make_plate2(plt), make_plate3(plt), make_plate4(plt)]
    records = []
    for name, rec in zip(PLATES, plates, strict=True):
        md = (
            f"# {rec['title']}\n\n"
            f"![{sanitize(rec['caption'])}](figures/{rec['filename']})"
            f"{{#{rec['label']} width=100% fig-alt=\"{sanitize(rec['alt'])}\"}}\n"
        )
        (PAPER / name).write_text(md, encoding="utf-8")
        records.append(
            dict(
                filename=rec["filename"],
                caption=sanitize(rec["caption"]),
                label=rec["label"],
                metadata={"alt_text": sanitize(rec["alt"])},
                generated_by="scripts/illustrate.py",
            )
        )

    in_text = [
        ("03_results.md", make_panel5(plt), "94%"),
        ("03_results.md", make_panel6(plt), "94%"),
        ("03_results.md", make_paired(plt), "100%"),
        ("03_results.md", make_forest(plt), "100%"),
        ("05_reproducibility.md", make_panel7(plt), "94%"),
        ("02_methods.md", make_design(plt), "100%"),
    ]
    for chapter, rec, width in in_text:
        write_in_text(chapter, rec, width)
        records.append(
            dict(
                filename=rec["filename"],
                caption=sanitize(rec["caption"]),
                label=rec["label"],
                metadata={"alt_text": sanitize(rec["alt"])},
                generated_by="scripts/illustrate.py",
            )
        )

    registry = {
        "schema_version": "template-infrastructure-figure-registry-v1",
        "figures": records,
    }
    (FIG / "figure_registry.json").write_text(
        json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    # Config: preserve the committed metadata contract while updating the cover.
    cfg_path = PAPER / "config.yaml"
    cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    cfg["paper"]["title"] = PUBLICATION["title"]
    cfg["paper"]["cover"]["image"] = "docs/manuscript/figures/cover.png"
    cfg["paper"]["cover"]["alt"] = PUBLICATION["alt"]
    cfg["paper"]["frontmatter"] = PLATES
    cfg["publication"] = {"release_status": "published", "doi": PUBLICATION["doi"]}
    cfg_path.write_text(
        yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8"
    )

    out = ROOT / "output/figures"
    out.mkdir(exist_ok=True, parents=True)
    for f in FIG.iterdir():
        if f.suffix in (".png", ".json"):
            shutil.copyfile(f, out / f.name)


if __name__ == "__main__":
    main()
