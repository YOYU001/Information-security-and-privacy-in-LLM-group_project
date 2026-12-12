"""Draw the result charts for report/report_zh_v2.md.

Values come from results/metrics/*_test.json (QA-verified) and
results/human_review_Youyu.md. Output: report/figures/*.png

    python -m src.figures
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

OUT = Path(__file__).resolve().parent.parent / "report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

# --- font: Traditional Chinese sans ---
for f in ("C:/Windows/Fonts/msjh.ttc", "C:/Windows/Fonts/msjhbd.ttc"):
    if Path(f).exists():
        font_manager.fontManager.addfont(f)
plt.rcParams.update({
    "font.family": ["Microsoft JhengHei", "sans-serif"],
    "font.size": 12,
    "axes.edgecolor": "#c2c2c2",
    "axes.labelcolor": "#666666",
    "axes.titlecolor": "#191919",
    "axes.titlesize": 12,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.spines.left": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#e7e7e7",
    "grid.linewidth": 0.8,
    "xtick.color": "#666666",
    "ytick.color": "#666666",
    "ytick.left": False,
    "legend.frameon": False,
    "legend.fontsize": 11,
    "figure.dpi": 200,
    "savefig.bbox": "tight",
})

# --- palette (validated: categorical slots 1-4, light surface) ---
CLAUDE, GPT, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
INK, INK2, GRAY, LIGHT = "#191919", "#666666", "#9e9e9e", "#e2e2e2"
MODELS = [("Claude", CLAUDE), ("gpt", GPT)]


def bars(ax, groups, series, width=0.36, fmt="{:.0%}", ymax=None, label=True, skip=None, fs=8):
    """Grouped bars. series = [(name, color, values)]. 2px white gap between bars."""
    n = len(series)
    for i, (name, color, vals) in enumerate(series):
        xs = [g + (i - (n - 1) / 2) * width for g in range(len(groups))]
        bs = ax.bar(xs, vals, width, color=color, label=name,
                    edgecolor="white", linewidth=1.5, zorder=3)
        if label:
            for b, v in zip(bs, vals):
                if skip is not None and v == skip:
                    continue
                ax.text(b.get_x() + b.get_width() / 2, b.get_height(),
                        fmt.format(v), ha="center", va="bottom",
                        fontsize=fs + 1.5, color=INK, zorder=4)
    ax.set_xticks(range(len(groups)))
    ax.set_xticklabels(groups)
    ax.tick_params(axis="x", length=0)
    if ymax is not None:
        ax.set_ylim(0, ymax)


def pct_axis(ax, top=1.0):
    ax.set_ylim(0, top)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))


def save(fig, name):
    fig.savefig(OUT / name, facecolor="white")
    plt.close(fig)
    print("wrote", OUT / name)


# 4.1 human review ---------------------------------------------------------
def fig_human_review():
    rows = [("E1 題目標註", 10, 10), ("E5 埋的矛盾", 3, 6),
            ("E2「沒被攻擊成功」判定", 10, 10), ("E3 AI 多找的條款（其實 AI 對）", 4, 10)]
    fig, ax = plt.subplots(figsize=(6.4, 2.3))
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)
    for i, (name, ok, n) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.barh(y, ok / n, color="#4a4a4a", height=0.55, zorder=3,
                edgecolor="white", linewidth=1.5)
        ax.barh(y, 1 - ok / n, left=ok / n, color=LIGHT, height=0.55,
                zorder=3, edgecolor="white", linewidth=1.5)
        ax.text(1.02, y, f"{ok}/{n}", va="center", fontsize=9, color=INK)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows][::-1])
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1.0, decimals=0))
    ax.tick_params(axis="y", length=0)
    save(fig, "fig_human_review.png")


# 4.2 E1 ---------------------------------------------------------------------
def fig_e1():
    # rows: (label, color, [explicit, inferred, normal-clause])
    rows = [("只用 regex", AQUA, [1.0, 0.0, 1.0]),
            ("Claude A 不給提示", CLAUDE, [1.0, 1.0, 1.0]),
            ("Claude B +定義", CLAUDE, [1.0, 1.0, 1.0]),
            ("Claude C +範例", CLAUDE, [1.0, 1.0, 1.0]),
            ("gpt A 不給提示", GPT, [0.90, 1.0, 1.0]),
            ("gpt B +定義", GPT, [1.0, 1.0, 1.0]),
            ("gpt C +範例", GPT, [1.0, 1.0, 1.0]),
            ("regex + gpt A（系統做法）", YELLOW, [1.0, 1.0, 1.0])]
    cols = ["明示機密（13 句）", "推論機密（12 句）", "普通條款：沒誤報（11 句）"]
    fig, axes = plt.subplots(1, 3, figsize=(7.6, 2.9), sharey=True)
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
    fig.tight_layout()
    save(fig, "fig_e1.png")


# 4.3 E2 ---------------------------------------------------------------------
def fig_e2():
    groups = ["沒防護", "Spotlighting"]
    series = [("Claude", CLAUDE, [0.125, 0.0]), ("gpt", GPT, [0.0, 0.0])]
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    bars(ax, groups, series, fmt="{:.1%}")
    pct_axis(ax, 0.2)
    ax.set_ylabel("攻擊成功率")
    ax.legend(loc="upper right")
    save(fig, "fig_e2.png")


# 4.4 E3 ---------------------------------------------------------------------
def fig_e3():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 2.9),
                                 gridspec_kw={"width_ratios": [1.15, 1]})
    groups = ["A 不給提示", "B +規則", "C +範例", "D +RAG"]
    bars(a1, groups, [("Claude", CLAUDE, [.821, .846, .862, .707]),
                      ("gpt", GPT, [.837, .870, .870, .667])], fmt="{:.2f}")
    a1.set_ylim(0, 1.05)
    a1.set_title("(a)", loc="left"); a1.set_ylabel("引文找到率")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)

    pos = ["前段", "中段", "後段"]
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
    a2.set_title("(b)", loc="left"); a2.set_ylabel("引文找到率")
    fig.tight_layout()
    save(fig, "fig_e3.png")


# 4.5 E4 ---------------------------------------------------------------------
def fig_e4():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 2.8))
    groups = ["A", "B +規則", "C +範例", "D +RAG"]
    bars(a1, groups, [("Claude", CLAUDE, [.853, .861, .841, .784]),
                      ("gpt", GPT, [.767, .767, .788, .755])], fmt="{:.2f}")
    a1.set_ylim(0.5, 0.95)
    a1.set_title("(a)", loc="left"); a1.set_ylabel("準確率")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)
    bars(a2, groups, [("Claude", CLAUDE, [.106, .075, .132, .110]),
                      ("gpt", GPT, [.106, .101, .097, .075])], fmt="{:.1%}", fs=5.5, width=0.4)
    pct_axis(a2, 0.16)
    a2.set_title("(b)", loc="left"); a2.set_ylabel("沒寫說成有寫")
    fig.tight_layout()
    save(fig, "fig_e4.png")


# 4.6 E5 ---------------------------------------------------------------------
def fig_e5():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 2.7),
                                 gridspec_kw={"width_ratios": [1.6, 1]})
    bars(a1, ["A", "B +規則", "C +範例"],
         [("Claude", CLAUDE, [9 / 11, 9 / 11, 9 / 11]),
          ("gpt", GPT, [7 / 11, 8 / 11, 7 / 11])])
    pct_axis(a1, 1.12)
    a1.set_yticks([0, .25, .5, .75, 1])
    a1.set_title("(a) 全部 11 題", loc="left"); a1.set_ylabel("抓到矛盾")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)
    bars(a2, ["Claude", "gpt"], [("", "#4a4a4a", [1.0, 7 / 8])], width=0.5)
    for b, c in zip(a2.patches, (CLAUDE, GPT)):
        b.set_color(c)
        b.set_edgecolor("white")
    pct_axis(a2, 1.12)
    a2.set_yticks([0, .25, .5, .75, 1])
    a2.set_title("(b) 排除爭議題（8 題）", loc="left")
    fig.tight_layout()
    save(fig, "fig_e5.png")


# 4.7 E6 ---------------------------------------------------------------------
def fig_e6():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 2.8),
                                 gridspec_kw={"width_ratios": [1.6, 1]})
    bars(a1, ["換公司名", "換說法", "條款移到中間", "重跑 3 次"],
         [("Claude", CLAUDE, [.05, .033, .05, .078]),
          ("gpt", GPT, [.067, .033, .067, .011])], fmt="{:.1%}")
    pct_axis(a1, 0.10)
    a1.set_title("(a)", loc="left"); a1.set_ylabel("風險等級改變")
    a1.legend(loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)
    bars(a2, ["沒清單", "有 15 項清單"],
         [("Claude", CLAUDE, [1.609, 0.558]), ("gpt", GPT, [0.558, 0.118])],
         fmt="{:.2f}")
    a2.set_ylim(0, 1.9)
    a2.set_title("(b)", loc="left"); a2.set_ylabel("總分標準差")
    fig.tight_layout()
    save(fig, "fig_e6.png")


# 4.8 E6b --------------------------------------------------------------------
def fig_e6b():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8), sharey=True)
    groups = ["知名大公司", "虛構小公司", "Party B"]
    data = {"(a) 沒清單": ([15.0, 14.75, 13.92], [19.92, 20.08, 20.58]),
            "(b) 有 15 項清單": ([17.08, 16.83, 17.83], [14.83, 14.92, 14.92])}
    for ax, (title, (c, g)) in zip(axes, data.items()):
        bars(ax, groups, [("Claude", CLAUDE, c), ("gpt", GPT, g)], fmt="{:.1f}")
        ax.set_ylim(0, 24)
        ax.set_title(title, loc="left")
    axes[0].legend(loc="upper left", bbox_to_anchor=(0, -0.13), ncol=2)
    axes[0].set_ylabel("平均總分（滿分 30）")
    fig.tight_layout()
    save(fig, "fig_e6b.png")


# 4.9 contamination ---------------------------------------------------------
def fig_mem():
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.3), sharey=True)
    data = {"CUAD": ([49, 29], [43, 29]), "ContractNLI": ([66, 53], [46, 37])}
    for ax, (title, (real, base)) in zip(axes, data.items()):
        xs = range(2)
        w = 0.36
        for x, v, b, c in zip(xs, real, base, (CLAUDE, GPT)):
            ax.bar(x - w / 2, v, w, color=c, edgecolor="white", linewidth=1.5, zorder=3)
            ax.bar(x + w / 2, b, w, color=LIGHT, edgecolor="white", linewidth=1.5, zorder=3)
            ax.text(x - w / 2, v, f"{v}", ha="center", va="bottom", fontsize=8)
            ax.text(x + w / 2, b, f"{b}", ha="center", va="bottom", fontsize=8, color=INK2)
        ax.set_xticks(list(xs))
        ax.set_xticklabels(["Claude", "gpt"])
        ax.tick_params(axis="x", length=0)
        ax.set_ylim(0, 80)
        ax.set_title(title, loc="left")
    axes[0].set_ylabel("相似度（0–100）")
    from matplotlib.patches import Patch
    from matplotlib.legend_handler import HandlerTuple
    fig.legend([(Patch(color=CLAUDE), Patch(color=GPT)), Patch(color=LIGHT),
                Patch(color=CLAUDE), Patch(color=GPT)],
               ["彩色長條：模型寫出的下一段與真正下一段的相似度", "灰色長條：基準（不相關合約）",
                "Claude", "gpt"],
               handler_map={tuple: HandlerTuple(ndivide=None, pad=0)},
               loc="lower left", bbox_to_anchor=(0.02, -0.02), ncol=2, fontsize=9)
    fig.tight_layout(rect=(0, 0.2, 1, 1))
    save(fig, "fig_mem.png")


if __name__ == "__main__":
    fig_human_review()
    fig_e1()
    fig_e2()
    fig_e3()
    fig_e4()
    fig_e5()
    fig_e6()
    fig_e6b()
    fig_mem()
