#!/usr/bin/env python3
"""
ICI ступень 0 — дополнительный (НЕ пре-регистрированный) взгляд: пул IS 2022–2025 целиком против плацебо (а) / (б)
по розыгрышам `draws.pkl`: p05 / p50 / p95 пулового среднего хода нетто; ▲ — реальный ход выше p95, ▼ — ниже p05
(«хуже случайного» — повод искать дефект). Печатает таблицы по сторонам и режимам, пишет pooled_is_vs_placebo.csv.
"""
from __future__ import annotations

import argparse
import pickle
from pathlib import Path

import numpy as np
import pandas as pd

IS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    acc = pickle.load(open(out / "draws.pkl", "rb"))
    ev = pd.read_csv(out / "events.csv")
    ev["net24"] = ev["fwd24"] - ev["cost"]
    ev["net12"] = ev["fwd12"] - ev["cost"]
    rows = []
    for (side, reg, name), g in ev[ev["year"].isin(IS)].groupby(["side", "regime", "setup"]):
        r = {"side": side, "regime": reg, "setup": name, "N": len(g), "m24": g["net24"].mean(), "m12": g["net12"].mean(),
             "wr24": (g["net24"] > 0).mean()}
        for kind in ("a", "b"):
            for h in (12, 24):
                fs, cs, n = np.zeros(200), np.zeros(200), 0
                for y in IS:
                    d = acc.get((side, reg, name, y, kind))
                    if d is None:
                        continue
                    fs += d[f"fwd{h}"]
                    cs += d["cost"]
                    n += d["n"]
                if n == 0:
                    r[f"{kind}{h}_p05"] = r[f"{kind}{h}_p50"] = r[f"{kind}{h}_p95"] = np.nan
                    continue
                net = (fs - cs) / n
                r[f"{kind}{h}_p05"], r[f"{kind}{h}_p50"], r[f"{kind}{h}_p95"] = np.quantile(net, [0.05, 0.5, 0.95])
        rows.append(r)
    t = pd.DataFrame(rows)
    for kind in ("a", "b"):
        for h in (12, 24):
            t[f"vs_{kind}{h}"] = np.where(t[f"m{h}"] > t[f"{kind}{h}_p95"], "▲", np.where(t[f"m{h}"] < t[f"{kind}{h}_p05"], "▼", ""))
    pd.set_option("display.width", 250)
    cols = ["setup", "N", "m24", "b24_p05", "b24_p50", "b24_p95", "vs_b24", "a24_p50", "a24_p95", "vs_a24", "m12", "b12_p95", "vs_b12", "wr24"]
    for reg in sorted(t["regime"].unique()):
        for side in ("short", "long"):
            x = t[(t["side"] == side) & (t["regime"] == reg)].sort_values("m24", ascending=False)
            print(f"\n=== {side} · {reg} · IS 2022–2025 пул: ход 48 ч нетто против плацебо (б) и (а); ▲ > p95, ▼ < p05 ===")
            print(x[cols].round(3).to_string(index=False))
    t.to_csv(out / "pooled_is_vs_placebo.csv", index=False)


if __name__ == "__main__":
    main()
