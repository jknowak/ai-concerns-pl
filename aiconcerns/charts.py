"""Report charts (PNG) following the 'practical charts' rules: headline titles, one highlighted
series, sorted horizontal bars from zero, direct labels, source + byline inside the image."""
from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import MultipleLocator  # noqa: E402
import pandas as pd  # noqa: E402

INK, INK2, GRID, BASE = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
HIGHLIGHT, MUTED = "#257de0", "#c9c9c9"
SOURCE_COLOR = {"youtube": "#257de0", "reddit": "#f47230", "bluesky": "#00b894"}  # validated, fixed order
SOURCE_NAME = {"youtube": "YouTube", "reddit": "Reddit", "bluesky": "Bluesky"}
TOPIC_NAME = {
    "jobs_economy": "Jobs & economy", "other": "Other (quips, wordplay, meta)",
    "everyday_use": "Everyday use", "creativity_art": "Creativity & art",
    "capabilities_hype": "Capabilities & hype", "misinformation_deepfakes": "Misinformation & deepfakes",
    "regulation_politics": "Regulation & politics", "ai_safety_xrisk": "AI safety / x-risk",
    "health": "Health", "big_tech_power": "Big Tech power", "privacy": "Privacy",
    "education": "Education",
}
BYLINE = "Chart: github.com/jknowak/ai-concerns-pl"
W = 7.0  # inches; 1400px at 200 dpi, still legible scaled to a 375px phone

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
    "axes.edgecolor": BASE, "xtick.color": INK2, "ytick.color": INK, "axes.labelcolor": INK2,
})


def _topic(t: str) -> str:
    return TOPIC_NAME.get(t, str(t).replace("_", " ").capitalize())


def _wrap(s: str, n: int = 34) -> str:
    """Two lines at most for long theme labels (they sit left of horizontal bars)."""
    lines = textwrap.wrap(s, n)
    return "\n".join(lines[:2]) + ("…" if len(lines) > 2 else "")


def _frame(rows: int, title: str, subtitle: str, source: str, left: float = 2.9, row_h: float = 0.3,
           key: list[str] | None = None):
    """Figure with fixed-inch header/footer bands so text never collides with the plot.
    key: series drawn as a one-line colour key under the subtitle."""
    source = textwrap.fill(source, 105)
    top_in = 1.35 if key else 1.05
    bot_in = 0.75 + 0.17 * (source.count("\n") + 1)
    h = top_in + bot_in + max(rows, 3) * row_h
    fig = plt.figure(figsize=(W, h), dpi=200, facecolor="white")
    ax = fig.add_axes([left / W, bot_in / h, (W - left - 0.5) / W, (h - top_in - bot_in) / h])
    fig.text(0.15 / W, 1 - 0.22 / h, title, fontsize=14.5, fontweight="bold", va="top", wrap=True)
    fig.text(0.15 / W, 1 - 0.62 / h, subtitle, fontsize=10.5, color=INK2, va="top")
    fig.text(0.15 / W, 0.32 / h, source, fontsize=8.5, color=INK2, va="bottom", linespacing=1.4)
    x = 0.15
    for s in key or []:
        fig.text(x / W, 1 - 1.0 / h, "●", color=SOURCE_COLOR[s], fontsize=12, va="center")
        fig.text((x + 0.2) / W, 1 - 1.0 / h, SOURCE_NAME[s], color=INK, fontsize=10, va="center")
        x += 0.35 + 0.085 * len(SOURCE_NAME[s])
    fig.text(0.15 / W, 0.12 / h, BYLINE, fontsize=8.5, color=INK2, va="bottom")
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0, labelsize=10.5)
    ax.tick_params(axis="x", length=0, labelsize=9.5)
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    return fig, ax


def _hbars(ax, labels, values, colors, fmt, xmax):
    y = range(len(labels))[::-1]
    ax.barh(list(y), values, color=colors, height=0.72)
    ax.set_yticks(list(y), labels)
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(labels) - 0.4)
    for yi, v in zip(y, values):
        ax.text(v + xmax * 0.01, yi, fmt(v), va="center", fontsize=9.5, color=INK)


def _pct_axis(ax, xmax: float) -> None:
    ax.xaxis.set_major_locator(MultipleLocator(2 if xmax <= 12 else 5 if xmax <= 30 else 10))
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")


def _save(fig, path: Path) -> str:
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return path.name


def run(df: pd.DataFrame, clustered: pd.DataFrame, n_corpus: int, cfg: dict, out: Path) -> list[tuple[str, str]]:
    """df: one row per cluster (report records). clustered: clustered items with 'topic'.
    Returns [(filename, alt text)]."""
    d = out / "charts"
    d.mkdir(exist_ok=True)
    dr = cfg["date_range"]
    srcs = [s for s in SOURCE_NAME if s in set(clustered.source)]
    src_line = (f"Source: Polish {', '.join(SOURCE_NAME[s] for s in srcs)} posts & comments, "
                f"{dr['start']} to {dr['end']}; n = {n_corpus:,} AI-related texts, "
                f"{len(clustered):,} in themes.")
    made = []

    # 1. topic shares
    t = clustered.topic.value_counts(normalize=True).mul(100)
    lab = [_topic(x) for x in t.index]
    close = len(t) > 1 and t.iloc[0] - t.iloc[1] < 2
    head = (f"{lab[0]} leads, but no topic holds even a fifth of AI talk" if close and t.iloc[0] < 20
            else f"{lab[0]} is the most-discussed side of AI")
    fig, ax = _frame(len(t), head,
                     "Share of themed AI-related texts, by topic (%)", src_line, left=2.6)
    _hbars(ax, lab, t.values, [HIGHLIGHT] + [MUTED] * (len(t) - 1), lambda v: f"{v:.1f}%", t.max() * 1.15)
    _pct_axis(ax, t.max() * 1.15)
    made.append((_save(fig, d / "topics.png"), "Topic shares of themed AI texts"))

    # 2. platforms differ: dot plot, topic share within each source
    if len(srcs) > 1:
        ct = pd.crosstab(clustered.topic, clustered.source, normalize="columns").mul(100)[srcs]
        ct = ct.loc[t.index]  # same order as chart 1
        fig, ax = _frame(len(ct), "Each platform talks about a different side of AI",
                         "Share of each platform's themed AI texts, by topic (%)", src_line, left=2.6, row_h=0.36,
                         key=srcs)
        y = list(range(len(ct)))[::-1]
        nudge = {s: (i - (len(srcs) - 1) / 2) * 0.14 for i, s in enumerate(srcs)}  # keep ties visible
        for s in srcs:
            ax.scatter(ct[s], [v + nudge[s] for v in y], s=46, color=SOURCE_COLOR[s], edgecolor="white", linewidth=1.2, zorder=3)
        for yi, row in zip(y, ct.itertuples(index=False)):
            ax.plot([min(row), max(row)], [yi, yi], color=GRID, linewidth=2, zorder=2)
        ax.set_yticks(y, [_topic(x) for x in ct.index])
        ax.set_ylim(-0.6, len(ct) - 0.1)
        xmax = ct.values.max() * 1.18
        ax.set_xlim(0, xmax)
        _pct_axis(ax, xmax)
        # annotate each platform's most over-represented real topic (ratio vs other platforms' mean)
        for s in srcs:
            others = ct.drop(columns=s).mean(axis=1)
            topic = ((ct[s] + 1) / (others + 1)).drop("other", errors="ignore").idxmax()
            yi = y[list(ct.index).index(topic)]
            ax.annotate(f"{SOURCE_NAME[s]} {ct.at[topic, s]:.0f}%", (ct.at[topic, s], yi + nudge[s]),
                        xytext=(7, 7), textcoords="offset points", fontsize=9.5, fontweight="bold",
                        color=INK)
        made.append((_save(fig, d / "platforms.png"), "Topic mix by platform"))

    # 3. all themes by size
    th = df.sort_values("size", ascending=False)
    pct = th["size"] / n_corpus * 100
    fig, ax = _frame(len(th), f"No single theme covers more than {pct.max():.0f}% of AI-related texts",
                     f"Size of each of the {len(th)} themes, % of all {n_corpus:,} AI-related texts",
                     src_line, left=3.3, row_h=0.42)
    _hbars(ax, [_wrap(x) for x in th.label_en], pct.values,
           [HIGHLIGHT] + [MUTED] * (len(th) - 1), lambda v: f"{v:.1f}%", pct.max() * 1.15)
    ax.tick_params(axis="y", labelsize=10)
    _pct_axis(ax, pct.max() * 1.15)
    made.append((_save(fig, d / "themes.png"), "All themes by size"))

    # 4. single-thread concentration
    k = 15
    c = df.sort_values("top_parent_share", ascending=False).head(k)
    hot = c.top_parent_share >= 0.25
    fig, ax = _frame(len(c), f"{int(hot.sum())} themes draw a quarter or more from one thread",
                     f"Share of each theme's texts from its single biggest thread (top {k} of {len(df)})", src_line, left=3.3, row_h=0.42)
    ax.tick_params(axis="y", labelsize=10)
    _hbars(ax, [_wrap(x) for x in c.label_en], c.top_parent_share.values * 100,
           [HIGHLIGHT if h else MUTED for h in hot], lambda v: f"{v:.0f}%", 60)
    ax.axvline(25, color=INK2, linewidth=0.8, linestyle=(0, (3, 3)))
    ax.text(26, 1.2, "Right of the line: the theme\nmostly reacts to one piece\nof content",
            fontsize=9, color=INK2, va="center")
    _pct_axis(ax, 60)
    made.append((_save(fig, d / "concentration.png"), "Themes driven by a single thread"))
    return made
