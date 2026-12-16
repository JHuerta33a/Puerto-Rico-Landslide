"""Recreate the 36 station plots from the exact daily pairs used for analysis."""

from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

out = Path(__file__).resolve().parents[1] / "figures" / "distribution"
sources = {"p": ("rain_gauge", "rain gauge"), "m": ("MRMS", "MRMS")}
blue = "#1463a1"
gold = "#c48b0b"
red = "#b21d39"
ink = "#1c343d"
muted = "#536870"


def draw(series, hits, site, display, source, xlim, ylim, step, first, last):
    folder, desc = sources[source]
    fig, ax = plt.subplots(figsize=(8.4, 5.8))
    fig.subplots_adjust(left=0.14, right=0.96, top=0.795, bottom=0.13)
    fig.text(0.14, 0.916, display, fontsize=25, fontweight="bold", color=ink)
    inside = series.index.to_series().between(first, last)
    event = series.index.isin(hits)
    for mask, color, marker, size, alpha, lw in [
        (~inside & ~event, gold, "+", 19, 0.78, 0.85),
        (inside & ~event, blue, "o", 14, 0.68, 0),
    ]:
        ax.scatter(
            series.loc[mask, "sat"],
            series.loc[mask, "rain"],
            s=size,
            c=color,
            marker=marker,
            alpha=alpha,
            linewidths=lw,
        )
    sc = ax.scatter(
        series.loc[event, "sat"],
        series.loc[event, "rain"],
        s=68,
        c=red,
        marker="D",
        edgecolors="white",
        linewidths=0.85,
        zorder=5,
    )
    assert len(sc.get_offsets()) == len(hits) and len(series.index.unique()) == len(
        series
    )
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.xaxis.set_major_locator(
        MaxNLocator(nbins=8, steps=[1, 2, 2.5, 5, 10], integer=True)
    )
    ax.set_yticks(np.arange(0, ylim[1], step))
    ax.set_ylabel(f"24-hour rainfall · {desc} (mm)", color=ink, labelpad=9)
    ax.set_xlabel(
        "Mean soil saturation over the preceding 24 hours (%)", color=ink, labelpad=10
    )
    ax.tick_params(length=0, pad=6, colors=muted)
    for k, sp in ax.spines.items():
        sp.set_visible(k in ("bottom", "left"))
        sp.set_color("#c6cfd1")
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#e4e9e9", linewidth=0.8)
    handles = [
        Line2D(
            [],
            [],
            linestyle="None",
            marker=m,
            color=c,
            markeredgewidth=1.3 if m == "+" else 0,
            markersize=7.2,
            label=legend_text,
        )
        for m, c, legend_text in [
            ("o", blue, "Inventory period · no report"),
            ("+", gold, "After inventory period"),
            ("D", red, "Reported landslide"),
        ]
    ]
    fig.legend(
        handles=handles,
        loc="center left",
        bbox_to_anchor=(0.134, 0.853),
        frameon=False,
        ncol=3,
        handlelength=0.8,
        columnspacing=1.5,
        handletextpad=0.5,
        borderaxespad=0,
        labelcolor=muted,
        fontsize=9.3,
    )
    path = out / folder / (site.replace(" ", "_") + ".png")
    fig.savefig(
        path,
        dpi=200,
        facecolor="white",
        metadata={
            "Title": f"{display} · 24-hour rainfall ({desc}) and antecedent soil saturation"
        },
    )
    plt.close(fig)
    return path


def plot_distributions(d, first, last):
    files = []
    for folder, _ in sources.values():
        (out / folder).mkdir(exist_ok=True, parents=True)
    for name, group in d.groupby("st"):
        site = {"Añasco": "Anasco", "Mayagüez": "Mayaguez"}.get(name, name)
        series = {}
        hits = {}
        for k in sources:
            points = group[group.src.eq(k)].set_index("date")
            hits[k] = set(points.index[points.hit])
            series[k] = points[["sat", "rain"]]
        merged = group
        ymax = merged.rain.max()
        step = 100 if ymax > 300 else 50 if ymax > 200 else 25
        xlim = (
            5 * np.floor((merged.sat.min() - 1) / 5),
            min(101, 5 * np.ceil((merged.sat.max() + 1) / 5)),
        )
        ylim = (-0.025 * ymax, step * (np.ceil(ymax / step) + 0.12))
        for k in sources:
            files.append(
                draw(series[k], hits[k], site, name, k, xlim, ylim, step, first, last)
            )

    assert len(files) == 36
    print("Station plots:", len(files))
