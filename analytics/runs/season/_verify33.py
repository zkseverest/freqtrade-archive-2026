import json, zipfile, os
from datetime import datetime, timezone
from collections import defaultdict
def load(z):
    zf = zipfile.ZipFile(z); n = [x for x in zf.namelist() if x.endswith(".json") and not x.endswith("_config.json")][0]
    return list(json.load(zf.open(n))["strategy"].values())[0]
def q(ts, run_year):
    d = datetime.fromtimestamp(ts/1000, tz=timezone.utc); y, k = d.year, (d.month-1)//3+1
    if y == run_year+1 and d.month == 1 and d.day == 1: y, k = run_year, 4
    return y, k
live = defaultdict(float); liveN = defaultdict(int); old = defaultdict(float); oldN = defaultdict(int); liq = defaultdict(int)
for y in range(2021, 2027):
    s = load(f"/freqtrade/runs/season_bot33/live33_{y}.zip")
    for t in s["trades"]:
        p = t["pair"].split("/")[0]; yy, k = q(t["close_timestamp"], y)
        live[(p, yy, k)] += t["profit_abs"]; liveN[(p, yy, k)] += 1
        if "liq" in str(t.get("exit_reason", "")).lower(): liq[(p, yy)] += 1
for tag, p in (("ada","ADA"),("avax","AVAX"),("dsw","DASH"),("atom","ATOM")):
    for y in range(2022, 2027):
        s = load(f"/freqtrade/runs/pf4lev10/l10_{tag}_{y}.zip")
        for t in s["trades"]:
            yy, k = q(t["close_timestamp"], y); old[(p, yy, k)] += t["profit_abs"]; oldN[(p, yy, k)] += 1
print("ГОД × ПАРА: живой конфиг (startup 2300, портфель) / pf4lev10 (одиночные)")
for p in ("ADA","AVAX","DASH","ATOM"):
    for y in range(2021, 2027):
        a = sum(v for (pp, yy, k), v in live.items() if pp == p and yy == y); b = sum(v for (pp, yy, k), v in old.items() if pp == p and yy == y)
        na = sum(v for (pp, yy, k), v in liveN.items() if pp == p and yy == y); nb = sum(v for (pp, yy, k), v in oldN.items() if pp == p and yy == y)
        print(f"  {p:5s} {y}: {a:+8.1f} (N {na:3d}) / {b:+8.1f} (N {nb:3d})  Δ {a-b:+7.1f}")
print("КВАРТАЛЫ портфеля, живой конфиг: Σ (N)")
for y in range(2021, 2027):
    print(" ", y, {f"Q{k}": (round(sum(v for (pp, yy, kk), v in live.items() if yy == y and kk == k)), sum(v for (pp, yy, kk), v in liveN.items() if yy == y and kk == k)) for k in (1,2,3,4)})
print("Q4 по парам, живой конфиг:")
for p in ("ADA","AVAX","DASH","ATOM"):
    print(" ", p, {y: (round(live.get((p, y, 4), 0)), liveN.get((p, y, 4), 0)) for y in range(2021, 2026)})
print("ликвидации (пара, год):", dict(liq))
