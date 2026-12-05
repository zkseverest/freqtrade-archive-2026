# Независимый пересчёт без pandas: json + zipfile + datetime
import json, zipfile, glob, os
from datetime import datetime, timezone
from collections import defaultdict
def load(z):
    zf = zipfile.ZipFile(z)
    n = [x for x in zf.namelist() if x.endswith(".json") and not x.endswith("_config.json")][0]
    s = list(json.load(zf.open(n))["strategy"].values())[0]
    return s
def qkey(ts_ms, run_year=None):
    d = datetime.fromtimestamp(ts_ms/1000, tz=timezone.utc)
    y, q = d.year, (d.month-1)//3+1
    if run_year is not None and y == run_year+1 and d.month == 1 and d.day == 1 and d.hour == 0:  # принудительное закрытие на границе года
        y, q = run_year, 4
    return y, q
B = "/freqtrade/user_data/backtest_results/m2h/m2h/"
sets = {
 "bot34": ({"v2l_bnb_wa":0.82,"v2l_dash_wa":0.45,"v2l_iota_atr20":1.12,"v2l_xlm_time":1.19,"v2l_eth_dq75":1.63,"v2l_ltc_i035m20":0.79}, B, range(2021,2027)),
 "bot35": ({c:1.0 for c in ["v2b_dash_prev","v2b_iota_r1","v2b_avax_r1","v2b_ltc_r2","v2b_dot_r1","v2b_xlm_prev","v2b_bnb_r2","v2b_sol_prev","v2b_1inch_r1"]}, B, range(2021,2027)),
 "bot33": ({c:1.0 for c in ["l10_ada","l10_avax","l10_dsw","l10_atom"]}, "/freqtrade/runs/pf4lev10/", range(2022,2027)),
}
for name,(cfgs,base,years) in sets.items():
    acc = defaultdict(float); cnt = defaultdict(int); rep_tot = 0.0; my_tot = 0.0
    for cfg,w in cfgs.items():
        for y in years:
            p = f"{base}{cfg}_{y}.zip"
            if not os.path.exists(p): print("нет", p); continue
            s = load(p); rep_tot += s["profit_total_abs"]*w
            for t in s["trades"]:
                k = qkey(t["close_timestamp"], y); acc[k] += t["profit_abs"]*w; cnt[k] += 1; my_tot += t["profit_abs"]*w
    print(name, "Σ по сделкам", round(my_tot,1), "| Σ по отчётам freqtrade", round(rep_tot,1))
    print("   Q4:", {y: (round(acc[(y,4)]), cnt[(y,4)]) for y in years if (y,4) in acc})
    print("   Q3:", {y: (round(acc[(y,3)]), cnt[(y,3)]) for y in years if (y,3) in acc})
print("--- ML-боты (непрерывные прогоны)")
for n in (25,27,28,29,30,31,32):
    z = sorted(glob.glob(f"/freqtrade/user_data/backtest_results/season_ml/bot{n}/*.zip"))[-1]
    s = load(z); acc = defaultdict(float); cnt = defaultdict(int)
    for t in s["trades"]:
        k = qkey(t["close_timestamp"]); acc[k] += t["profit_abs"]; cnt[k] += 1
    print(f"bot{n}", "сделок", len(s["trades"]), "Σ", round(sum(t["profit_abs"] for t in s["trades"]),1), "отчёт", round(s["profit_total_abs"],1), s["backtest_start"][:10], s["backtest_end"][:10],
          "| Q4:", {y: (round(acc[(y,4)]), cnt[(y,4)]) for y in range(2021,2026) if (y,4) in acc})
    if n == 28: print("   bot28 сделок по кварталам 2021:", {q: cnt[(2021,q)] for q in (1,2,3,4)}, "2022:", {q: cnt[(2022,q)] for q in (1,2,3,4)})
