"""
Grid 1h / 4h, часть 5, блок X0 (бриф §2.6): флаги «мажоры во флэте» на часовой сетке — ранг σ лог-доходностей источника за окно W часов среди последних 365 дней (только прошлые
бары: σ по закрытиям до часа t включительно, ранг — по окну 365 × 24 значений, заканчивающемуся на t; флаг часа t известен на его закрытии). Источники: MAJ (индекс MAJ_cap
Crypto Index — уровни `levels_1h.parquet`, ядро `gc_idx.py` = копия `idx_core.py`), BTC, ETH (часовые закрытия `panel_close.parquet`). W ∈ {24, 50, 100} ч; флаг = ранг ≤ q,
q ∈ {0.2, 0.3, 0.4, 0.5} (применяется в стенде, ключ `xflat`).
Сверка: определение Crypto Index F1 на 2h (2h-бар — последние два часовых закрытия, σ 2h-доходностей за 25 баров, ранг за 365 × 12 баров, мин. 1000) пересчитано здесь и сравнено
с `runs/crypto_index/out/y2/flags_2h.parquet` (MAJ / BTC, пороги 0.3 и 0.5) — совпадение ≥ 99.9 % баров обязательно до денег.
Выход: out/c_x/ranks_1h.parquet (колонки «источник|W»), out/c_x/x0.md (сверка, доли флага по годам, согласие MAJ / BTC).
    bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_x0.py
"""
from __future__ import annotations

import os
import sys

import numpy as np
import pandas as pd

os.environ.setdefault("W", "/home/dev/trade")
os.environ.setdefault("IDX_OUT", "/home/dev/trade/runs/crypto_index/out")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
import gc_idx as C  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
OD = os.path.join(BASE, "out", "c_x")
WS = (24, 50, 100)
QS = (0.2, 0.3, 0.4, 0.5)
YEARS = [2022, 2023, 2024, 2025, 2026]
RANK_H = 365 * 24
MIN_H = 2000                                                      # ≈ 1000 баров 2h Crypto Index


def hourly_rank(c: pd.Series, w: int) -> pd.Series:
    """Ранг (доля) σ часовых лог-доходностей за w ч среди последних 365 дней (по часу t включительно)."""
    r = np.log(c / c.shift(1))
    sig = r.rolling(w, min_periods=w).std()
    return sig.rolling(RANK_H, min_periods=MIN_H).rank(pct=True)


def ci_f1_2h(level_1h: pd.Series, thr: float) -> pd.Series:
    """Флаг F1 Crypto Index на 2h (`idx_y2a_flat.flat_flags`, без изменений логики)."""
    g = level_1h.resample("2h", label="left", closed="left")
    c = g.last()
    r = np.log(c / c.shift(1))
    sig = r.rolling(25, min_periods=25).std()
    srank = sig.rolling(365 * 12, min_periods=1000).rank(pct=True)
    return (srank <= thr) & srank.notna()


def main() -> None:
    os.makedirs(OD, exist_ok=True)
    lv = C.load_levels()
    close = pd.read_parquet(f"{C.OUT}/panel_close.parquet").astype(float)
    src = {"MAJ": lv["MAJ_cap"].astype(float), "BTC": close["BTC"], "ETH": close["ETH"]}
    R = pd.DataFrame({f"{s}|{w}": hourly_rank(ser, w) for s, ser in src.items() for w in WS})
    R.index.name = "date"
    R.to_parquet(os.path.join(OD, "ranks_1h.parquet"))
    md = ["# X0 — флаги «мажоры во флэте» на часовой сетке: сверка с Crypto Index и доли", ""]
    # сверка с flags_2h.parquet
    ref = pd.read_parquet(f"{C.OUT}/y2/flags_2h.parquet")
    md += ["## Сверка с `runs/crypto_index/out/y2/flags_2h.parquet` (F1 на 2h)", "", "| флаг | баров сравнено | совпало | доля | флаг у нас / у CI |", "|---|---:|---:|---:|---|"]
    ok_all = True
    for s, col_b, thr in (("MAJ", "MAJ|F1|base", 0.3), ("MAJ", "MAJ|F1|nb", 0.5), ("BTC", "BTC|F1|base", 0.3), ("BTC", "BTC|F1|nb", 0.5)):
        mine = ci_f1_2h(src[s], thr)
        j = pd.concat([mine.rename("a"), ref[col_b].rename("b")], axis=1, join="inner").fillna(False).astype(bool)
        share = float((j["a"] == j["b"]).mean())
        ok_all &= share >= 0.999
        md.append(f"| {col_b} | {len(j)} | {int((j['a'] == j['b']).sum())} | {100 * share:.3f} % | {100 * j['a'].mean():.1f} / {100 * j['b'].mean():.1f} % |")
    md += ["", f"**Сверка: {'OK (≥ 99.9 %)' if ok_all else 'РАСХОЖДЕНИЕ'}**", ""]
    # доли флага по годам (часовая сетка)
    md += ["## Доля часов с флагом (ранг ≤ q) по годам", "", "| источник · W | q | " + " | ".join(str(y) for y in YEARS) + " |", "|---|---:|" + "---:|" * len(YEARS)]
    yrs = R.index.year
    for col in R.columns:
        for q in QS:
            f = (R[col] <= q) & R[col].notna()
            md.append(f"| {col} | {q} | " + " | ".join(f"{100 * f[yrs == y].mean():.1f} %" for y in YEARS) + " |")
    # согласие MAJ / BTC / ETH
    md += ["", "## Согласие источников (доля часов, где флаги совпадают; q 0.3)", ""]
    for w in WS:
        fm = (R[f"MAJ|{w}"] <= 0.3) & R[f"MAJ|{w}"].notna()
        fb = (R[f"BTC|{w}"] <= 0.3) & R[f"BTC|{w}"].notna()
        fe = (R[f"ETH|{w}"] <= 0.3) & R[f"ETH|{w}"].notna()
        md.append(f"- W {w}: MAJ = BTC {100 * (fm == fb).mean():.1f} %, MAJ = ETH {100 * (fm == fe).mean():.1f} %; ρ рангов MAJ / BTC {R[f'MAJ|{w}'].corr(R[f'BTC|{w}']):.3f}")
    open(os.path.join(OD, "x0.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md[:12]), flush=True)
    print(f"готово: сверка {'OK' if ok_all else 'РАСХОЖДЕНИЕ'} → {OD}", flush=True)


if __name__ == "__main__":
    main()
