#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs (24.09.2026), фаза 0 — ранжирующая сила голов ВНЕ обучения (журнал §4, фаза 0) для НЕСКОЛЬКИХ голов
одного walk-forward прогона (ZEC-версия `_m2h_head_auc.py` берёт одну голову `&-sl` — не меняется).

Берёт сохранённые предсказания бэктеста FreqAI (`models/<identifier>/backtesting_predictions/*_prediction.feather`) и на барах
креста с do_predict = 1 по каждой голове `&-<h>` конфига считает (метки — кодом движка `MACrossFreqAI_2h`):
  • AUC «плохости» против исхода СДЕЛКИ «стоп раньше тейка» на горизонте тайм-барьера каркаса (`max_bars`) — одна мишень для всех
    голов и каркасов: для `sl` плохость = предсказание, для `mae`/`r`/`tp`/`mfe` = −предсказание (у них «выше — лучше»);
  • ρ Спирмена предсказания с СОБСТВЕННОЙ меткой головы на её горизонте (качество обучения);
  • ρ Спирмена «хорошести» (−плохость) с исходом сделки в R на горизонте `max_bars` (деньги в R).
По годам 2022–2026 и всего IS 2022–2025 (бутстрэп-CI95 для AUC IS). Строки дописываются в `--csv`.
Запуск (docker на VPS-2): как `_m2h_head_auc.py`, плюс `--csv /freqtrade/analytics/runs/m2h/pairs/p0/auc.csv --tag <каркас>`.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

IS = (2022, 2023, 2024, 2025)


def auc(score: np.ndarray, y: np.ndarray) -> float:
    pos, neg = y == 1, y == 0
    if pos.sum() == 0 or neg.sum() == 0:
        return float("nan")
    r = rankdata(score)
    return float((r[pos].sum() - pos.sum() * (pos.sum() + 1) / 2) / (pos.sum() * neg.sum()))


def boot_ci(score: np.ndarray, y: np.ndarray, n: int = 500, seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    v = [auc(score[i], y[i]) for i in (rng.integers(0, len(y), len(y)) for _ in range(n))]
    return float(np.nanpercentile(v, 2.5)), float(np.nanpercentile(v, 97.5))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--identifier", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--models", default="/freqtrade/models")
    ap.add_argument("--data-dir", default="/freqtrade/data/binance/futures")
    ap.add_argument("--strat-dir", default="/freqtrade/user_data/strategies_macross2h")
    ap.add_argument("--csv", default="")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    m, fq = cfg["macross"], cfg["freqai"]
    pair = cfg["exchange"]["pair_whitelist"][0]
    stem = pair.replace("/", "_").replace(":", "_")
    files = sorted(glob.glob(f"{a.models}/{a.identifier}/backtesting_predictions/*_prediction.feather"))
    if not files:
        print("нет предсказаний:", a.identifier)
        sys.exit(2)
    pred = pd.concat([pd.read_feather(f) for f in files]).drop_duplicates("date").sort_values("date")
    pred["date"] = pd.to_datetime(pred["date"], utc=True)
    df = pd.read_feather(Path(a.data_dir) / f"{stem}-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.sort_values("date").reset_index(drop=True)

    sys.path.insert(0, a.strat_dir)
    from MACrossFreqAI_2h import MACrossFreqAI_2h
    from signals._ma_cross_core import cross_dir
    obj = MACrossFreqAI_2h.__new__(MACrossFreqAI_2h)
    obj.config = {"macross": {k: m[k] for k in m if k in ("short", "long", "kind", "cost_frac", "label_bars", "max_bars", "head_bars")},
                  "freqai": {}}
    obj.sl_mult, obj.tp_mult = float(m["sl_mult"]), float(m["tp_mult"])
    obj.max_bars, obj.label_bars = int(m["max_bars"]), int(m.get("label_bars", 0))
    T = obj.max_bars
    trade = obj._build_heads(df, horizon=T)
    r_t = obj._outcome_r(df, T)
    s, l, k = obj._ma_params()
    cd = cross_dir(df, s, l, k).to_numpy(float)
    heads = list(fq["macross_heads"])
    own = {}
    for h in heads:
        H = obj._head_horizon(h)
        own[h] = (H, obj._outcome_r(df, H) if h == "r" else obj._build_heads(df, horizon=H)[h])
    ev = pd.DataFrame({"date": df["date"], "cross": cd != 0.0, "sl_t": trade["sl"], "R_t": r_t,
                       **{f"own_{h}": own[h][1] for h in heads}})
    d = ev[ev.cross].merge(pred[["date", "do_predict"] + [f"&-{h}" for h in heads]], on="date", how="inner")
    d = d[(d.do_predict > 0.5) & (d.date < df["date"].iloc[-1] - pd.Timedelta(hours=2 * (T + 1)))].copy()
    d["year"] = d.date.dt.year
    rows = []
    for h in heads:
        bad = d[f"&-{h}"].to_numpy(float) * (1.0 if h == "sl" else -1.0)
        d["_bad"] = bad
        for y, g in [(y, d[d.year == y]) for y in (2022, 2023, 2024, 2025, 2026)] + [("IS", d[d.year.isin(IS)])]:
            if len(g) < 10:
                continue
            b, yy = g["_bad"].to_numpy(float), g["sl_t"].to_numpy(int)
            lo, hi = boot_ci(b, yy) if y == "IS" else (np.nan, np.nan)
            rows.append({"cfg": a.identifier, "pair": pair.split("/")[0], "frame": a.tag, "head": h, "H": own[h][0],
                         "year": y, "N": len(g), "stop_share": round(float(yy.mean()), 3), "AUC_stop": round(auc(b, yy), 3),
                         "CI95": f"[{lo:.3f}; {hi:.3f}]" if y == "IS" else "",
                         "rho_own": round(float(spearmanr(g[f"&-{h}"], g[f"own_{h}"])[0]), 3),
                         "rho_R": round(float(spearmanr(-b, g["R_t"])[0]), 3)})
    R = pd.DataFrame(rows)
    pd.set_option("display.width", 200)
    print(f"=== {a.identifier} {pair} каркас {k[0]}{s}/{l} {obj.sl_mult:g}/{obj.tp_mult:g} hb{T}: крестов с предсказанием {len(d)} ===")
    print(R.drop(columns=["cfg", "pair", "frame"]).to_string(index=False))
    if a.csv:
        p = Path(a.csv)
        R.to_csv(p, mode="a", header=not p.exists(), index=False)


if __name__ == "__main__":
    main()
