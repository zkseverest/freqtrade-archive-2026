"""
XLM VolState — L2.5-а на уровне сделок (бриф §5.A5: «обгоняет однопризнаковый vol_rank … при равном числе
удалённых сделок»). Для референсных сделок лайт (сиды 42/44/46, 2021–2026, `trades.jsonl`) и детектора
(`regime_bad_prob` walk-forward, `analytics/runs/xlm_vg/l2_det/<tag>/regime_bad_prob_<tag>.csv`):

  • prob сделки = значение колонки на баре сигнала (open_date − 4h; известно на закрытии этого бара);
  • k(год, сид) = число лонгов референса с vol_rank > 0.80 на баре сигнала (= удаление L1 T=0.80 на уровне сделок);
  • удаление детектором = k сделок года с наибольшей prob (любого направления); контроль — то же по
    детектору на одном vol_rank (`..._volrank.csv`); ещё контроль — k случайных сделок (×200, среднее и p95).
  • эффект = −Σ PnL удалённых сделок (что осталось бы в кармане), по сидам × годам; Σ IS и Σ 6 лет.

Запуск: python3 analytics/runs/_xvg_l2_equalk.py A_k10_all A_d30_all
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

DET = Path("/home/dev/trade/analytics/runs/xlm_vg/l2_det")
TRADES = Path("/home/dev/trade/user-data-ai/analysis/xlm_regime_map/trades.jsonl")
FEATHER = Path("/home/dev/trade/user-data-ai/data/binance/futures/XLM_USDT_USDT-4h-futures.feather")
OUT = Path("/home/dev/trade/analytics/runs/xlm_vg/l2_det/equalk")
SEEDS = (42, 44, 46)
YEARS = (2021, 2022, 2023, 2024, 2025, 2026)
T_L1 = 0.80
N_RND = 200


def vol_rank_series() -> pd.Series:
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df.set_index("date").sort_index()
    tr_ = pd.concat([df["high"] - df["low"], (df["high"] - df["close"].shift()).abs(),
                     (df["low"] - df["close"].shift()).abs()], axis=1).max(axis=1)
    atr_pct = tr_.rolling(14).mean() / df["close"] * 100
    return atr_pct.rolling(6 * 365, min_periods=6 * 90).rank(pct=True)


def load_ref() -> pd.DataFrame:
    t = pd.DataFrame([json.loads(l) for l in open(TRADES, encoding="utf-8")])
    t = t[(t.kind == "lite_ref") & (t.seed.isin(SEEDS))].copy()
    t["open"] = pd.to_datetime(t.open_date, utc=True).astype("datetime64[ns, UTC]")
    t["sig"] = t["open"] - pd.Timedelta(hours=4)
    t["year"] = t["open"].dt.year
    t["seed"] = t["seed"].astype(int)
    t["long"] = ~t["is_short"].astype(bool)
    return t[["seed", "year", "open", "sig", "long", "profit_abs"]].reset_index(drop=True)


def attach(t: pd.DataFrame, s: pd.Series, name: str) -> pd.DataFrame:
    s = s.rename(name).reset_index().rename(columns={"index": "date"})
    s["date"] = pd.to_datetime(s["date"], utc=True).astype("datetime64[ns, UTC]")
    s = s.sort_values("date")
    t = t.sort_values("sig")
    return pd.merge_asof(t, s, left_on="sig", right_on="date", direction="backward",
                         tolerance=pd.Timedelta(hours=4)).drop(columns=["date"])


def main() -> None:
    tags = sys.argv[1:] or ["A_k10_all", "A_d30_all"]
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(7)
    t = attach(load_ref(), vol_rank_series(), "vr")
    lines = []
    for tag in tags:
        for kind, fname in (("det", f"regime_bad_prob_{tag}.csv"), ("volrank", f"regime_bad_prob_{tag}_volrank.csv")):
            p = pd.read_csv(DET / tag / fname)
            p["date"] = pd.to_datetime(p["date"], utc=True).astype("datetime64[ns, UTC]")
            tt = attach(t, p.set_index("date")["regime_bad_prob"], "prob")
            rows = []
            for s in SEEDS:
                for y in YEARS:
                    g = tt[(tt.seed == s) & (tt.year == y)]
                    l1 = g[g.long & (g.vr > T_L1)]
                    k = len(l1)
                    row = {"tag": tag, "kind": kind, "seed": s, "year": y, "N": len(g), "k": k,
                           "L1_removed_pnl": float(l1.profit_abs.sum())}
                    gp = g[g.prob.notna()]
                    if k > 0 and len(gp) >= k:
                        top = gp.nlargest(k, "prob")
                        row["det_removed_pnl"] = float(top.profit_abs.sum())
                        row["det_min_prob"] = float(top.prob.min())
                        row["overlap_with_L1"] = int(top.index.isin(l1.index).sum())
                        rnd = [float(g.sample(k, random_state=int(rng.integers(1e9))).profit_abs.sum()) for _ in range(N_RND)]
                        row["rnd_removed_mean"] = float(np.mean(rnd))
                        row["rnd_removed_p05"] = float(np.percentile(rnd, 5))   # «удалили самое убыточное» = низкий квантиль
                    else:
                        row["det_removed_pnl"] = np.nan
                        row["det_min_prob"] = np.nan
                        row["overlap_with_L1"] = np.nan
                        row["rnd_removed_mean"] = np.nan
                        row["rnd_removed_p05"] = np.nan
                    row["prob_coverage"] = float(g.prob.notna().mean()) if len(g) else np.nan
                    rows.append(row)
            R = pd.DataFrame(rows)
            R.to_csv(OUT / f"equalk_{tag}_{kind}.csv", index=False)
            # сводка: эффект = −(PnL удалённых); IS = 2023–2025; 6 лет
            is_ = R[R.year.isin((2023, 2024, 2025))]
            def eff(df: pd.DataFrame, col: str) -> str:
                v = -df.groupby("seed")[col].sum()
                return f"{v.mean():+.1f}±{v.std(ddof=0):.1f} (с42 {v.get(42, np.nan):+.1f} / с44 {v.get(44, np.nan):+.1f} / с46 {v.get(46, np.nan):+.1f})"
            lines.append(f"\n== {tag} · {kind}: k по годам (с42/с44/с46): " +
                         " ".join(f"{y}:" + "/".join(str(int(R[(R.seed == s) & (R.year == y)].k.iloc[0])) for s in SEEDS) for y in YEARS))
            lines.append(f"  эффект IS-3г  L1 {eff(is_, 'L1_removed_pnl')} | детектор {eff(is_.dropna(subset=['det_removed_pnl']), 'det_removed_pnl')} | случайные k {eff(is_.dropna(subset=['rnd_removed_mean']), 'rnd_removed_mean')}")
            avail = R.dropna(subset=["det_removed_pnl"])
            lines.append(f"  эффект по годам (mean по сидам): " + " ".join(
                f"{y}: L1 {-R[R.year == y].L1_removed_pnl.mean():+.1f} / det {-avail[avail.year == y].det_removed_pnl.mean():+.1f} / rnd {-avail[avail.year == y].rnd_removed_mean.mean():+.1f}"
                if (avail.year == y).any() else f"{y}: L1 {-R[R.year == y].L1_removed_pnl.mean():+.1f} / det n/a" for y in YEARS))
            lines.append(f"  пересечение удалённых (det ∩ L1) Σ по сидам×IS-годам: {int(avail[avail.year.isin((2023, 2024, 2025))].overlap_with_L1.sum())} из k Σ {int(is_.k.sum())}")
    (OUT / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
