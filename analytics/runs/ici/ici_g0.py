#!/usr/bin/env python3
"""
ICI цикл 2 — компактная сводка ступени 0 для сигнала g0 (бриф ICI_v2_2026-10.md §2): гейт §2 журнала для S9–S14
(ход нетто > 0 и > p95 плацебо (б) в ≥ 3 годах из 4 IS на 24 ч или 48 ч) и таблица «вариант × сторона × режим × год»
(N · ход 48 ч нетто · p95 (б) · p95 (а)) + пул IS против плацебо (информация). Читает events.csv / placebo.csv ступени 0.

    python3 analytics/runs/ici/ici_g0.py --outs runs/ici/out2,runs/ici/out2_e2050 --md runs/ici/out2/g0.md
"""
from __future__ import annotations

import argparse
import pickle
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

IS_YEARS = (2022, 2023, 2024, 2025)
GATED = ("S9_", "S10_", "S11_", "S12_", "S13_", "S14_")


def _f(x: float) -> str:
    return "—" if x is None or not np.isfinite(x) else f"{x:+.2f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--outs", required=True)
    ap.add_argument("--md", required=True)
    a = ap.parse_args()
    evs, plcs, draws = [], [], {}
    for o in a.outs.split(","):
        evs.append(pd.read_csv(Path(o) / "events.csv"))
        plcs.append(pd.read_csv(Path(o) / "placebo.csv"))
        with open(Path(o) / "draws.pkl", "rb") as f:
            draws.update(pickle.load(f))
    ev = pd.concat(evs, ignore_index=True)
    plc = pd.concat(plcs, ignore_index=True).set_index(["side", "regime", "setup", "year", "kind", "h"])
    for h in (12, 24):
        ev[f"net{h}"] = ev[f"fwd{h}"] - ev["cost"]
    years = sorted(ev["year"].unique())
    md: List[str] = ["# ICI цикл 2 — ступень 0 (S9–S16): сводка g0\n",
                     "Ход — ATR14 бара триггера, нетто издержек 0.12 %, от open следующего бара; ячейка: N · ход 48 ч · p95 (б) · p95 (а); "
                     "**жирный** — ход > 0 и > p95 (б). Гейт §2 (только S9–S14): ≥ 3 года из 4 IS на 24 ч или 48 ч.\n"]
    # A. гейт S9–S14
    md.append("## A. Гейт ступени 0 для S9–S14 (лет из 4 IS: 24 ч / 48 ч)\n")
    md.append("| вариант | сторона | режим | 24 ч | 48 ч | гейт |\n|---|---|---|---|---|---|")
    gate_rows: List[Dict] = []
    for (side, reg, name), g in ev.groupby(["side", "regime", "setup"]):
        passed = {}
        for h in (12, 24):
            k = 0
            for y in IS_YEARS:
                gy = g[g["year"] == y]
                if gy.empty:
                    continue
                m = gy[f"net{h}"].mean()
                try:
                    pb = plc.loc[(side, reg, name, y, "b", h), "p95"]
                except KeyError:
                    pb = np.nan
                if m > 0 and np.isfinite(pb) and m > pb:
                    k += 1
            passed[h] = k
        gate_rows.append({"side": side, "regime": reg, "setup": name, "p24": passed[12], "p48": passed[24]})
    gr = pd.DataFrame(gate_rows)
    for _, r in gr[gr["setup"].str.startswith(GATED)].sort_values(["setup", "side", "regime"]).iterrows():
        ok = max(r["p24"], r["p48"]) >= 3
        md.append(f"| {r['setup']} | {r['side']} | {r['regime']} | {r['p24']} | {r['p48']} | {'✅' if ok else '✗'} |")
    md.append("")
    # B. таблица по годам (48 ч)
    md.append("## B. Вариант × сторона × режим × год (48 ч; пул IS — N · ход · p50 (б) / p95 (б) · p95 (а), ▲ — выше p95)\n")
    md.append("| вариант | сторона · режим | " + " | ".join(str(y) for y in years) + " | пул IS |")
    md.append("|---|---|" + "---|" * (len(years) + 1))
    for (name, side, reg), g in ev.groupby(["setup", "side", "regime"]):
        cells = []
        for y in years:
            gy = g[g["year"] == y]
            if gy.empty:
                cells.append("—")
                continue
            m = gy["net24"].mean()
            try:
                pb = plc.loc[(side, reg, name, y, "b", 24), "p95"]
                pa = plc.loc[(side, reg, name, y, "a", 24), "p95"]
            except KeyError:
                pb = pa = np.nan
            mk = "**" if (m > 0 and np.isfinite(pb) and m > pb) else ""
            cells.append(f"{len(gy)} · {mk}{_f(m)}{mk} · {_f(pb)} · {_f(pa)}")
        gi = g[g["year"].isin(IS_YEARS)]
        pool = "—"
        if len(gi):
            m = gi["net24"].mean()
            vb, va = np.zeros(1), np.zeros(1)
            sb, nb, sa, na = 0.0, 0, 0.0, 0
            accb = [draws.get((side, reg, name, y, "b")) for y in IS_YEARS]
            acca = [draws.get((side, reg, name, y, "a")) for y in IS_YEARS]
            accb, acca = [d for d in accb if d], [d for d in acca if d]
            if accb and acca:
                vb = sum(d["fwd24"] - d["cost"] for d in accb) / sum(d["n"] for d in accb)
                va = sum(d["fwd24"] - d["cost"] for d in acca) / sum(d["n"] for d in acca)
                p50b, p95b, p95a = np.quantile(vb, 0.5), np.quantile(vb, 0.95), np.quantile(va, 0.95)
                mark = ("▲" if m > p95b else "") + ("▲" if m > p95a else "")
                pool = f"{len(gi)} · {_f(m)}{mark} · {_f(p50b)} / {_f(p95b)} · {_f(p95a)}"
        md.append(f"| {name} | {side} · {reg} | " + " | ".join(cells) + f" | {pool} |")
    md.append("")
    Path(a.md).write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md[:3 + len(gr[gr['setup'].str.startswith(GATED)]) + 4]))


if __name__ == "__main__":
    main()
