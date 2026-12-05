"""Проверка: отличим ли результат по парам от случайного распределения тех же сделок,
и воспроизводится ли ранжирование пар между прогонами (сиды, варианты данных, live)."""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

W = "/w"
RNG = np.random.default_rng(42)
NPERM = 20000
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 100)

t = pd.read_csv(f"{W}/analysis/bot1_trades_final.csv")
t = t[t.is_open == 0].copy()
p = t["close_profit_abs"].to_numpy(float)
pairs = t["pair"].to_numpy()
n = len(p)

print(f"=== ВЫБОРКА: {n} сделок, сумма {p.sum():.2f} USDT, среднее {p.mean():.3f}, ст.откл. {p.std(ddof=1):.2f} ===")
se = p.std(ddof=1) / np.sqrt(n)
print(f"Среднее на сделку: {p.mean():.3f} ± {1.96 * se:.3f} (95 % интервал: {p.mean() - 1.96 * se:.2f} … {p.mean() + 1.96 * se:.2f} USDT)")
print(f"Итог {p.sum():.1f} USDT, 95 % интервал итога: {n * (p.mean() - 1.96 * se):.0f} … {n * (p.mean() + 1.96 * se):.0f}")

# ── перестановочный тест: те же сделки случайно раскиданы по парам (N пары сохраняется) ──
obs = pd.Series(p).groupby(pairs).sum()
cnt = pd.Series(pairs).value_counts()
perm_max, perm_min = np.empty(NPERM), np.empty(NPERM)
ge = pd.Series(0, index=obs.index, dtype=float)
idx_groups = [np.where(pairs == k)[0] for k in obs.index]
for i in range(NPERM):
    sh = RNG.permutation(p)
    sums = np.array([sh[g].sum() for g in idx_groups])
    perm_max[i], perm_min[i] = sums.max(), sums.min()
    ge += (np.abs(sums) >= np.abs(obs.values)).astype(float)
pv = (ge + 1) / (NPERM + 1)

res = pd.DataFrame({"сделок": cnt.reindex(obs.index), "PnL": obs.round(2), "p-значение": pv.round(3)})
res = res.sort_values("PnL")
print("\n=== ПЕРЕСТАНОВОЧНЫЙ ТЕСТ ПО ПАРАМ (те же сделки, случайные пары; 20 000 перестановок) ===")
print("p-значение = доля случайных раскладок, где |сумма пары| не меньше наблюдаемой")
print(res.to_string())
print(f"\nПар с p < 0.05 (по отдельности): {(pv < 0.05).sum()} из {len(pv)}")
print(f"Случайный максимум по парам: медиана {np.median(perm_max):.1f}, 95-й перцентиль {np.percentile(perm_max, 95):.1f}; наблюдаемый максимум {obs.max():.1f}")
print(f"Случайный минимум по парам: медиана {np.median(perm_min):.1f}, 5-й перцентиль {np.percentile(perm_min, 5):.1f}; наблюдаемый минимум {obs.min():.1f}")
print(f"Доля перестановок, где максимум ≥ наблюдаемого: {(perm_max >= obs.max()).mean():.3f}; "
      f"где минимум ≤ наблюдаемого: {(perm_min <= obs.min()).mean():.3f}")

# ── воспроизводимость ранжирования пар между прогонами ──
S = pd.read_csv(f"{W}/analysis/seeds_pair_table.csv", index_col=0, header=[0, 1, 2])
S.columns = [f"{c[0]}_{c[1]}_{c[2]}" for c in S.columns]
p1 = S[[c for c in S.columns if c.startswith("p1_")]]
print("\n=== РАНЖИРОВАНИЕ ПАР: корреляция Спирмена между прогонами (период 23.06–24.08) ===")
print("(1.0 — порядок пар совпал полностью, 0 — связи нет)")
cols = list(p1.columns)
M = pd.DataFrame(index=cols, columns=cols, dtype=float)
for a in cols:
    for b in cols:
        M.loc[a, b] = round(spearmanr(p1[a], p1[b])[0], 2)
print(M.to_string())
same = [(a, b) for i, a in enumerate(cols) for b in cols[i + 1:]
        if a.split("_")[1] == b.split("_")[1] and a.split("_")[1] != "LIVE"]
vals = [M.loc[a, b] for a, b in same]
print(f"\nМежду сидами одной конструкции и данных: медиана {np.median(vals):.2f} (значения {vals})")
lv = [M.loc[c, "p1_LIVE_-"] for c in cols if c != "p1_LIVE_-"]
print(f"live против бэктестов: медиана {np.median(lv):.2f} (значения {lv})")
