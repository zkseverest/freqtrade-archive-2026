#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 v2 §11.2 — блок M, шаг M3 «навык модели MAE вне обучения» на OP.

Источник предсказаний — как в `_m2h_pairs_head_auc.py`: `models/<identifier>/backtesting_predictions/*_prediction.feather`
(склейка окон, drop_duplicates по date), непрерывные walk-forward `t4v2a_op_mae{6,12,18,36}` (gate none, переобучение 30 дней,
голова `&-mae` = −MAE предсказанный, знак #48). Бары креста каркаса (EMA 10/40) с do_predict = 1.

По годам 2024 / 2025 / 2026 (2026 = янв–сент; 2023 — июль–декабрь, справочно):
  • ρ Спирмена (предсказание `&-mae`, своя истинная метка −MAE_H) — «> 0» = навык (как `rho_own` скрипта AUC);
  • AUC «стоп» как в `_m2h_pairs_head_auc.py`: мишень — стоп раньше тейка на 48 барах 2h (`_build_heads` движка, касание по 2h, одновременное = стоп),
    балл плохости = −предсказание;
  • ρ (предсказание, R сделки базы) — по крестам, на которых база `t4v2r_op_base` открыла сделку.
Децили предсказания (пул 2024–2026 и отдельно окно ML 2024–2025): средний истинный MAE_H, доля стопов (метка 48), R ср и N сделок базы с тем же
крест-баром. Дополнительно — децили по «скользящему рангу» предсказания среди 100 прошлых крестов (так видит его гейт движка).
Выход: `<out>/m3_skill.csv`, `m3_deciles.csv` + печать markdown.

ЗАПУСК (VPS-2, docker): как M1, скрипт `_m2h_t4v2_m3.py`.
"""
from __future__ import annotations

import argparse
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4v2_m1 import BASE_CFG, HB, OUT, ROOT, SL, TP, YEARS, Mkt, as_ms, rho, zip_frame  # noqa: E402

HEADS: tuple[int, ...] = (6, 12, 18, 36)
MODELS = ROOT / "models"
YRS_M3: tuple[int, ...] = (2023, 2024, 2025, 2026)


def auc(score: np.ndarray, y: np.ndarray) -> float:
    """AUC по рангам (как `_m2h_pairs_head_auc.auc`)."""
    pos, neg = y == 1, y == 0
    if pos.sum() == 0 or neg.sum() == 0:
        return float("nan")
    r = rankdata(score)
    return float((r[pos].sum() - pos.sum() * (pos.sum() + 1) / 2) / (pos.sum() * neg.sum()))


def stop48(mk: Mkt, t: int) -> float:
    """Метка «стоп раньше тейка» на 48 барах 2h — копия `_build_heads` движка (sl = 1, если sl_i ≤ H и tp_i ≥ sl_i)."""
    n = len(mk.o2)
    if t >= n - HB - 1:
        return float("nan")
    d, A, e = mk.cd[t], mk.a[t], mk.o2[t + 1]
    hh, ll = mk.h2[t + 1: t + 1 + HB], mk.l2[t + 1: t + 1 + HB]
    if d > 0:
        tp_hits, sl_hits = hh >= e + TP * A, ll <= e - SL * A
    else:
        tp_hits, sl_hits = ll <= e - TP * A, hh >= e + SL * A
    tp_i = int(np.argmax(tp_hits)) if tp_hits.any() else HB + 1
    sl_i = int(np.argmax(sl_hits)) if sl_hits.any() else HB + 1
    return 1.0 if (tp_i >= sl_i and sl_i <= HB) else 0.0


def load_pred(h: int) -> pd.DataFrame:
    """Предсказания walk-forward `t4v2a_op_mae<h>` (как `_m2h_pairs_head_auc.py`)."""
    fs = sorted(glob.glob(str(MODELS / f"t4v2a_op_mae{h}" / "backtesting_predictions" / "*_prediction.feather")))
    if not fs:
        raise FileNotFoundError(f"нет предсказаний t4v2a_op_mae{h}")
    p = pd.concat([pd.read_feather(f) for f in fs]).drop_duplicates("date").sort_values("date")
    p["ms"] = as_ms(pd.to_datetime(p["date"], utc=True))       # ключ склейки — мс (единица datetime64 в pandas 3 плавает)
    return p[["ms", "&-mae", "do_predict"]]


def dec_table(g: pd.DataFrame, col: str, h: int, win: str, kind: str) -> list[dict]:
    """Децили колонки `col`: средний истинный MAE_H, доля стопов (метка 48), R ср и N сделок базы."""
    q = pd.qcut(g[col].rank(method="first"), 10, labels=False) + 1
    rows = []
    for k in range(1, 11):
        s = g[q == k]
        b = s[s.R.notna()]
        rows.append({"H": h, "окно": win, "по": kind, "дециль": k, "N": len(s),
                     "pred ср": round(float(s["&-mae"].mean()), 3), "MAE ист ср": round(float(s.mae_true.mean()), 2),
                     "MFE ист ср": round(float(s.mfe_true.mean()), 2),
                     "доля стопов": round(float(s.sl48.mean()), 2), "N базы": len(b),
                     "R ср базы": round(float(b.R.mean()), 3) if len(b) else np.nan})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description="M3: навык модели MAE вне обучения (OP)")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args()
    out = Path(a.out)
    mk = Mkt()
    T = zip_frame(mk, BASE_CFG, YEARS)[["t", "R", "grp"]]
    ev = pd.DataFrame({"t": mk.ev.astype(int)})
    ev["ms"] = mk.t2[ev.t.to_numpy()]
    ev["sl48"] = [stop48(mk, int(t)) for t in ev.t]
    ev = ev.merge(T, on="t", how="left")

    skill, decs = [], []
    for h in HEADS:
        p = load_pred(h)
        d = ev.merge(p, on="ms", how="inner")
        d = d[d.do_predict > 0.5].copy()
        d["mae_true"] = [mk.mae_fixed(int(t), h) for t in d.t]
        d["own"] = -d["mae_true"]
        d["mfe_true"] = [mk.mfe_fixed(int(t), h) for t in d.t]          # проверка «амплитуды»: связь предсказания с ходом В СВОЮ сторону
        d["natr"] = mk.a[d.t.to_numpy()] / mk.c2[d.t.to_numpy()]
        d["year"] = pd.to_datetime(d["ms"], unit="ms", utc=True).dt.year
        # скользящий ранг предсказания среди 100 прошлых крестов (как видит гейт движка: окно в событиях, без текущего)
        v = d["&-mae"].to_numpy(float)
        rr = np.full(len(v), np.nan)
        for i in range(len(v)):
            w = v[max(0, i - 100): i]
            if len(w) >= 15:
                rr[i] = float((w < v[i]).mean())
        d["roll_rank"] = rr
        for y in list(YRS_M3) + ["2024–25", "2024–26"]:
            g = d[d.year == y] if isinstance(y, int) else d[d.year.isin((2024, 2025) if y == "2024–25" else (2024, 2025, 2026))]
            g = g[g.mae_true.notna()]
            b = g[g.R.notna()]
            skill.append({"H": h, "год": y, "N крестов": len(g), "ρ (pred, своя метка)": round(rho(g["&-mae"], g.own), 3),
                          "AUC стоп": round(auc(-g["&-mae"].to_numpy(float), g.sl48.to_numpy(int)), 3),
                          "доля стопов": round(float(g.sl48.mean()), 3),
                          "N базы": len(b), "ρ (pred, R базы)": round(rho(b["&-mae"], b.R), 3),
                          "ρ (−pred, MFE_H)": round(rho(-g["&-mae"], g.mfe_true), 3),
                          "ρ (−pred, MAE+MFE)": round(rho(-g["&-mae"], g.mae_true + g.mfe_true), 3),
                          "ρ (−pred, NATR)": round(rho(-g["&-mae"], g.natr), 3)})
        for win, yrs in (("2024–26", (2024, 2025, 2026)), ("2024–25", (2024, 2025)), ("2026", (2026,))):
            g = d[d.year.isin(yrs) & d.mae_true.notna()]
            decs += dec_table(g, "&-mae", h, win, "pred")
            decs += dec_table(g[g.roll_rank.notna()], "roll_rank", h, win, "скольз. ранг")
    S = pd.DataFrame(skill)
    D = pd.DataFrame(decs)
    S.to_csv(out / "m3_skill.csv", index=False)
    D.to_csv(out / "m3_deciles.csv", index=False)
    print("### M3. Навык вне обучения: ρ (предсказание, своя метка), AUC «стоп», ρ (предсказание, R базы)\n")
    print(S.to_markdown(index=False))
    print("\n### M3. Децили предсказания (1 = наибольший предсказанный MAE, т. е. наименьшее `&-mae`)\n")
    for kind in ("pred", "скольз. ранг"):
        for win in ("2024–26", "2024–25", "2026"):
            sub = D[(D["по"] == kind) & (D["окно"] == win)]
            rows = []
            for h in HEADS:
                s = sub[sub.H == h].sort_values("дециль")
                rows.append({"H": h, "MAE ист ср (д1…д10)": " ".join(f"{x:.2f}" for x in s["MAE ист ср"]),
                             "MFE ист ср": " ".join(f"{x:.2f}" for x in s["MFE ист ср"]),
                             "доля стопов": " ".join(f"{x:.2f}" for x in s["доля стопов"]),
                             "R ср базы": " ".join("—" if pd.isna(x) else f"{x:+.2f}" for x in s["R ср базы"]),
                             "N / N базы": f"{int(s.N.sum())} / {int(s['N базы'].sum())}"})
            print(f"\n**по: {kind}, окно {win}**\n")
            print(pd.DataFrame(rows).to_markdown(index=False))


if __name__ == "__main__":
    main()
