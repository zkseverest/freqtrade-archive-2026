"""Лучшая версия на 72 свечах (144 ч = 36 баров 4h) против лучшей версии пары по всей one-карте."""
import pandas as pd

IS = (2022, 2023, 2024, 2025)
keys = ["pair", "cross", "sl", "tp", "hb"]


def agg(path: str) -> pd.DataFrame:
    t = pd.read_csv(path)
    t = t[t.year.isin(IS)]
    g = (t.groupby(keys).agg(years=("year", "nunique"), usdt_is=("usdt", "sum"), pf_min=("pf_usdt", "min"),
                              n_year=("n", "mean")).reset_index())
    return g[g.years == 4]


h72 = agg("analytics/runs/m2h/one_map_h72/one_map_by_year.csv")
full = agg("analytics/runs/m2h/one_map/one_map_by_year.csv")
b72 = h72.sort_values("usdt_is", ascending=False).groupby("pair").head(1).set_index("pair")
bfull = full.sort_values("usdt_is", ascending=False).groupby("pair").head(1).set_index("pair")
rows = []
for p in bfull.index:
    if p not in b72.index:
        continue
    a, b = b72.loc[p], bfull.loc[p]
    rows.append({"pair": p, "hb72_best": "%s %.2g/%.2g" % (a.cross, a.sl, a.tp), "hb72_usdt": round(a.usdt_is),
                 "hb72_pfmin": round(a.pf_min, 2), "hb72_n": round(a.n_year),
                 "map_best": "%s %.2g/%.2g hb%d" % (b.cross, b.sl, b.tp, b.hb), "map_usdt": round(b.usdt_is),
                 "map_pfmin": round(b.pf_min, 2), "delta": round(a.usdt_is - b.usdt_is)})
r = pd.DataFrame(rows).sort_values("delta", ascending=False)
pd.set_option("display.width", 200)
print(r.to_string(index=False))
print("пар, где hb72 лучше лучшей версии карты:", int((r.delta > 0).sum()), "из", len(r))
