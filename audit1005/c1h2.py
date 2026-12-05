import pandas as pd
d=pd.read_feather("/d/ADA_USDT_USDT-4h-futures.feather")
x=d[(d.date>=pd.Timestamp("2026-09-24 12:00",tz="UTC"))&(d.date<=pd.Timestamp("2026-09-29 04:00",tz="UTC"))]
print(x[["date","open","high","low","close"]].to_string(index=False))
