#!/usr/bin/env python3
"""Трек ZEC, Б (решение пользователя 14.09.2026): плацебо СЛУЧАЙНОГО ОТСЕВА той же доли.

Вопрос: даёт ли ML-вето больше, чем случайное удаление того же числа сделок из контроля?
Для каждой ML-точки и каждого года: из сделок контроля (без EmV — база `z8_z1_zec_e520_s3_h36`,
с EmV — `z8_z3_zec_emvo4_none`) N_draws раз берётся случайное подмножество размера N_ml (число сделок
ML-точки в этом году), считаются Σ и PF. Ответ — перцентиль ML-значения в распределении розыгрышей
(p50 / p95 по Σ и по PF) и то же для Σ IS 2022–2025.

Оговорка (журнал 2h §21.3): плацебо по подмножеству сделок контроля не учитывает освобождение слота —
вето снимает крест, и в слот может войти другой крест, которого в контроле нет. Это плацебо
отвечает на вопрос «лучше ли случайного отсева», а не «где именно выигрыш».

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_placebo_drop.py --batch z8 [--batch z9] --draws 1000
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
CONTROL = {"n": "z8_z1_zec_e520_s3_h36", "e": "z8_z3_zec_emvo4_none"}
# 18.09.2026 (§29.7.2): у батча zvt свой контроль — та же конструкция без ML в том же батче
CONTROL_BY_BATCH = {"zvt": {"n": "z1_zec_e520_s3_h36_zvt"},
                    "zd": {"n": "z1_zec_e520_s3_h36_zvt"}}     # блок D (§29.10): та же база, zip из батча zvt


def trades(zdir: Path, cfg: str, year: int) -> np.ndarray:
    z = zdir / f"{cfg}_{year}.zip"
    if not z.exists():
        return np.array([])
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = list(d["strategy"].values())[0]["trades"]
    return np.array([float(x["profit_abs"]) for x in t])


def pf(v: np.ndarray) -> float:
    g, l = v[v > 0].sum(), -v[v < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else 0.0)


def cell_of(cfg: str, grid: pd.DataFrame | None) -> str:
    """Ячейка ML-точки: с EmV → контроль EmV-only, без → база."""
    if grid is not None and cfg in grid.index:
        return "n" if str(grid.loc[cfg].get("EmV", "—")) in ("—", "nan") else "e"
    return "e" if ("_e_" in cfg or "emvo4" in cfg or "_emv_" in cfg or "seed_e" in cfg or "train_e" in cfg or "pw50_e" in cfg) else "n"


def main() -> None:
    ap = argparse.ArgumentParser()
    # ⚠️ 18.09.2026: оркестратор пишет zip в `backtest_results/m2h/<подкаталог очереди>/` — для очередей
    # с префиксом `m2h/` это `backtest_results/m2h/m2h`. Прежний дефолт давал пустой результат
    # (все ML-точки пропускались) и падение `KeyError: 'перцентиль ml'` в конце.
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--reports", default="/freqtrade/analytics/runs/m2h/batch_reports")
    ap.add_argument("--grids", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--batch", action="append", required=True)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args()
    zdir = Path(a.zips)
    rng = np.random.default_rng(a.seed)
    rows = []
    for b in a.batch:
        control = CONTROL_BY_BATCH.get(b, CONTROL)
        ctrl = {c: {y: trades(zdir, cfg, y) for y in YEARS} for c, cfg in control.items()}
        rep = pd.read_csv(Path(a.reports) / f"{b}_report.csv").set_index("cfg")
        gp = Path(a.grids) / f"{b}_grid.csv"
        try:
            grid = pd.read_csv(gp).set_index("cfg") if gp.exists() else None
        except Exception:          # запятые в текстовых колонках сетки → эвристика по имени
            grid = None
        for cfg in rep.index:
            if cfg in control.values():
                continue
            if cfg.startswith("z9_emv_"):   # другой детектор/порог — контроль EmV-only o4 не подходит
                continue
            cell = cell_of(cfg, grid) if len(control) > 1 else next(iter(control))
            ml = {y: trades(zdir, cfg, y) for y in YEARS}
            if all(len(v) == 0 for v in ml.values()):
                continue
            # розыгрыши: для каждого года подмножество контроля размера N_ml
            sums = {y: np.zeros(a.draws) for y in YEARS}
            pfs = {y: np.zeros(a.draws) for y in YEARS}
            for y in YEARS:
                c, n = ctrl[cell][y], len(ml[y])
                if len(c) == 0 or n == 0 or n > len(c):
                    sums[y][:] = np.nan; pfs[y][:] = np.nan
                    continue
                for k in range(a.draws):
                    s = c[rng.choice(len(c), size=n, replace=False)]
                    sums[y][k], pfs[y][k] = s.sum(), pf(s)
            is_draw = np.nansum(np.vstack([sums[y] for y in IS]), axis=0)
            is_ml = sum(ml[y].sum() for y in IS)
            r = {"cfg": cfg, "ячейка": cell, "Σ IS ml": round(is_ml, 1),
                 "плацебо Σ IS p50": round(float(np.nanmedian(is_draw)), 1), "p95": round(float(np.nanpercentile(is_draw, 95)), 1),
                 "перцентиль ml": round(float((is_draw < is_ml).mean() * 100), 1)}
            for y in YEARS:
                if np.isnan(sums[y]).all():
                    r[f"{y}"] = "—"; continue
                mlv, mlp = ml[y].sum(), pf(ml[y])
                r[f"{y}"] = (f"Σ {mlv:+.0f} (pct {float((sums[y] < mlv).mean() * 100):.0f}) · "
                             f"PF {mlp:.2f} (pct {float((pfs[y] < mlp).mean() * 100):.0f}) · N {len(ml[y])}/{len(ctrl[cell][y])}")
            rows.append(r)
    df = pd.DataFrame(rows).sort_values("перцентиль ml", ascending=False)
    pd.set_option("display.width", 250); pd.set_option("display.max_colwidth", 60)
    print(df.to_string(index=False))
    out = Path(a.reports) / f"placebo_drop_{'_'.join(a.batch)}.csv"
    df.to_csv(out, index=False)
    print("CSV:", out)


if __name__ == "__main__":
    main()
