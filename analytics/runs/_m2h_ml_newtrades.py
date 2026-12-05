"""
Ветка MACross-2H — природа «новых» сделок ML-точек (дополнение к `_m2h_ml_decomp.py`, §21.3).

Вопрос: сделка точки, отсутствующая в контроле и открытая внутри открытой сделки контроля, —
это (а) следующий крест противоположного направления, взятый на освобождённом вето слоте,
или (б) та же сделка, вошедшая на 1–2 бара позже внутри эпизода сигнала (гейт пропустил не
на баре креста, а позже)? Во втором случае «вето» на самом деле задержка входа, и
классификация kept/veto/new в разложении неверна.

Для каждой новой сделки: охватывающая сделка контроля, совпадение направления, зазор в барах
от её входа; для каждой отвергнутой сделки контроля: есть ли в точке сделка того же
направления в пределах `EPISODE_BARS` баров после неё (задержанный вход).

ЗАПУСК (VPS-2, docker, рядом с `_m2h_ml_decomp.py`)
  python3 analytics/runs/_m2h_ml_newtrades.py
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from _m2h_ml_decomp import IS_YEARS, NODES, PAIRS, load_years, split_groups

BAR: pd.Timedelta = pd.Timedelta(hours=2)
EPISODE_BARS: int = 6


def enclosing(t0: pd.Timestamp, ref: pd.DataFrame) -> pd.Series | None:
    """Сделка ref, внутри которой лежит момент t0 (первая по времени), либо None."""
    hit = ref[(ref.open < t0) & (ref.close > t0)]
    return None if hit.empty else hit.iloc[0]


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: природа новых сделок ML-точек")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--ctrl", default="m2mlp_{pair}")
    ap.add_argument("--points", default="m2ret_{pair}_{node}")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/ml_retest")
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)

    rows: list[dict] = []
    for pair in PAIRS:
        ctrl = load_years(zips, args.ctrl.format(pair=pair))
        for node in NODES:
            ml = load_years(zips, args.points.format(pair=pair, node=node))
            if all(ml[y].empty for y in IS_YEARS):
                continue
            same_dir: list[bool] = []
            gaps: list[float] = []
            prof_same: list[float] = []
            prof_opp: list[float] = []
            prof_out: list[float] = []
            n_out = 0
            delayed = 0
            n_veto = 0
            for y in IS_YEARS:
                c, m = ctrl[y], ml[y]
                if c.empty or m.empty:
                    continue
                g = split_groups(c, m)
                for _, t in g["new"].iterrows():
                    e = enclosing(t.open, c)
                    if e is None:
                        n_out += 1
                        prof_out.append(float(t.profit_abs))
                        continue
                    sd = bool(t.is_short) == bool(e.is_short)
                    same_dir.append(sd)
                    gaps.append((t.open - e.open) / BAR)
                    (prof_same if sd else prof_opp).append(float(t.profit_abs))
                for _, v in g["veto"].iterrows():
                    n_veto += 1
                    win = m[(m.open > v.open) & (m.open <= v.open + EPISODE_BARS * BAR) & (m.is_short == v.is_short)]
                    if not win.empty:
                        delayed += 1
            n_in = len(same_dir)
            rows.append({
                "pair": pair.upper(), "node": node,
                "n_new": n_in + n_out, "n_inside": n_in, "n_outside": n_out,
                "same_dir_share": round(float(np.mean(same_dir)), 2) if n_in else np.nan,
                "gap_bars_med": round(float(np.median(gaps)), 1) if gaps else np.nan,
                "gap_le6_share": round(float(np.mean(np.asarray(gaps) <= EPISODE_BARS)), 2) if gaps else np.nan,
                "avg_same": round(float(np.mean(prof_same)), 2) if prof_same else np.nan,
                "avg_opp": round(float(np.mean(prof_opp)), 2) if prof_opp else np.nan,
                "avg_out": round(float(np.mean(prof_out)), 2) if prof_out else np.nan,
                "n_veto": n_veto, "veto_delayed": delayed,
                "delayed_share": round(delayed / n_veto, 2) if n_veto else np.nan,
            })
    r = pd.DataFrame(rows)
    r.to_csv(out / "ml_retest_newtrades.csv", index=False)
    pd.set_option("display.width", 250)
    print("=== Новые сделки точек: направление против охватывающей сделки контроля, зазор в барах, "
          "доля «задержанных» среди отвергнутых ===")
    print(r.to_string(index=False))
    print(f"\nмедиана доли одного направления {r.same_dir_share.median():.2f}; "
          f"медиана зазора {r.gap_bars_med.median():.1f} бар; медиана доли задержанных среди вето {r.delayed_share.median():.2f}")


if __name__ == "__main__":
    main()
