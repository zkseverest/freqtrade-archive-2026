"""Покрытие свечей на ВПС2 для сверки 05.10.2026."""
import os, sys, pandas as pd
D = "/d"
want = {"1h": "XMR AAVE XRP ETH SUI BTC SOL DOT BCH ATOM OP 1000SHIB EGLD XLM ADA AVAX DASH BNB IOTA LTC 1INCH ZEC".split(),
        "4h": "ETH OP XLM XRP ADA AVAX DASH ATOM".split(),
        "2h": "BNB DASH IOTA XLM ETH LTC AVAX DOT SOL 1INCH ZEC".split()}
for tf, ps in want.items():
    for p in ps:
        kinds = ["futures"] + (["mark", "funding_rate"] if tf == "1h" and p in "XMR AAVE XRP ETH SUI".split() else [])
        for kind in kinds:
            f = f"{D}/{p}_USDT_USDT-{tf}-{kind}.feather"
            if not os.path.exists(f):
                print(tf, p, kind, "MISSING"); continue
            d = pd.read_feather(f, columns=["date"])
            print(tf, p, kind, str(d.date.min())[:16], str(d.date.max())[:16], len(d))
