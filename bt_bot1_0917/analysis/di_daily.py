"""Суточная доля do_predict=1 и медиана DI по всем парам — поиск связи с рестартами."""
import pandas as pd
hp = pd.read_pickle("/w/analysis/historic_predictions.pkl")
P = pd.concat([d.assign(pair=p) for p, d in hp.items()])
P["date"] = pd.to_datetime(P["date_pred"], utc=True)
P = P[(P.date >= "2026-08-15") & (P.date < "2026-09-15")]
g = P.groupby(P.date.dt.floor("6h")).agg(dp=("do_predict", "mean"), di=("DI_values", "median"), n=("pair", "size"))
print(g[(g.dp < 0.99)].round(3).to_string())
print(g.loc["2026-08-24":"2026-08-27"].round(3).to_string())
