"""Render both time windows for every inventory report, keeping gaps visible."""

from model import a, out as output_dir
from concurrent.futures import ProcessPoolExecutor
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

out = output_dir / "figures" / "series"
allrows = a.rename(
    columns={
        "id": "ID",
        "date": "evento",
        "t": "fecha",
        "day": "día",
        "km": "distancia",
        "st": "estación",
    }
)
groups = dict(tuple(allrows.groupby("ID", sort=False)))

months = "ene feb mar abr may jun jul ago sep oct nov dic".split()
colors = ["#246383", "#359491", "#af4127"]
labs = ["Pluviómetro", "MRMS", "Saturación · sonda profunda"]
ink = "#253c40"
muted = "#526b6c"
for n in [7, 14]:
    (out / f"{n}_dias").mkdir(exist_ok=True, parents=True)


def stamp(t):
    return f"{t.day} {months[t.month-1]}"


def fmt(x, unit):
    return "sin dato" if pd.isna(x) else f"{x:.1f}".replace(".", ",") + " " + unit


def render(id):
    src = groups[id].sort_values("fecha")
    evt = src.iloc[-1]
    date = evt.evento
    station = evt["estación"]
    title = f"Deslave {id} · {station or 'Sin estación asociada'}"
    distance = (
        f"{evt.distancia:.2f} km".replace(".", ",")
        if station
        else "Radio de búsqueda de 10 km"
    )
    peak = src[["p", "m"]].max().max()
    ymax = next(
        v
        for power in range(5)
        for factor in [5, 10, 15, 20, 25, 50]
        if (v := factor * 10**power)
        >= max(5, float(peak) * 1.04 if pd.notna(peak) else 5)
    )
    assert evt.fecha == date
    for n in [7, 14]:
        d = src.tail(n + 1)
        x = d["día"].to_numpy()
        np.testing.assert_array_equal(x, np.arange(-n, 1))
        fig, ax = plt.subplots(figsize=(11.2, 5.85))
        fig.subplots_adjust(left=0.083, right=0.913, bottom=0.24, top=0.715)
        right = ax.twinx()
        right.patch.set_visible(False)
        ax.set_xlim(-n - 0.28, 0.32)
        ax.set_ylim(0, ymax)
        right.set_ylim(0, 100)
        ax.set_yticks(np.linspace(0, ymax, 6))
        right.set_yticks(range(0, 101, 20))
        ax.set_xticks(x, labels=[stamp(t) for t in d.fecha])
        ax.grid(axis="y", color="#dde6e3", lw=0.8)
        ax.set_axisbelow(True)
        for a in (ax, right):
            for sp in a.spines.values():
                sp.set_visible(False)
            a.tick_params(length=0, pad=7, labelsize=9, colors=muted)
        ax.spines["bottom"].set_visible(True)
        ax.spines["bottom"].set_color("#bacdc8")
        ax.set_ylabel(
            "Precipitación diaria (mm)", color=colors[0], fontsize=10.5, labelpad=8
        )
        right.set_ylabel(
            "Saturación a las 00:00 (%)", color=colors[2], fontsize=10.5, labelpad=9
        )
        ax.axvline(0, ls=(0, (2, 3)), lw=1, color="#75726c", zorder=1)
        ax.get_xticklabels()[-1].set_weight("bold")
        ax.get_xticklabels()[-1].set_color(ink)
        ax.text(
            0,
            1.025,
            "Día 0",
            ha="center",
            va="bottom",
            transform=ax.get_xaxis_transform(),
            color=ink,
            fontsize=9.5,
            fontweight="bold",
        )
        fig.text(0.083, 0.915, title, fontfamily="DejaVu Serif", fontsize=24, color=ink)
        fig.text(
            0.913,
            0.86,
            f"{n} días previos + día del deslave",
            ha="right",
            fontsize=11,
            color=ink,
        )
        fig.text(
            0.083,
            0.86,
            f"{stamp(date)} {date.year}   ·   {distance}",
            color=muted,
            fontsize=11,
        )
        paths = []
        for j, c in enumerate(["p", "m", "s"]):
            y = d[c].to_numpy(dtype=float)
            a = right if c == "s" else ax
            (line,) = a.plot(
                x,
                y,
                color=colors[j],
                linestyle=["-", "--", "-"][j],
                marker=["o", "s", "D"][j],
                markersize=[5, 4, 4.5][j],
                markerfacecolor=("white" if j == 1 else colors[j]),
                linewidth=[1.9, 1.7, 2][j],
                clip_on=False,
                zorder=3 + j,
                label=labs[j],
                alpha=1 if np.isfinite(y).any() else 0.36,
            )
            np.testing.assert_equal(line.get_ydata(), y)
            paths.append(line)
        fig.legend(
            handles=paths,
            loc="center left",
            bbox_to_anchor=(0.081, 0.792),
            ncol=3,
            frameon=False,
            handlelength=2.6,
            columnspacing=1.8,
            fontsize=10,
            labelcolor=ink,
            borderaxespad=0,
        )
        if d[["p", "m", "s"]].isna().all().all():
            ax.text(
                0.5,
                0.5,
                "Sin mediciones válidas en este periodo",
                transform=ax.transAxes,
                ha="center",
                va="center",
                backgroundcolor="white",
                color=muted,
            )
        fig.text(0.083, 0.112, "Día 0", weight="bold", fontsize=10, color=ink)
        fig.text(
            0.145,
            0.112,
            "   ·   ".join(
                [
                    f'Pluviómetro: {fmt(evt.p,"mm")}',
                    f'MRMS: {fmt(evt.m,"mm")}',
                    f'Saturación: {fmt(evt.s,"%")}',
                ]
            ),
            fontsize=10,
            color=ink,
        )
        loc = (
            "MRMS en la estación"
            if evt["estación"]
            else "MRMS en las coordenadas del deslave"
        )
        fig.text(
            0.083,
            0.058,
            loc + "   ·   Lluvia del día completo; hora del deslave desconocida.",
            color=muted,
            fontsize=9,
        )
        file = out / f"{n}_dias" / f"Caso_{id}_{n}d.png"
        fig.savefig(
            file,
            dpi=155,
            facecolor="white",
            metadata={"Title": f"{title} · {n} días previos + día 0"},
        )
        plt.close(fig)
    return id


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=4) as pool:
        ids = list(pool.map(render, groups, chunksize=3))
    assert len(set(ids)) == 200
    print("Time series plots:", len(ids) * 2)
