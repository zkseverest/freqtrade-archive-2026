import sys; sys.path.insert(0, "/root/freqtrade-ai/analytics/runs")
import numpy as np, pandas as pd
exec(open("/root/freqtrade-ai/analytics/runs/_mtf4_rise.py").read().split("def block")[0])
def row(s):
    p = s["pnl"]; w = p[p > 0].sum(); l = -p[p < 0].sum()
    return f"{p.mean():+6.2f} | {(p>0).mean()*100:4.1f}% | {len(p):3d} | {p.sum():+7.1f} | PF {w/l if l else float('inf'):.2f}"
print("пара | срез | mean | WR | N | Σ | PF")
for n in NODES:
    s = df[df.node == n]; c = s["w_strong"] & s["w_rise"]
    print(f"{n:11s} | все сделки       | {row(s)}")
    print(f"{'':11s} | ячейка сильн∧↑   | {row(s[c])}")
    print(f"{'':11s} | остальные        | {row(s[~c])}")
    yrs = " ".join(f"{y}:{s[c & (s.year==y)]['pnl'].mean():+.1f}/{int((c & (s.year==y)).sum())}" for y in YEARS_IS)
    print(f"{'':11s} | ячейка по годам  | {yrs}")
    f = full[(full.node == n) & (full.year == 2026)]
    # 2026: strong по IS-границе пары (терциль |хода| недели на IS), rise как есть
    thr = s["w_tabs"].quantile(2/3)
    c26 = (f["w_tabs"] > thr) & f["w_rise"]
    print(f"{'':11s} | 2026 ячейка/все  | {row(f[c26]) if c26.any() else '—'}  ||  {row(f)}")
