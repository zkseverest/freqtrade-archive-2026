#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs (24.09.2026), фаза 1 — таблица базы без ML и выбор двух каркасов пары (бриф §4, журнал §4 фаза 1).

Читает zip батча `backtest_results/m2h/m2h/<cfg>_<год>.zip` и на КАЖДЫЙ конфиг считает по годам 2022–2026: Σ USDT, PF, N,
доход на вложенный капитал (100 · Σ / Σ стейков), просадку закрытых сделок в средних стейках; по IS 2022–2025 — Σ, PF
совокупный (Σ прибылей / Σ убытков), PF минимальный по годам, N в год, доход на капитал, просадку.

Правило выбора (пре-регистрация, бриф §4): «чемпион» = чемпион v2b пары (якорь `pp1_<pair>_<тег чемпиона>`);
«быстрый» = максимум сделок в год (среднее по IS) среди конфигов с PF IS совокупным ≥ 1.0 без выходов-раннеров
(каркас = крест/стоп/тейк/барьер); при равенстве N — больший Σ IS; если быстрый = чемпион — у пары один каркас.
Выход: `analytics/runs/m2h/pairs/p1/pp1_table.csv` (все конфиги) и `pp1_frames.csv` (выбор), печать компактно по парам.
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS = (2022, 2023, 2024, 2025)
YEARS = IS + (2026,)


def trades(z: Path) -> pd.DataFrame:
    with zipfile.ZipFile(z) as zz:
        name = [n for n in zz.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(zz.read(name))
    rows = []
    for st in data["strategy"].values():
        for t in st["trades"]:
            rows.append({"open": t["open_date"], "close": t["close_date"], "profit": float(t["profit_abs"]),
                         "stake": float(t["stake_amount"]), "short": bool(t["is_short"])})
    return pd.DataFrame(rows)


def dd_stakes(tr: pd.DataFrame) -> float:
    """Макс. просадка кумулятивного PnL закрытых сделок, в средних стейках."""
    if tr.empty:
        return 0.0
    eq = tr.sort_values("close")["profit"].cumsum().to_numpy()
    dd = np.max(np.maximum.accumulate(np.r_[0.0, eq])[1:] - eq)
    return float(dd / tr["stake"].mean())


def pf(p: pd.Series) -> float:
    gl = -p[p < 0].sum()
    return float(p[p > 0].sum() / gl) if gl > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--prefix", default="pp1_")
    ap.add_argument("--frames", default="/freqtrade/analytics/runs/m2h/pairs/frames.json")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/pairs/p1")
    ap.add_argument("--write-frames", action="store_true")
    a = ap.parse_args()
    zd, out = Path(a.zips), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cfgs = sorted({re.sub(r"_(\d{4})\.zip$", "", z.name) for z in zd.glob(f"{a.prefix}*_20??.zip")})
    rows = []
    for cfg in cfgs:
        m = re.match(rf"{a.prefix}([a-z0-9]+)_(.+)$", cfg)
        pair, tag = m.group(1).upper(), m.group(2)
        row = {"pair": pair, "cfg": cfg, "tag": tag, "runner": bool(re.search(r"_(tc[\d.]+|th)$", tag))}
        allis = []
        for y in YEARS:
            z = zd / f"{cfg}_{y}.zip"
            if not z.exists():
                row[f"{y}"] = "—"
                continue
            tr = trades(z)
            s = tr["profit"].sum() if len(tr) else 0.0
            row[f"S{y}"], row[f"PF{y}"], row[f"N{y}"] = round(s, 1), round(pf(tr["profit"]), 2) if len(tr) else np.nan, len(tr)
            row[f"{y}"] = f"{s:+.0f}/{row[f'PF{y}']:.2f}/{len(tr)}"
            if y in IS:
                allis.append(tr)
        if len(allis) == 4:
            t = pd.concat(allis)
            row["S_IS"] = round(t["profit"].sum(), 1)
            row["PF_IS"] = round(pf(t["profit"]), 3)
            row["PF_min"] = min(row[f"PF{y}"] for y in IS)
            row["N_yr"] = round(len(t) / 4, 1)
            row["ret_cap_pct"] = round(100 * t["profit"].sum() / t["stake"].sum(), 2)
            row["DD_st"] = round(dd_stakes(t), 2)
        rows.append(row)
    T = pd.DataFrame(rows)
    T.to_csv(out / "pp1_table.csv", index=False)
    frames = json.loads(Path(a.frames).read_text())
    sel = []
    pd.set_option("display.width", 250)
    for pair, g in T.groupby("pair"):
        ch = frames[pair]["ch"]
        ch_tag = f"{ch['kind'][0]}{ch['short']}_{ch['long']}_s{ch['sl']:g}t{ch['tp']:g}_h{ch['mb']}"
        cand = g[(~g.runner) & (g.PF_IS >= 1.0)].sort_values(["N_yr", "S_IS"], ascending=False)
        fast = cand.iloc[0] if len(cand) else None
        chrow = g[g.tag == ch_tag].iloc[0]
        sel.append({"pair": pair, "champion": chrow.cfg, "ch_S_IS": chrow.S_IS, "ch_PF_IS": chrow.PF_IS, "ch_PF_min": chrow.PF_min,
                    "ch_N_yr": chrow.N_yr, "fast": None if fast is None else fast.cfg,
                    "fa_S_IS": None if fast is None else fast.S_IS, "fa_PF_IS": None if fast is None else fast.PF_IS,
                    "fa_PF_min": None if fast is None else fast.PF_min, "fa_N_yr": None if fast is None else fast.N_yr,
                    "same": fast is not None and fast.tag == ch_tag})
        if a.write_frames and fast is not None and fast.tag != ch_tag:
            mm = re.match(r"([esw])(\d+)_(\d+)_s([\d.]+)t([\d.]+)_h(\d+)$", fast.tag)
            k = {"e": "ema", "s": "sma", "w": "wma"}[mm.group(1)]
            frames[pair]["fa"] = {"kind": k, "short": int(mm.group(2)), "long": int(mm.group(3)), "sl": float(mm.group(4)),
                                  "tp": float(mm.group(5)), "mb": int(mm.group(6))}
        cols = ["tag", "S_IS", "PF_IS", "PF_min", "N_yr", "ret_cap_pct", "DD_st"] + [str(y) for y in YEARS]
        print(f"\n=== {pair}: {len(g)} конфигов (топ-12 по Σ IS) ===")
        print(g.sort_values("S_IS", ascending=False)[cols].head(12).to_string(index=False))
    S = pd.DataFrame(sel)
    S.to_csv(out / "pp1_frames.csv", index=False)
    print("\n=== выбор каркасов ===\n" + S.to_string(index=False))
    if a.write_frames:
        Path(a.frames).write_text(json.dumps(frames, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
