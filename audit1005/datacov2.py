"""Покрытие свечей на ВПС2 после докачки (сверка 05.10.2026)."""
import os, pandas as pd
D = "/d"
P41 = "1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP POL QTUM SOL SUI TAO TRX UNI XLM XMR XRP ZEC".split()
want = {"1h": sorted(set(P41) | set("XMR AAVE XRP ETH SUI BTC SOL DOT BCH ATOM OP 1000SHIB EGLD".split())), "2h": P41, "4h": "ETH OP XLM XRP ADA AVAX DASH ATOM".split()}
bad = []
for tf, ps in want.items():
    for p in ps:
        f = f"{D}/{p}_USDT_USDT-{tf}-futures.feather"
        if not os.path.exists(f):
            bad.append((tf, p, "MISSING")); continue
        d = pd.read_feather(f, columns=["date"]).date
        step = pd.Timedelta(tf.replace("h", "h"))
        gaps = int((d.diff() > step).sum())
        if d.max() < pd.Timestamp("2026-10-04 20:00", tz="UTC") or gaps or d.min() > pd.Timestamp("2025-01-02", tz="UTC"):
            bad.append((tf, p, str(d.min())[:16], str(d.max())[:16], "gaps", gaps))
print("checked", sum(len(v) for v in want.values()), "issues", len(bad))
for b in bad: print(b)
for p in ["XMR", "SUI", "AAVE"]:
    for k in ["mark", "funding_rate"]:
        d = pd.read_feather(f"{D}/{p}_USDT_USDT-1h-{k}.feather", columns=["date"]).date
        print(p, k, str(d.max())[:16])
