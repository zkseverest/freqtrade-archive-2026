"""
Grid 1h / 2h / 4h, часть 6, блок C4 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.3): дескриптивная сводка признаков inter_pair_indices — БЕЗ обучения, порогов,
правил и гейтов.
  (а) заполненность по годам (доля не-NaN часов) — из таблиц построителя;
  (б) дубликаты внутри группы (|ρ Спирмена| ≥ 0.95 на часах 2022–2025, общие признаки) и VIF (после отбрасывания дубликатов; > 10 — отметить);
  (в) связь с существующими группами (ETH 1h: momentum / trend / volatility / volume / grid_geometry) — max |ρ| признака с любой их колонкой (≥ 0.95 — отметить);
  (г) стабильность по годам: медиана и межквартильный размах признака по годам 2022–2025, сдвиг медианы года от медианы всех лет в IQR (> 1 — отметить);
  (д) связь с исходами сделок опор (1h F1а-фин `c_14:0`, 2h К1 `d_0a:0`, 4h-б GW8-обе + правило H `d_0c:2`; IS 2022–2025): значение признака на последнем закрытом часе
      перед входом (час входа − 1 ч), терцили по сделкам опоры → PF / N по сторонам («признак × терциль»); разброс PF между крайними терцилями — описание, не правило.
Выход: out/d_c/c4.md (сводка), c4_terciles.csv (полная таблица терцилей), c4_features.csv (паспорт признаков).
    bash runs/grid_1h4h_p6/run_ix.sh analytics/runs/grid_range/gd_c4.py
"""
from __future__ import annotations

import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")

BASE = "/home/dev/trade/analytics/runs/grid_range"
IDX = "/home/dev/trade/user-data-ai/data/indices"
UD = "/home/dev/trade/user-data-ai"
OPORS = (("1h F1а-фин", "c_14", 0), ("2h К1-обе", "d_0a", 0), ("4h-б GW8-обе + H", "d_0c", 2))
YEARS = [2022, 2023, 2024, 2025]


def pf(x: np.ndarray) -> float:
    g, l = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)


def vif(X: pd.DataFrame) -> pd.Series:
    """VIF по МНК (стандартизованные колонки, строки без NaN)."""
    Z = X.dropna()
    Z = (Z - Z.mean()) / Z.std().replace(0, np.nan)
    Z = Z.dropna(axis=1)
    out = {}
    A = Z.values
    for j, c in enumerate(Z.columns):
        y = A[:, j]
        Xo = np.delete(A, j, axis=1)
        beta, *_ = np.linalg.lstsq(Xo, y, rcond=None)
        r2 = 1 - ((y - Xo @ beta) ** 2).sum() / (y ** 2).sum()
        out[c] = 1.0 / max(1e-9, 1 - r2)
    return pd.Series(out)


def main() -> None:
    os.makedirs(f"{BASE}/out/d_c", exist_ok=True)
    C = pd.read_feather(f"{IDX}/idx_1h.feather").set_index("date")
    P = pd.read_feather(f"{IDX}/idx_pairs_1h.feather").set_index("date")
    feats = [c for c in C.columns if not c.startswith("ix_lvl_")]
    pfeats = sorted({c.split("__")[0] for c in P.columns})
    is_ = (C.index.year >= 2022) & (C.index.year <= 2025)
    L: List[str] = ["# C4 — дескриптивная сводка признаков inter_pair_indices (без обучения, порогов и правил)", "",
                    f"Общих признаков {len(feats)}, «пара против MAJ» {len(pfeats)} (× 36 пар); часы IS 2022–2025: {int(is_.sum())}.", ""]
    # (а)
    yrs = C.index.year
    L += ["## (а) Заполненность (доля часов с значением) — минимум по признакам группы", "", "| год | мин | медиана | признаки с < 90 % |", "|---|---:|---:|---|"]
    for y in [2021] + YEARS + [2026]:
        fr = C.loc[yrs == y, feats].notna().mean()
        low = ", ".join(fr[fr < 0.9].index[:8])
        L.append(f"| {y} | {fr.min():.0%} | {fr.median():.0%} | {low or '—'} |")
    # (б)
    S = C.loc[is_, feats].rank()
    rho = S.corr()
    dup = []
    for i, a in enumerate(feats):
        for b in feats[i + 1:]:
            r = rho.loc[a, b]
            if np.isfinite(r) and abs(r) >= 0.95:
                dup.append((a, b, r))
    drop = set()
    for a, b, _ in dup:
        if a not in drop:
            drop.add(b)
    keep = [f for f in feats if f not in drop]
    sub = C.loc[is_, keep].iloc[::6]
    v = vif(sub)
    L += ["", f"## (б) Дубликаты внутри группы (|ρ Спирмена| ≥ 0.95, часы 2022–2025): {len(dup)} пар", ""]
    L += [f"- {a} ~ {b}: ρ {r:+.3f}" for a, b, r in dup[:40]]
    L += ["", f"VIF (после отбрасывания второго из пары дубликатов; {len(keep)} признаков, каждый 6-й час): > 10 — {int((v > 10).sum())}: "
          + ", ".join(f"{k} {x:.0f}" for k, x in v[v > 10].sort_values(ascending=False).head(20).items()), ""]
    # (в)
    from feature_lab.core.pipeline import build_all_groups
    from target_lab.core.data import load_feather
    eth = load_feather(UD, "binance", "ETH/USDT:USDT", "1h", "futures", "20220101-20260101")
    raw, _ = build_all_groups(eth, ["momentum", "trend", "volatility", "volume", "grid_geometry"])
    j = pd.concat([C.reindex(eth.index)[feats], P.reindex(eth.index)[[f"{x}__ETHUSDT" for x in pfeats]].rename(columns=lambda c: c.split("__")[0])], axis=1)
    rk_j, rk_r = j.rank(), raw.rank()
    mx = {}
    for c in j.columns:
        cc = rk_r.corrwith(rk_j[c])
        mx[c] = (float(cc.abs().max()), str(cc.abs().idxmax()) if cc.notna().any() else "—")
    hi = {k: x for k, x in mx.items() if x[0] >= 0.95}
    L += ["## (в) Связь с существующими группами (ETH 1h 2022–2025; momentum / trend / volatility / volume / grid_geometry)", "",
          f"max |ρ| ≥ 0.95 — {len(hi)}: " + ", ".join(f"{k} ~ {x[1]} {x[0]:.2f}" for k, x in list(hi.items())[:20]),
          f"медиана max |ρ| по признакам группы — {np.median([x[0] for x in mx.values()]):.2f}", ""]
    # (г)
    L += ["## (г) Стабильность по годам — признаки со сдвигом медианы года > 1 IQR всех лет", "", "| признак | медиана 22 / 23 / 24 / 25 | IQR всех лет | макс. сдвиг / IQR |", "|---|---|---:|---:|"]
    passport = []
    for c in feats:
        x = C.loc[is_, c]
        q1, q3 = x.quantile(0.25), x.quantile(0.75)
        iqr = q3 - q1
        med = x.median()
        meds = [x[x.index.year == y].median() for y in YEARS]
        sh = max(abs(m - med) for m in meds) / iqr if iqr and np.isfinite(iqr) and iqr > 0 else np.nan
        passport.append({"feature": c, "median": med, "iqr": iqr, "shift_iqr": sh, "dup_of": next((a for a, b, _ in dup if b == c), ""),
                         "vif": float(v.get(c, np.nan)), "max_rho_groups": mx.get(c, (np.nan, ""))[0], "rho_with": mx.get(c, (np.nan, ""))[1]})
        if np.isfinite(sh) and sh > 1:
            L.append(f"| {c} | " + " / ".join(f"{m:.3g}" for m in meds) + f" | {iqr:.3g} | {sh:.2f} |")
    pp = pd.DataFrame(passport).sort_values("shift_iqr", ascending=False).head(10)
    L += ["", "Наибольший сдвиг медианы года (в IQR всех лет), топ-10: " + "; ".join(f"{r.feature} {r.shift_iqr:.2f}" for r in pp.itertuples())]
    # (д)
    rows: List[Dict] = []
    for lab, tag, node in OPORS:
        t = pd.read_feather(f"{BASE}/out/{tag}/trades.feather")
        t = t[(t["node"] == node) & (t["year"] >= 2022) & (t["year"] <= 2025)].copy()
        t["h"] = pd.to_datetime(t["open"], utc=True) - pd.Timedelta(hours=1)
        Fc = C.reindex(pd.DatetimeIndex(t["h"]))[feats].reset_index(drop=True)   # DatetimeIndex — с часовым поясом (как у индекса таблицы)
        Fp = pd.DataFrame({f: [P[f"{f}__{p}USDT"].get(h, np.nan) if f"{f}__{p}USDT" in P.columns else np.nan for p, h in zip(t["pair"], t["h"])] for f in pfeats})
        F = pd.concat([Fc, Fp], axis=1)
        pnl, side = t["pnl"].values, t["side"].values
        for c in F.columns:
            x = F[c].values.astype(float)
            ok = np.isfinite(x)
            if ok.sum() < 60:
                continue
            q = np.quantile(x[ok], [1 / 3, 2 / 3])
            terc = np.where(~ok, -1, np.where(x <= q[0], 0, np.where(x <= q[1], 1, 2)))
            for sd, sn in ((1, "лонг"), (-1, "шорт")):
                r = {"opora": lab, "feature": c, "side": sn}
                for k in (0, 1, 2):
                    m = (terc == k) & (side == sd)
                    r[f"N{k + 1}"] = int(m.sum())
                    r[f"PF{k + 1}"] = pf(pnl[m]) if m.sum() else np.nan
                rows.append(r)
    T = pd.DataFrame(rows)
    T.to_csv(f"{BASE}/out/d_c/c4_terciles.csv", index=False)
    pd.DataFrame(passport).to_csv(f"{BASE}/out/d_c/c4_features.csv", index=False)
    L += ["", "## (д) Связь с исходами сделок опор: PF по терцилям признака (полная таблица — c4_terciles.csv)", ""]
    for lab, _, _ in OPORS:
        for sn in ("лонг", "шорт"):
            x = T[(T["opora"] == lab) & (T["side"] == sn)].copy()
            if x.empty:
                continue
            fin = np.isfinite(x["PF1"]) & np.isfinite(x["PF3"])
            x["spread"] = np.where(fin, (x["PF3"] - x["PF1"]).abs(), np.nan)
            top = x.sort_values("spread", ascending=False).head(8)
            L.append(f"**{lab} · {sn}** (N на терциль ≈ {int(x['N1'].median())}): признаков {len(x)}; |PF T3 − PF T1| медиана {x['spread'].median():.2f}; наибольший разброс — "
                     + "; ".join(f"{r.feature} {r.PF1:.2f} / {r.PF2:.2f} / {r.PF3:.2f}" for r in top.itertuples()))
            L.append("")
    open(f"{BASE}/out/d_c/c4.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:60]), flush=True)
    print("готово: out/d_c/c4.md", flush=True)


if __name__ == "__main__":
    main()
