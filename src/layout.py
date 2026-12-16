from extra import *
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from matplotlib.ticker import MaxNLocator
from matplotlib.font_manager import FontProperties
from matplotlib.textpath import TextToPath
import functools

mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#bed0d1",
        "axes.linewidth": 0.6,
        "xtick.color": "#435d68",
        "ytick.color": "#435d68",
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.labelcolor": "#425d66",
        "axes.unicode_minus": True,
    }
)
ink = "#152f3b"
teal = "#096d68"
red = "#ac2942"
gold = "#b47b0f"
blue = "#1763a2"
muted = "#49636d"
pale = "#edf5f3"
line = "#d6e2e3"
orange = "#bb4928"
W, H = 620, 830
pdf = PdfPages(
    out / "Lluvia_saturacion_y_deslaves.pdf",
    metadata={
        "Title": "Lluvia, saturación y deslaves en Puerto Rico",
        "Author": "Análisis de los 200 reportes del inventario",
    },
)
num = 0
metrics = TextToPath()


@functools.lru_cache(maxsize=30000)
def width(s, sz, bold=False, serif=False):
    return metrics.get_text_width_height_descent(
        s,
        FontProperties(
            family="DejaVu Serif" if serif else "DejaVu Sans",
            size=sz,
            weight="bold" if bold else "normal",
        ),
        False,
    )[0]


def tx(x, y, s, sz=10, c=ink, bold=False, ha="left", serif=False):
    s = str(s)
    ww = width(s, sz, bold, serif)
    if (ha == "left" and x + ww > W - 20) or (ha == "right" and x - ww < 15):
        print("overflow", num, s)
    return fig.text(
        x / W,
        1 - y / H,
        s,
        ha=ha,
        va="top",
        fontsize=sz,
        color=c,
        weight="bold" if bold else "normal",
        family="DejaVu Serif" if serif else "DejaVu Sans",
    )


def para(y, s, x=39, w=542, sz=10.3, c=ink, lh=1.46):
    buf = ""
    for word in s.split():
        trial = (buf + " " + word).strip()
        if width(trial, sz) > w and buf:
            tx(x, y, buf, sz, c)
            y += sz * lh
            buf = word
        else:
            buf = trial
    tx(x, y, buf, sz, c)
    return y + sz * lh


def box(x, y, w, h, c):
    fig.add_artist(
        Rectangle(
            (x / W, 1 - (y + h) / H),
            w / W,
            h / H,
            facecolor=c,
            edgecolor="none",
            zorder=-1,
        )
    )


def rule(y):
    box(39, y, 542, 0.7, line)


def sub(y, s):
    tx(39, y, s, 13, teal, True)


def pg(section, title, deck=None):
    global num, fig
    num += 1
    fig = plt.figure(figsize=(W / 72, H / 72), dpi=100)
    tx(39, 24, "PUERTO RICO    /    LLUVIA Y SATURACIÓN", 8, teal, True)
    tx(581, 24, section.upper(), 8, muted, True, "right")
    rule(42)
    fs = 23
    while width(title, fs, False, True) > 542:
        fs -= 0.5
    tx(39, 57, title, fs, ink, serif=True)
    if deck:
        para(95, deck, sz=10.4, c=muted)
    rule(790)
    tx(39, 801, "Inventario de 200 reportes   /   18 estaciones", 8, muted)
    tx(581, 800, f"{num:02d}", 9, teal, True, "right")


def end():
    pdf.savefig(fig, dpi=190)
    plt.close(fig)


def axat(x, y, w, h):
    ax = fig.add_axes([x / W, 1 - (y + h) / H, w / W, h / H])
    ax.grid(axis="y", color=line, lw=0.55)
    ax.set_axisbelow(True)
    ax.tick_params(pad=4)
    return ax


def table(y, heads, rows, ws, rh=23, fs=9.4, left=(0,), em=()):
    assert sum(ws) == 542, sum(ws)
    for j, row in enumerate([heads] + list(rows)):
        top = y + j * rh
        if j == 0:
            box(39, top, 542, rh, "#1b5058")
        elif j in em:
            box(39, top, 542, rh, "#deefea")
        elif j % 2 == 0:
            box(39, top, 542, rh, "#f0f5f5")
        xx = 39
        for l, (v, wd) in enumerate(zip(row, ws)):
            size = fs if j else min(9, fs)
            bold = j == 0 or j in em
            while width(str(v), size, bold) > wd - 10:
                size -= 0.25
            if size < 7:
                print("table small", num, v, size)
            tx(
                xx + 6 if l in left else xx + wd - 6,
                top + (rh - size) / 2 - 1,
                v,
                size,
                "white" if not j else ink,
                bold,
                "left" if l in left else "right",
            )
            xx += wd
    return y + rh * (len(rows) + 1)


def note(y, title, body, h=74):
    box(39, y, 542, h, pale)
    box(39, y, 3, h, teal)
    tx(51, y + 10, title, 10, teal, True)
    bottom = para(y + 27, body, 51, 518, 9.4, muted, 1.39)
    if bottom > y + h:
        print("note overflow", num, bottom - y, h)


def legend(y):
    for x, co, ma, label in [
        (43, blue, "o", "Durante el inventario, sin reporte"),
        (253, gold, "+", "Después del inventario"),
        (420, red, "D", "Con deslave reportado"),
    ]:
        fig.add_artist(
            Line2D(
                [x / W],
                [1 - (y + 4.8) / H],
                transform=fig.transFigure,
                color=co,
                marker=ma,
                markersize=5,
                ls="none",
            )
        )
        tx(x + 9, y, label, 8.5, muted)


def scatter(st, y=178, height=153):
    q = d[d.st == st]
    low = max(0, 5 * np.floor((q.sat.min() - 1.6) / 5))
    high = min(101, 5 * np.ceil((q.sat.max() + 1.5) / 5))
    top = q.rain.max() * 1.07
    for j, k in enumerate(src):
        xx = 74 + j * 278
        tx(xx, y - 19, src[k] + "  ·  mm en 24 h", 9, ink, True)
        ax = axat(xx, y, 223, height)
        dat = q[q.src == k]
        for cond, col, s, m, al in [
            (dat.period == "después", gold, 11, "+", 0.63),
            ((dat.period == "durante") & ~dat.hit, blue, 7, "o", 0.53),
            (dat.hit, red, 29, "D", 1),
        ]:
            f = dat[cond]
            ax.scatter(
                f.sat,
                f.rain,
                s=s,
                c=col,
                marker=m,
                alpha=al,
                lw=0.55 if m != "o" else 0,
                **({"edgecolors": "white"} if m == "D" else {}),
                rasterized=m != "D",
            )
        ax.set_xlim(low, high)
        ax.set_ylim(-0.038 * top, top)
        ax.xaxis.set_major_locator(MaxNLocator(5, integer=True))
        ax.yaxis.set_major_locator(MaxNLocator(5, integer=True))
        ax.set_xlabel("Saturación antecedente (%)", fontsize=8.5, labelpad=5)


def linecase(ID, n, y, height=123):
    g = a[(a.id == ID) & (a.day >= -n)].copy()
    x = np.arange(len(g))
    ax = axat(72, y, 472, height)
    right = ax.twinx()
    for k, color, mark, ls in [
        ("p", blue, "o", "-"),
        ("m", teal, "s", "--"),
        ("s", orange, "D", "-"),
    ]:
        obj = right if k == "s" else ax
        obj.plot(
            x,
            g[k],
            color=color,
            marker=mark,
            ms=3.8,
            ls=ls,
            lw=1.45,
            clip_on=False,
            mfc="white" if k == "m" else color,
        )
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r.day} {months[r.month-1]}" for r in g.t], fontsize=7.4)
    ax.get_xticklabels()[-1].set_weight("bold")
    ax.set_xlim(-0.22, n + 0.22)
    ax.set_ylim(0, max(5, g[["p", "m"]].max().max() * 1.07))
    ax.yaxis.set_major_locator(MaxNLocator(5))
    right.set_ylim(0, 100)
    right.tick_params(colors=orange, pad=4)
    ax.axvline(n, color=muted, lw=0.75, ls=":")
    tx(72, y - 17, "Pluviómetro (mm)", 8.6, blue, True)
    tx(184, y - 17, "MRMS (mm)  - - -", 8.6, teal, True)
    tx(544, y - 17, "Saturación a las 00:00 (%)", 8.6, orange, True, "right")


months = "ene feb mar abr may jun jul ago sep oct nov dic".split()
