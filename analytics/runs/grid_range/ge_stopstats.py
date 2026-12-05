"""
Grid 1h, часть 7, S1 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.1): статистика стопов опор по сторонам — по сделкам цепочки стенда (IS 2022–2025, стейк 100 × 3, без лимита):
доля стопов, время до стопа p50 / p80 / p90 (ч), MAE незастопившихся p80 / p90 (ATR сигнального бара), время до выхода по цели p50 / p80, доля барьера; причины выхода.
Горизонты меток H = {p50, p80 времени до стопа, барьер} — по сторонам (`feedback_label_horizon_from_trade_stats`: горизонт MAE — p80).
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_stopstats.py --spec e_0a:0:F1а-фин e_0a:1:GW8-фин --out analytics/runs/grid_range/out/e_1/stopstats.md
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
IS = (2022, 2023, 2024, 2025)


def q(x: pd.Series, p: float) -> float:
    return float(np.nanpercentile(x, p)) if len(x) else float("nan")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", nargs="+", required=True, help="тег:узел:имя")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    lines: List[str] = ["# S1 — статистика стопов опор по сторонам (IS 2022–2025, сделки цепочки стенда, плечо 3, без лимита)", "",
                        "| опора | сторона | N | стопов % | время до стопа p50 / p80 / p90, ч | MAE незастопившихся p80 / p90, ATR | MAE стопов p50, ATR | выход по цели N · p50 / p80, ч | барьер % | причины |",
                        "|---|---|---:|---:|---|---|---:|---|---:|---|"]
    hz: Dict[str, Dict] = {}
    for sp in a.spec:
        tag, node, name = sp.split(":", 2)
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(node)) & t["year"].isin(IS)]
        for side, sn in ((1, "лонг"), (-1, "шорт"), (0, "обе")):
            s = t if side == 0 else t[t["side"] == side]
            st = s[s["reason"] == "stop"]
            ns = s[s["reason"] != "stop"]
            tgt = s[s["reason"].isin(["mean", "tp", "base", "tgt", "far"])]
            hb = s[s["reason"].isin(["hb", "bar", "barrier", "time"])]
            rc = s["reason"].value_counts()
            p50, p80, p90 = q(st["dur_h"], 50), q(st["dur_h"], 80), q(st["dur_h"], 90)
            m80, m90 = q(ns["mae_atr"], 80), q(ns["mae_atr"], 90)
            lines.append(f"| {name} | {sn} | {len(s)} | {100 * len(st) / max(len(s), 1):.1f} | {p50:.0f} / {p80:.0f} / {p90:.0f} | {m80:.2f} / {m90:.2f} | "
                         f"{q(st['mae_atr'], 50):.2f} | {len(tgt)} · {q(tgt['dur_h'], 50):.0f} / {q(tgt['dur_h'], 80):.0f} | {100 * len(hb) / max(len(s), 1):.1f} | "
                         + ", ".join(f"{k} {v}" for k, v in rc.items()) + " |")
            hz[f"{name}|{sn}"] = {"n": int(len(s)), "stops": int(len(st)), "tts_p50": p50, "tts_p80": p80, "tts_p90": p90, "mae_ns_p80": m80, "mae_ns_p90": m90,
                                  "tgt_p50": q(tgt["dur_h"], 50), "tgt_p80": q(tgt["dur_h"], 80)}
    lines += ["", "Горизонты меток (ч): H = {p50, p80 времени до стопа, барьер 96}; пороги MAE {1.5, 2.0, 2.5 ATR; якорь = стоп 3.5} (бриф §2.1 S1).", ""]
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w").write("\n".join(lines) + "\n")
    json.dump(hz, open(a.out.replace(".md", ".json"), "w"), ensure_ascii=False, indent=1)
    print("\n".join(lines))
    print("STOPSTATS_OK")


if __name__ == "__main__":
    main()
