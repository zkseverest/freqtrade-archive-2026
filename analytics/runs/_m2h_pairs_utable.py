#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs §12.5 v4 — свод блока U «конвейер × пара × год» по zip (директор, 02.10.2026).

Шесть конвейеров на 7 парах (6 + ZEC): U1 K-ZEC-A, U1 K-HBAR-B (конструкция целиком, свои наборы признаков пары), U2 S1L1 / S1L2 / S2L1 / S2L2 (свой каркас
«чемпион» + фиксированные ML-схема и слои). Готовые ячейки: ZEC × K-ZEC-A = ZEC × S1L1 = `zcb_A_k4`; HBAR × K-HBAR-B = HBAR × S2L2 = `pp4b_hbar_B_c5`.
Контроли: база пары (`pp1_<пара>_<каркас ch>`, ZEC — `z1_zec_e520_s3_h36_zvt`) и для U1 — база той же конструкции без ML (`pu1b_*`, ZEC — `zbl_k4`,
HBAR — `pp5b_pp4b_hbar_B_c5`). Метрики считаются по сделкам zip одинаково для всех: годы Σ / PF / N; доход на капитал = 100 · Σ IS / Σ стейков;
экв. при плоском стейке 100 = доход % × сделок/год; PF ср по годам (IS); PF мин; DD USDT — максимальная просадка накопленного результата IS по датам закрытия.
«Пара приняла конвейер» (бриф §12.5): экв. ≥ 300 И PF ср ≥ 1.5 И 2026 ≥ 0 И выше базы пары по экв. и по PF мин (`--seeds` — по худшему из сидов 42 / 44 / 46, где есть).
Пул сделок принявших пар — N и PF по всем сделкам IS.
Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs): python _m2h_pairs_utable.py [--seeds] > runs/pu_table.md
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from _m2h_pairs_gen import base_name, load_frames

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
IS = (2022, 2023, 2024, 2025)
PAIRS = ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND", "ZEC")


def cells() -> dict[str, dict[str, str]]:
    lo = {p: p.lower() for p in PAIRS}
    pipes = {"U1 K-ZEC-A": {p: ("zcb_A_k4" if p == "ZEC" else f"pu1_{lo[p]}_kza") for p in PAIRS},
             "U1 K-HBAR-B": {p: ("pp4b_hbar_B_c5" if p == "HBAR" else f"pu1_{lo[p]}_khb") for p in PAIRS}}
    for s in ("s1", "s2"):
        for l in ("l1", "l2"):
            key = f"U2 {s.upper()}{l.upper()}"
            pipes[key] = {}
            for p in PAIRS:
                if (p, s, l) == ("ZEC", "s1", "l1"):
                    pipes[key][p] = "zcb_A_k4"
                elif (p, s, l) == ("HBAR", "s2", "l2"):
                    pipes[key][p] = "pp4b_hbar_B_c5"
                else:
                    pipes[key][p] = f"pu2_{lo[p]}_{s}{l}"
    return pipes


def base_pair(p: str) -> str:
    return "z1_zec_e520_s3_h36_zvt" if p == "ZEC" else base_name(p, load_frames()[p]["ch"])


def base_layers(pipe: str, p: str) -> str | None:
    if pipe == "U1 K-ZEC-A":
        return "zbl_k4" if p == "ZEC" else f"pu1b_{p.lower()}_kza"
    if pipe == "U1 K-HBAR-B":
        return "pp5b_pp4b_hbar_B_c5" if p == "HBAR" else f"pu1b_{p.lower()}_khb"
    return None


def trades(cfg: str, y: int) -> pd.DataFrame:
    z = ZDIR / f"{cfg}_{y}.zip"
    if not z.exists():
        return pd.DataFrame()
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["close_timestamp"], float(t["profit_abs"]), float(t.get("stake_amount") or np.nan)) for s in d["strategy"].values() for t in s["trades"]]
    return pd.DataFrame(rows, columns=["close", "p", "stake"])


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)


def metrics(cfg: str) -> dict | None:
    T = {y: trades(cfg, y) for y in IS + (2026,)}
    if all(T[y].empty for y in IS):
        return None
    yrs = {y: (T[y]["p"].sum() if len(T[y]) else 0.0, pf(T[y]["p"]) if len(T[y]) else np.nan, len(T[y])) for y in IS + (2026,)}
    tis = pd.concat([T[y] for y in IS if len(T[y])], ignore_index=True).sort_values("close")
    s, st, n = tis["p"].sum(), tis["stake"].sum(), len(tis)
    ret = 100 * s / st if st else np.nan
    eq = tis["p"].cumsum()
    dd = float((eq.cummax().clip(lower=0) - eq).max())
    pfs = [yrs[y][1] for y in IS if np.isfinite(yrs[y][1])]
    return {"cfg": cfg, "S": s, "ret": ret, "n_yr": n / 4, "eqv": ret * n / 4, "fact": s / 4, "avg": st / n if n else np.nan,
            "pf_avg": float(np.mean(pfs)) if pfs else np.nan, "pf_min": float(np.min(pfs)) if pfs else np.nan, "dd": dd,
            "s26": yrs[2026][0], "years": yrs, "pool": tis["p"]}


def fmt(m: dict | None, lab: str, ml: str) -> str:
    if m is None:
        return f"| {lab} | {ml} | нет zip | | | | | | | | | | | |"
    ys = " | ".join(f"{m['years'][y][0]:+.0f}/{m['years'][y][1]:.2f}/{m['years'][y][2]}" for y in IS)
    return (f"| {lab} | {ml} | {m['fact']:+.0f} ({m['avg']:.0f}) | {m['eqv']:+.0f} | {m['pf_avg']:.2f} | {m['pf_min']:.2f} | {m['n_yr']:.0f} | "
            f"{m['dd']:.0f} | {m['s26']:+.0f} | {ys} |")


def accepted(m: dict, b: dict) -> bool:
    return bool(m["eqv"] >= 300 and m["pf_avg"] >= 1.5 and m["s26"] >= 0 and m["eqv"] > b["eqv"] and m["pf_min"] > b["pf_min"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", action="store_true", help="критерий по худшему из сидов 42 / 44 / 46 (`<cfg>_s44`, `_s46`), где они есть")
    a = ap.parse_args()
    base = {p: metrics(base_pair(p)) for p in PAIRS}
    summary = []
    for pipe, cmap in cells().items():
        print(f"\n### {pipe}\n")
        print("| Пара · вариант | ML | USDT/год факт (ср. стейк) | Экв. стейк 100 | PF ср | PF мин | Сделок/год | DD USDT | 2026 Σ | 2022 | 2023 | 2024 | 2025 | Принял |")
        print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        acc, pool = [], []
        for p in PAIRS:
            c = cmap[p]
            m = metrics(c)
            ms = [m] + ([metrics(f"{c}_s44"), metrics(f"{c}_s46")] if a.seeds else [])
            ms = [x for x in ms if x is not None]
            ok = bool(ms) and base[p] is not None and all(accepted(x, base[p]) for x in ms)
            seeds_txt = f" (сидов {len(ms)})" if a.seeds else ""
            row = fmt(m, f"{p} · `{c}`", "да")
            print(row[:-1] + f" {'✓' if ok else '·'}{seeds_txt} |" if m is not None else row)
            bl = base_layers(pipe, p)
            if bl:
                print(fmt(metrics(bl), f"{p} · база той же конструкции `{bl}`", "нет").rstrip("|") + " |  |")
            print(fmt(base[p], f"{p} · база пары `{base_pair(p)}`", "нет").rstrip("|") + " |  |")
            if ok:
                acc.append(p)
                pool.append(m["pool"])
        pl = pd.concat(pool) if pool else pd.Series(dtype=float)
        summary.append((pipe, acc, len(pl), pf(pl) if len(pl) else np.nan))
    print("\n### Итог: доля пар, принявших конвейер (сид 42" + (" + сиды 44 / 46" if a.seeds else "") + ")\n")
    print("| Конвейер | Приняли | Пары | Пул сделок IS принявших: N / PF |")
    print("|---|---|---|---|")
    for pipe, acc, n, pfv in summary:
        print(f"| {pipe} | {len(acc)} / {len(PAIRS)} | {', '.join(acc) or '—'} | {n} / {pfv:.2f} |")


if __name__ == "__main__":
    main()
