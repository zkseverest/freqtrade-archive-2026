import sys; sys.path.insert(0, "/root/freqtrade-ai/analytics/runs")
import numpy as np, pandas as pd
exec(open("/root/freqtrade-ai/analytics/runs/_mtf4_rise.py").read().split("def block")[0])  # сборка full/df
rng = np.random.default_rng(3)
for pref, lab in (("w", "НЕДЕЛЯ"), ("d", "ДЕНЬ")):
    s, r, a = df[f"{pref}_strong"], df[f"{pref}_rise"], df[f"{pref}_aligned"]
    print(f"{lab}: сильный тренд И вола растёт — по годам (mean/N) против остальных сделок:")
    for y in YEARS_IS:
        g = df.year == y
        m1, m0 = df[g & s & r]["pnl"], df[g & ~(s & r)]["pnl"]
        print(f"  {y}: ячейка {m1.mean():+6.2f}/{len(m1):3d} · остальные {m0.mean():+6.2f}/{len(m0):3d}")
    print("  по парам:", " | ".join(f"{n} {cell(df[(df.node==n) & s & r]['pnl'])}" for n in NODES))
    # плацебо: случайные подмножества того же размера, 500 раз → перцентиль mean ячейки
    k = int((s & r).sum()); obs = df[s & r]["pnl"].mean(); p = df["pnl"].to_numpy()
    sims = np.array([p[rng.choice(len(p), k, replace=False)].mean() for _ in range(500)])
    print(f"  плацебо (случайные {k} сделок ×500): mean {sims.mean():+.2f}, p95 {np.percentile(sims,95):+.2f}; ячейка {obs:+.2f} = перцентиль {(sims < obs).mean()*100:.0f}")
    # то же для «по тренду И растёт»
    k2 = int((a & r).sum()); obs2 = df[a & r]["pnl"].mean()
    sims2 = np.array([p[rng.choice(len(p), k2, replace=False)].mean() for _ in range(500)])
    print(f"  «по тренду И растёт» {obs2:+.2f}/{k2}: перцентиль плацебо {(sims2 < obs2).mean()*100:.0f}")
