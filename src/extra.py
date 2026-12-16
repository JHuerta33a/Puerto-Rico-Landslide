from model import *

monthly = []
for row in h.itertuples():
    ref = z[
        (z.st == row.st)
        & (z.src == row.src)
        & (z.date.dt.month == row.date.month)
        & (z.date.dt.year == row.date.year)
    ]
    monthly.append(
        [len(ref), ref.rain.median(), ref.sat.median(), ref.quarter.mean() * 100]
    )
hits = h.copy()
hits[["nref", "medP", "medS", "jointref"]] = monthly
hits["deltaP"] = hits.rain - hits.medP
hits["deltaS"] = hits.sat - hits.medS
hits = hits.merge(e[key + ["ids"]], on=key, validate="many_to_one")
assert hits.nref.min() >= 10


def datestr(v):
    return v.strftime("%d/%m/%Y") if pd.notna(v) else "—"


def fmt(v, n=1, sign=False):
    if pd.isna(v):
        return "—"
    return (
        format(float(v), ("+" if sign else "") + f".{n}f")
        .replace(".", ",")
        .replace("-", "−")
    )


def flag(x):
    return "Sí" if x else "No"


def sep(x):
    return x.date.between("2022-09-01", "2022-09-30")


def refseason(t):
    return (
        t.groupby("st")
        .agg(
            n=("date", "size"),
            S=("sat", "median"),
            P90=("p", lambda v: v.quantile(0.9)),
            M90=("m", lambda v: v.quantile(0.9)),
        )
        .reindex(stns)
    )


during = refseason(u[u.period == "durante"])
after = refseason(u[u.period == "después"])


def summary_station(st, k):
    q = d[(d.st == st) & (d.src == k)]
    blue = q[(q.period == "durante") & ~q.hit]
    gold = q[q.period == "después"]
    red = q[q.hit]
    return [
        st,
        src[k],
        b.loc[st].start,
        b.loc[st].end,
        q.date.min(),
        q.date.max(),
        len(blue),
        len(red),
        len(gold),
        blue.rain.median(),
        blue.sat.median(),
        red.rain.median(),
        red.sat.median(),
        red.rp.median(),
        red.rs.median(),
        red.quarter.sum(),
        gold.rain.median(),
        gold.sat.median(),
        blue.rain.quantile(0.9),
        gold.rain.quantile(0.9),
        b.loc[st].probe,
    ]


def linestats(st, k, n):
    q = cohort(k, n)
    q = q[q.st == st]
    t = str(n)
    return [
        st,
        src[k],
        n,
        len(q),
        len(q[sep(q)]),
        q[k + t].median(),
        q[k + "0"].median(),
        q["s0"].median(),
        q["ds" + t].median(),
        (q["ds" + t] > 0).sum(),
    ]
