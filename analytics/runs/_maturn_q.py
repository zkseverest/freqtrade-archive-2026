import pandas as pd
pd.set_option("display.width",250); pd.set_option("display.max_columns",40)
g=pd.read_csv("/w/analytics/runs/m2h/maturn/grid_summary.csv")
a=g[g.variant.str.startswith("add_")].sort_values("med_carrier",ascending=False)
cols=["variant","med_carrier","min_carrier","carriers_pos","cy_pos","cy_neg","fired","x_sum","x_years_pos","x2022","x2023","x2024","x2025","x2026"]
print(a[cols].head(20).round(1).to_string(index=False))
print("\nadd с медианой > 0 — сработало (всего по 35 носитель-годам):")
print(a[a.med_carrier>0].fired.describe().round(1).to_string())
# fixtp и add на тех же уровнях взвода, без фильтров
print(g[g.variant.isin(["fixtp_a0.5","fixtp_a0.6","fixtp_a0.7","fixtp_a0.8","fixtp_a0.9","notp"])][cols].round(1).to_string(index=False))
