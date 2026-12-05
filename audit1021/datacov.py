"""Покрытие ZEC на ВПС2 после докачки (сверка 21.10.2026): начало, конец, дыры, нулевые объёмы."""
import pandas as pd
D = "/d"
for f, step in [("ZEC_USDT_USDT-2h-futures", "2h"), ("ZEC_USDT_USDT-1h-futures", "1h"), ("ZEC_USDT_USDT-1h-mark", "1h"), ("ZEC_USDT_USDT-1h-funding_rate", "1h")]:
    d = pd.read_feather(f"{D}/{f}.feather")
    dd = d.date
    gaps = d.loc[dd.diff() > pd.Timedelta(step), "date"]
    w = d[dd >= pd.Timestamp("2024-04-01", tz="UTC")]
    g2 = w.loc[w.date.diff() > pd.Timedelta(step), "date"]
    zv = int((w["volume"] == 0).sum()) if "volume" in w and "futures" in f else "-"
    print(f, "rows", len(d), "from", str(dd.min())[:16], "to", str(dd.max())[:16], "gaps(all)", len(gaps), "gaps since 2024-04", len(g2), list(map(str, g2.head(5))), "zero-vol", zv)
