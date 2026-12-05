"""Окна «слепоты» bot1: часы, где у ВСЕХ пар do_predict=0 и DI=0 (нулевая заливка FreqAI)."""
import pandas as pd
hp = pd.read_pickle("/w/analysis/historic_predictions.pkl")
P = pd.concat([d.assign(pair=p) for p, d in hp.items()])
P["date"] = pd.to_datetime(P["date_pred"], utc=True)
P = P[P.date >= "2026-06-23 17:00"]
P["null"] = (P.do_predict == 0) & (P.DI_values == 0) & (P["&-fwd_sharpe"] == 0)
h = P.groupby("date")["null"].mean()
full = h[h == 1.0].index
print("часов live в pkl:", h.size, "| полностью нулевых часов:", len(full), f"({100*len(full)/h.size:.1f}%)")
# склейка в окна
if len(full):
    s = pd.Series(full)
    grp = (s.diff() != pd.Timedelta(hours=1)).cumsum()
    for _, g in s.groupby(grp):
        print(f"  {g.iloc[0]} → {g.iloc[-1]}  ({len(g)} ч)")
part = h[(h > 0) & (h < 1)]
print("частично нулевых часов:", len(part))
