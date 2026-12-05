import pandas as pd, sys
for pair, a, b in [("DASH","2026-09-18 18:00","2026-09-19 02:00"),("ATOM","2026-09-18 15:00","2026-09-18 20:00"),("ADA","2026-09-14 11:00","2026-09-15 06:00")]:
    for tf in ["1h","4h"]:
        d=pd.read_feather(f"/d/{pair}_USDT_USDT-{tf}-futures.feather")
        x=d[(d.date>=pd.Timestamp(a,tz="UTC"))&(d.date<=pd.Timestamp(b,tz="UTC"))]
        print(pair, tf); print(x[["date","open","high","low","close"]].to_string(index=False))
