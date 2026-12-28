"""Generate German-language figures directly from the replay CSV files."""

import csv

from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch

from tests.oracle import vectors

from .history import OUT

BG = "#101923"
INK = "#e6edf7"
DIM = "#acbfd4"
COLORS = ["#f6c783", "#c6abff", "#8fe5cb"]


def records(name):
    with (OUT / name).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def size_chart():
    data = records("history.csv")
    fig = Figure(figsize=(6, 4.2), facecolor=BG)
    ax = fig.subplots()
    fig.subplots_adjust(left=0.055, right=0.945, bottom=0.18, top=0.79)
    fig.text(0.055, 0.9, "Codezeilen je Version", fontsize=17, color=INK, weight="bold")
    for i, (design, title, x) in enumerate(
        zip(
            "abc",
            ["A  Direkt", "B  Früh", "C  Schrittweise"],
            [0.055, 0.33, 0.585],
            strict=True,
        )
    ):
        fig.text(x, 0.816, title, color=COLORS[i], fontsize=13, weight="bold")
        vals = [int(row["lines"]) for row in data if row["design"] == design]
        for j, y in enumerate(vals):
            center = j + (i - 1) * 0.27
            ax.bar(center, y, width=0.235, color=COLORS[i])
            ax.text(center, y + 1, str(y), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_facecolor(BG)
    ax.set(xlim=(-0.48, 4.48), ylim=(0, 64), yticks=[], xticks=range(5))
    ax.set_xticklabels(["R0\nText", "R1\nSkips", "R2\nJSON", "R3\nFreigabe", "R4\nMarkdown"])
    ax.tick_params(length=0, colors=DIM, labelsize=12, pad=8)
    ax.spines[:].set_visible(False)
    ax.axhline(0, color=DIM)
    fig.savefig(OUT / "size.png", dpi=180)


def decision_chart():
    rows = records("merged_rules.csv")
    cases = {row["events"] for row in rows if row["design"] == "a"}
    assert len(cases) == 72
    fig = Figure(figsize=(6, 5.1), facecolor=BG)
    ax = fig.subplots()
    fig.subplots_adjust(left=0.15, right=0.965, bottom=0.17, top=0.84)
    fig.text(0.06, 0.91, "Läufe ohne Fehlschläge", color=INK, weight="bold", fontsize=17)
    for (p, f, s), events in vectors(4):
        if f:
            continue
        category = 0 if not p else 1 if "".join(events) in cases else 2
        ax.add_patch(
            FancyBboxPatch(
                (p - 0.425, s - 0.415),
                0.85,
                0.83,
                boxstyle="round,pad=0,rounding_size=0.1",
                facecolor=["#526783", COLORS[0], COLORS[2]][category],
                linewidth=0,
            )
        )
        if category == 2:
            ax.text(p, s, "+", ha="center", va="center", fontsize=13, color=BG, weight="bold")
    ax.set_facecolor(BG)
    ax.set(xlim=(-0.55, 12.55), ylim=(-0.55, 12.55), xticks=range(13), yticks=range(0, 13, 2))
    ax.tick_params(length=0, labelsize=11, colors=DIM, pad=6)
    ax.set_xlabel("Bestanden", fontsize=13, color=INK)
    ax.set_ylabel("Übersprungen", fontsize=13, color=INK)
    ax.spines[:].set_visible(False)
    for j, (color, title) in enumerate(
        zip(
            ["#8da5c2", COLORS[0], COLORS[2]], ["Leer", "Gesperrt", "Freigabe (+)"], strict=True
        )
    ):
        ax.text(
            8.65, 11 - j * 1.35, title, color=color, fontsize=14, weight="bold", ha="center"
        )
    fig.savefig(OUT / "decisions.png", dpi=180)


if __name__ == "__main__":
    size_chart()
    decision_chart()
