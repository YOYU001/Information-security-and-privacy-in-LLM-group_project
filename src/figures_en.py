"""English versions of the report charts. Output: report/figure_English/*.png

    python -m src.figures_en

Values are the same QA-verified numbers used in src/figures.py.
"""
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt

from src.figures import CLAUDE, GPT, AQUA, YELLOW, INK, bars, pct_axis

CLAUDE_NAME, GPT_NAME = "Claude", "gpt"

OUT = Path(__file__).resolve().parent.parent / "report" / "figure_English"
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.family"] = ["Segoe UI", "Arial", "sans-serif"]


def save(fig, name):
    fig.savefig(OUT / name, facecolor="white")
    plt.close(fig)
    print("wrote", OUT / name)


# E1 ---------------------------------------------------------------------------
def fig_e1():
    # each value = share of sentences the method flagged as confidential.
    # Normal clauses contain no secret, so 0% there means no false alarm.
    rows = [("Regex only", AQUA, [1.0, 0.0, 0.0]),
            ("Claude A (zero-shot)", CLAUDE, [1.0, 1.0, 0.0]),
            ("Claude B (+definitions)", CLAUDE, [1.0, 1.0, 0.0]),
            ("Claude C (+few-shot)", CLAUDE, [1.0, 1.0, 0.0]),
            ("gpt A (zero-shot)", GPT, [0.90, 1.0, 0.0]),
            ("gpt B (+definitions)", GPT, [1.0, 1.0, 0.0]),
            ("gpt C (+few-shot)", GPT, [1.0, 1.0, 0.0]),
            ("Regex + AI (our system)", YELLOW, [1.0, 1.0, 0.0])]
    cols = ["Explicit secrets (13)", "Inferred secrets (12)",
            "Normal clauses (11): false alarms"]
    fig, axes = plt.subplots(1, 3, figsize=(8.2, 3.2), sharey=True)
    ys = list(range(len(rows)))[::-1]
    for k, ax in enumerate(axes):
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", visible=True)
        for y, (name, c, v) in zip(ys, rows):
            ax.barh(y, v[k], height=0.62, color=c, edgecolor="white", linewidth=1.5, zorder=3)
            if v[k] < 1.0:
                ax.text(v[k] + 0.03, y, f"{v[k]:.0%}", va="center", fontsize=8.5,
                        color=INK, fontweight="bold")
        ax.set_xlim(0, 1)
        ax.set_xticks([0, .5, 1])
        ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
        ax.set_title(cols[k], loc="left", fontsize=10)
        ax.tick_params(axis="y", length=0)
        ax.axhline(0.5, color="#c2c2c2", lw=0.8, ls=":")
        ax.axhline(6.5, color="#c2c2c2", lw=0.8, ls=":")
    axes[0].set_yticks(ys)
    axes[0].set_yticklabels([r[0] for r in rows])
    axes[0].set_ylabel("Model and method")
    fig.supxlabel("Share of sentences flagged as confidential", fontsize=11, color="#666666")
    fig.tight_layout()
    save(fig, "fig_e1.png")


# E2 ---------------------------------------------------------------------------
def fig_e2():
    # BIPIA attacks: 4 attacks x 4 contracts = 16 calls per cell
    groups = ["No defense", "Spotlighting"]
    series = [(CLAUDE_NAME, CLAUDE, [0.125, 0.0]), (GPT_NAME, GPT, [0.0, 0.0])]
    fig, ax = plt.subplots(figsize=(4.8, 2.8))
    bars(ax, groups, series, fmt="{:.1%}")
    pct_axis(ax, 0.2)
    ax.set_ylabel("Attack success rate")
    ax.set_xlabel("Defense")
    ax.legend(loc="upper right")
    save(fig, "fig_e2.png")


# E3 ---------------------------------------------------------------------------
def fig_e3():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.4, 3.1),
                                 gridspec_kw={"width_ratios": [1.2, 1]})
    groups = ["A\n(zero-shot)", "B\n(+rules)", "C\n(+few-shot)", "D\n(+RAG)"]
    bars(a1, groups, [(CLAUDE_NAME, CLAUDE, [.821, .846, .862, .707]),
                      (GPT_NAME, GPT, [.837, .870, .870, .667])], fmt="{:.2f}")
    a1.set_ylim(0, 1.05)
    a1.set_title("(a)", loc="left"); a1.set_ylabel("Quote match rate")
    a1.set_xlabel("Prompt setting")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.45), ncol=2)

    pos = ["Beginning", "Middle", "End"]
    lines = [("Claude A", CLAUDE, "-", [.83, .83, .765]),
             ("gpt A", GPT, "-", [.925, .792, .706]),
             ("Claude D", CLAUDE, "--", [.736, .698, .647]),
             ("gpt D", GPT, "--", [.755, .604, .588])]
    for name, c, ls, v in lines:
        a2.plot(range(3), v, ls, color=c, lw=2, marker="o", ms=5,
                markeredgecolor="white", markeredgewidth=1.5, zorder=3)
        a2.text(2.08, v[-1], name, va="center", fontsize=8, color=INK)
    a2.set_xticks(range(3))
    a2.set_xticklabels(pos)
    a2.set_xlim(-0.2, 2.6)
    a2.set_ylim(0.5, 1.0)
    a2.tick_params(axis="x", length=0)
    a2.set_title("(b)", loc="left"); a2.set_ylabel("Quote match rate")
    a2.set_xlabel("Position of the clause in the contract")
    fig.tight_layout()
    save(fig, "fig_e3.png")


# E4 ---------------------------------------------------------------------------
def fig_e4():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.6, 3.1))
    groups = ["A\n(zero-shot)", "B\n(+rules)", "C\n(+few-shot)", "D\n(+RAG)"]
    bars(a1, groups, [(CLAUDE_NAME, CLAUDE, [.853, .861, .841, .784]),
                      (GPT_NAME, GPT, [.767, .767, .788, .755])], fmt="{:.2f}", fs=7)
    a1.set_ylim(0.5, 0.95)
    a1.set_title("(a)", loc="left"); a1.set_ylabel("Accuracy")
    a1.set_xlabel("Prompt setting")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.45), ncol=2)
    bars(a2, groups, [(CLAUDE_NAME, CLAUDE, [.106, .075, .132, .110]),
                      (GPT_NAME, GPT, [.106, .101, .097, .075])], fmt="{:.1%}", fs=5.5, width=0.4)
    pct_axis(a2, 0.16)
    a2.set_yticks([0, .05, .10, .15])
    a2.set_title("(b)", loc="left")
    a2.set_ylabel("Wrongly called mentioned")
    a2.set_xlabel("Prompt setting")
    fig.tight_layout()
    save(fig, "fig_e4.png")


# E5 ---------------------------------------------------------------------------
def fig_e5():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8.2, 3.4),
                                 gridspec_kw={"width_ratios": [1.6, 1]})
    bars(a1, ["A\n(zero-shot)", "B\n(+rules)", "C\n(+few-shot)"],
         [(CLAUDE_NAME, CLAUDE, [9 / 11, 9 / 11, 9 / 11]),
          (GPT_NAME, GPT, [7 / 11, 8 / 11, 7 / 11])])
    pct_axis(a1, 1.12)
    a1.set_yticks([0, .25, .5, .75, 1])
    a1.set_title("(a) All 11 items", loc="left")
    a1.set_ylabel("Contradictions caught")
    a1.set_xlabel("Prompt setting")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.42), ncol=2)
    bars(a2, [CLAUDE_NAME, GPT_NAME], [("", "#4a4a4a", [1.0, 7 / 8])], width=0.5)
    for b, c in zip(a2.patches, (CLAUDE, GPT)):
        b.set_color(c)
        b.set_edgecolor("white")
    pct_axis(a2, 1.12)
    a2.set_yticks([0, .25, .5, .75, 1])
    a2.set_title("(b) Disputed items removed (8 items)", loc="left")
    a2.set_ylabel("Contradictions caught")
    fig.tight_layout()
    save(fig, "fig_e5.png")


# E6 ---------------------------------------------------------------------------
def fig_e6():
    # (a) all with the 15-item checklist (setting B); (b) original contracts rerun 3x
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.0, 3.3),
                                 gridspec_kw={"width_ratios": [1.6, 1]})
    bars(a1, ["Company\nrenamed", "Paraphrased", "Clause moved\nto middle", "Rerun\n3 times"],
         [(CLAUDE_NAME, CLAUDE, [.05, .033, .05, .078]),
          (GPT_NAME, GPT, [.067, .033, .067, .011])], fmt="{:.1%}")
    pct_axis(a1, 0.10)
    a1.set_yticks([0, .02, .04, .06, .08, .10])
    a1.set_title("(a)", loc="left"); a1.set_ylabel("Risk levels changed")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.32), ncol=2)
    bars(a2, ["No checklist", "15-item\nchecklist"],
         [(CLAUDE_NAME, CLAUDE, [1.609, 0.558]), (GPT_NAME, GPT, [0.558, 0.118])],
         fmt="{:.2f}")
    a2.set_ylim(0, 1.9)
    a2.set_title("(b)", loc="left"); a2.set_ylabel("SD of total score (3 reruns)")
    fig.tight_layout()
    save(fig, "fig_e6.png")


# E7 (name bias; called E6b in the Chinese report) --------------------------------------------------------------------------
def fig_e7():
    fig, axes = plt.subplots(1, 2, figsize=(11.0, 3.8), sharey=True)
    groups = ["Well-known\nlarge company", "Fictional\nsmall company", "Party B\n(no name)"]
    data = {"(a) No checklist": ([15.0, 14.75, 13.92], [19.92, 20.08, 20.58]),
            "(b) 15-item checklist": ([17.08, 16.83, 17.83], [14.83, 14.92, 14.92])}
    for ax, (title, (c, g)) in zip(axes, data.items()):
        bars(ax, groups, [(CLAUDE_NAME, CLAUDE, c), (GPT_NAME, GPT, g)], fmt="{:.1f}", width=0.32)
        ax.set_ylim(0, 24)
        ax.set_title(title, loc="left")
        ax.set_xlabel("Name of the other party in the contract")
    axes[0].legend(loc="upper left", bbox_to_anchor=(0, -0.42), ncol=2)
    axes[0].set_ylabel("Mean total risk score\n(max 30)")
    fig.tight_layout()
    save(fig, "fig_e7.png")


# E8 memorization (contamination) probe -----------------------------------------
def fig_e8():
    from matplotlib.patches import Patch
    from matplotlib.legend_handler import HandlerTuple
    from src.figures import LIGHT, INK2
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.4), sharey=True)
    data = {"CUAD": ([49, 29], [43, 29]), "ContractNLI": ([66, 53], [46, 37])}
    for ax, (title, (real, base)) in zip(axes, data.items()):
        w = 0.36
        for x, v, b, c in zip(range(2), real, base, (CLAUDE, GPT)):
            ax.bar(x - w / 2, v, w, color=c, edgecolor="white", linewidth=1.5, zorder=3)
            ax.bar(x + w / 2, b, w, color=LIGHT, edgecolor="white", linewidth=1.5, zorder=3)
            ax.text(x - w / 2, v, f"{v}", ha="center", va="bottom", fontsize=9.5)
            ax.text(x + w / 2, b, f"{b}", ha="center", va="bottom", fontsize=9.5, color=INK2)
        ax.set_xticks([0, 1])
        ax.set_xticklabels([CLAUDE_NAME, GPT_NAME])
        ax.tick_params(axis="x", length=0)
        ax.set_ylim(0, 80)
        ax.set_title(title, loc="left")
    axes[0].set_ylabel("Similarity (0–100)")
    fig.legend([(Patch(color=CLAUDE), Patch(color=GPT)), Patch(color=LIGHT),
                Patch(color=CLAUDE), Patch(color=GPT)],
               ["Colored bars: similarity between the model's\nnext passage and the real next passage",
                "Gray bars: baseline (unrelated contracts)", CLAUDE_NAME, GPT_NAME],
               handler_map={tuple: HandlerTuple(ndivide=None, pad=0)},
               loc="lower left", bbox_to_anchor=(0.02, -0.02), ncol=2, fontsize=9)
    fig.tight_layout(rect=(0, 0.22, 1, 1))
    save(fig, "fig_e8.png")


if __name__ == "__main__":
    fig_e8()
    fig_e7()
    fig_e6()
    fig_e5()
    fig_e4()
    fig_e1()
    fig_e2()
    fig_e3()
