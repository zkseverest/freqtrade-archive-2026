#!/usr/bin/env python3
"""
Extrema_Swing цикл 3 — сводка по оси ТФ входа (решение пользователя 23.10): таблицы «сетап × ТФ × год».

  A. z0: ход 48 ч нетто (ATR) по годам и лет гейта (ход > 0 и > p95 (б), лучший из горизонтов 24 / 48 / 96 ч) — по каждому варианту и ТФ;
     доля издержек круга в среднем |ходе 48 ч| брутто.
  B. Z1 в деньгах: 14 узлов набора z1tf на каждом ТФ (2h — те же узлы из z1a / z1o): PF по годам · 2026, USDT / год, DD K2′, доход на капитал × 3, класс.

    python3 analytics/runs/extrema/z_tf_table.py --root runs/extrema/z --out runs/extrema/z/tf_summary.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import z_stand as zs  # noqa: E402
from analytics.runs.extrema.z_events import HORIZON_H, IS_YEARS, YEARS, Z0_SETVARS  # noqa: E402

TFS = ("15m", "30m", "1h", "2h")
FEE_RT_USDT = 2 * 0.0006 * 300.0       # комиссия круга на номинал 300 (стенд: FEE на вход и выход), USDT на сделку


def _f(x: float, d: int = 2, sign: bool = True) -> str:
    if x is None or not np.isfinite(x):
        return "—"
    return f"{x:+.{d}f}" if sign else f"{x:.{d}f}"


def z0_dir(root: Path, tf: str) -> Path:
    return root / ("z0" if tf == "2h" else f"z0_{tf}")


def z0_table(root: Path) -> List[str]:
    md = ["## A. z0 — события без денег: ход 48 ч нетто (ATR) по годам 2022 / 2023 / 2024 / 2025 · 2026; N IS; лет гейта (лучший горизонт); доля издержек в |ходе 48 ч|\n",
          "| сетап · вариант | ТФ | ход 48 ч по годам · 2026 | N IS | лет гейта 24 / 48 / 96 ч | издержки, % хода |", "|---|---|---|---|---|---|"]
    data: Dict = {}
    for tf in TFS:
        d = z0_dir(root, tf)
        if not (d / "events.csv").exists():
            continue
        ev = pd.read_csv(d / "events.csv")
        ev["n48"] = ev["f48"] - ev["cost"]
        vd = json.loads((d / "verdict_z0.json").read_text(encoding="utf-8")) if (d / "verdict_z0.json").exists() else {}
        data[tf] = (ev, vd)
    for s, v in Z0_SETVARS:
        for tf in TFS:
            if tf not in data:
                continue
            ev, vd = data[tf]
            lab = f"{s}|{v}|{tf}"
            g = ev[ev["var"] == lab]
            if g.empty:
                continue
            ys = " / ".join(_f(g.loc[g["year"] == y, "n48"].mean()) if (g["year"] == y).any() else "—" for y in IS_YEARS)
            y26 = _f(g.loc[g["year"] == 2026, "n48"].mean()) if (g["year"] == 2026).any() else "—"
            gi = g[g["year"].isin(IS_YEARS)]
            share = gi["cost"].mean() / gi["f48"].abs().mean() if len(gi) and gi["f48"].abs().mean() > 0 else float("nan")
            vv = vd.get(lab, {})
            gates = " / ".join(str(vv.get(str(H), "—")) for H in HORIZON_H)
            md.append(f"| {s} · {v} | {tf} | {ys} · {y26} | {len(gi)} | {gates}{' ✅' if vv.get('gate') else ''} | {100 * share:.1f} % |")
    md.append("")
    return md


def z1_nodes(tf: str) -> List[str]:
    ids = []
    for M in zs.Z1_MS:
        for v in ("", ",rt:any", ",rt:fake"):
            ids.append(zs.node_id("Z1", f"M:{M}{v}", tf=tf))
    for M in ("e200_4h", "e50_4h"):
        ids.append(zs.node_id("Z1", f"M:{M},rg:off,rt:fake", tf=tf))
    return ids


def z1_table(root: Path) -> List[str]:
    res: Dict = {}
    for f in ("z1/nodes_z1.json", "z1/nodes_z1b.json", "z1tf_1h/nodes_z1tf.json", "z1tf_30m/nodes_z1tf.json", "z1tf_15m/nodes_z1tf.json"):
        p = root / f
        if p.exists():
            res.update(json.loads(p.read_text(encoding="utf-8")))
    md = ["## B. Z1 в деньгах по ТФ входа (шорт, стоп структурный, тейк 2R, барьер 240 ч; 36 пар, 100 × 3; PF 2022 / 2023 / 2024 / 2025 · 2026)\n",
          "Издержки ≈ 0.06 % × 2 стороны × номинал 300 = 0.36 USDT на сделку × N IS / 4 года; «до издержек» = USDT / год + издержки.\n",
          "| средняя · тип ретеста · режим | ТФ | N 22/23/24/25 | PF по годам · 2026 | USDT / год | издержки ≈ / год · до издержек | Σ 2026 | DD K2′ | доход / кап × 3 | пар Σ > 0 | класс |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, base in enumerate(z1_nodes("2h")):
        for tf in TFS:
            nid = base.replace("|tf=2h|", f"|tf={tf}|")
            m = res.get(nid)
            d = zs.parse_node(nid)
            p = dict(x.split(":") for x in d["v"].split(",")) if d["v"] != "ref" else {}
            name = f"{p.get('M', 'e50d')} · {p.get('rt', 'first')} · {'off' if p.get('rg') == 'off' else 'крест'}"
            if not m:
                continue
            if m.get("cls") == "empty":
                md.append(f"| {name} | {tf} | 0 | — | — | — | — | — | — | — | empty |")
                continue
            Y = m["years"]
            ns = "/".join(str(Y[str(y)]["n"]) for y in IS_YEARS)
            ps = " / ".join(_f(Y[str(y)]["pf"], sign=False) for y in IS_YEARS) + f" · {_f(Y['2026']['pf'], sign=False)}"
            pp = m.get("pairs_pos_is", [0, 0])
            fee = FEE_RT_USDT * m["is_n"] / len(IS_YEARS)
            md.append(f"| {name} | {tf} | {ns} | {ps} | {m['usdt_per_year']:+.0f} | {fee:.0f} · {m['usdt_per_year'] + fee:+.0f} | "
                      f"{Y['2026']['sum']:+.0f} | {m['dd_k2_is']:.0f} | {100 * m['ret_cap3']:+.1f} % | {pp[0]}/{pp[1]} | {m['cls']} |")
    md.append("")
    return md


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    root = Path(a.root)
    md = ["# Extrema цикл 3 — сетапы Z1–Z7 по ТФ входа 15m / 30m / 1h / 2h (решение пользователя 23.10)\n",
          "Средние Z1 — дневные / 4h, RSI Z2 — 4h, старшие ТФ — из 2h-ряда пары (прогрев с 2020); окна в барах — бары ТФ входа, в днях — дни; горизонты, барьеры и "
          "зазор событий — в часах; издержки 0.06 % / сторона.\n"]
    md += z0_table(root) + z1_table(root)
    Path(a.out).write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
