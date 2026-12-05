#!/usr/bin/env python3
"""
Extrema_Swing — итерация 0: регрессия детекторов (бриф §4, стоп-правило 1).

(1) ZigZag: `extrema_core.pivots_zigzag(df, 2.0, "hl")` == `ici_core.build_context(df, +1)["zz"]` (2h и 4h);
    события S4a / S4b (лонг, режимы ema50_200 / off), построенные `ici_core.det_s4` на пивотах extrema_core, ==
    строкам `runs/ici/out/events.csv` цикла 1 (бары событий бит-в-бит).
(2) ext_O: метка, собранная из причинно подтверждённых экстремумов (`extrema_core.ext_label_from_confirmed`), ==
    `mr_labels.ext_smoothed(df, O)` бит-в-бит (O 6 / 12; 2h и 4h).
(3) Чередование пивотов (kind строго чередуется, conf возрастает) у всех детекторов `extrema_core.DETECTORS`.

Запуск (ВПС2, контейнер): python3 analytics/runs/extrema/ext_regress.py --data <dir> --events runs/ici/out/events.csv --out runs/extrema/regress
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import ici_core as ic  # noqa: E402
from analytics.signals import mr_labels  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema_Swing — регрессия детекторов")
    ap.add_argument("--data", required=True)
    ap.add_argument("--events", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", default="")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    ev = pd.read_csv(a.events, usecols=["pair", "side", "regime", "setup", "bar"])
    ev = ev[(ev["side"] == "long") & ev["setup"].isin(["S4a_hook_pivot", "S4b_hook_break"])]
    rows: List[Dict] = []
    t_all = time.time()
    for pair in pairs:
        r: Dict = {"pair": pair}
        for tf in ("2h", "4h"):
            df = load_pair(Path(a.data), pair, tf)
            ctx = ic.build_context(df, 1, tf)
            mine = xc.pivots_zigzag(df, 2.0, "hl")
            ref = ctx["zz"]
            r[f"zz_{tf}"] = bool(len(mine) == len(ref) and all(np.array_equal(mine[c].to_numpy(), ref[c].to_numpy()) for c in xc.PIV_COLS))
            r[f"zz_n_{tf}"] = int(len(mine))
            for O in (6, 12):
                lab = xc.ext_label_from_confirmed(df, O)
                refl = mr_labels.ext_smoothed(df, O).to_numpy(float)
                r[f"ext{O}_{tf}"] = bool(np.array_equal(lab, refl, equal_nan=True))
                d = np.abs(lab - refl)
                r[f"ext{O}_maxdiff_{tf}"] = float(np.nanmax(d)) if np.isfinite(d).any() else 0.0
            alt_ok = True
            for det in xc.DETECTORS:
                p = xc.pivots(df, det)
                k, c = p["kind"].to_numpy(), p["conf_idx"].to_numpy()
                if len(p) > 1 and (np.any(k[1:] == k[:-1]) or np.any(np.diff(c) <= 0)):
                    alt_ok = False
            r[f"alt_{tf}"] = alt_ok
            if tf != "2h":
                continue
            # S4a / S4b на пивотах extrema_core — против events.csv цикла 1
            ctx["zz"] = mine
            det = ic.det_s4(ctx)
            fw = ic.forward_all(ctx, (6, 12, 24))
            reg_tf = ic.project_daily(ic.daily_regime_states(df), df.index)
            years = df.index.year.to_numpy()
            in_years = (years >= 2022) & (years <= 2026)
            ok_all, n_cmp = True, 0
            for reg in ("ema50_200", "off"):
                reg_ok = reg_tf["ema50_200"].notna().to_numpy() if reg == "off" else (reg_tf[reg].to_numpy() == 1)
                allowed = reg_ok & fw["valid"] & in_years
                for name in ("S4a_hook_pivot", "S4b_hook_break"):
                    bars = ic.select_events(det[name][0], allowed)
                    refb = np.sort(ev[(ev["pair"] == pair) & (ev["regime"] == reg) & (ev["setup"] == name)]["bar"].to_numpy())
                    same = np.array_equal(np.sort(bars), refb)
                    ok_all &= same
                    n_cmp += len(refb)
                    if not same:
                        r[f"diff_{reg}_{name}"] = f"mine {len(bars)} ref {len(refb)}"
            r["s4_events_ok"] = bool(ok_all)
            r["s4_events_n"] = int(n_cmp)
        rows.append(r)
        print(f"{pair}: " + " ".join(f"{k}={v}" for k, v in r.items() if k != "pair"), flush=True)
    res = pd.DataFrame(rows)
    flags = [c for c in res.columns if c.startswith(("zz_2h", "zz_4h", "ext6_2h", "ext6_4h", "ext12_2h", "ext12_4h", "alt_", "s4_events_ok"))
             and not c.startswith(("zz_n", "ext6_maxdiff", "ext12_maxdiff"))]
    ok = bool(res[flags].all().all())
    res.to_csv(out / "regress.csv", index=False)
    summ = {"ok": ok, "pairs": len(res), "flags": {c: int(res[c].sum()) for c in flags},
            "s4_events_compared": int(res["s4_events_n"].sum()), "sec": round(time.time() - t_all, 1)}
    (out / "regress.json").write_text(json.dumps(summ, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summ, ensure_ascii=False))
    print("REGRESSION " + ("OK" if ok else "FAIL"), flush=True)


if __name__ == "__main__":
    main()
