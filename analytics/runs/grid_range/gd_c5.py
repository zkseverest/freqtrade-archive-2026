"""
Grid 1h / 2h / 4h, часть 6, d·c5 (решение пользователя 27.10 ≈ 13:10 UTC): проверки группы Feature Lab `grid_area` (сдвиг POC и метрики области).
  (1) паритет стенд ↔ лаборатория (#43): метрики `p4_table` стенда `gd_stand.py` (poc_drift со знаком и |…|, va_w, vol_conc, vol_slope, vol_edge) на узлах опор против колонок
      группы (через `build_all_groups`) — ETH / DOGE / SUI × пресеты f1a / gw8 (1h), k1 (2h), b4h (4h; узлы F4б-обе и GW8-обе + H), |Δ| ≤ 1e-9, совпадение NaN;
  (2) заглядывание: группа на свечах, обрезанных на 2024-06-01, против полных — значения баров раньше даты совпадают;
  (3) заполненность по годам и описательные квантили (q10 / q50 / q90, 2022–2025) на ETH.
Выход: out/d_c/c5.md. Запуск (ВПС2): bash runs/grid_1h4h_p6/run_ix.sh analytics/runs/grid_range/gd_c5.py
"""
from __future__ import annotations

import json
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
from analytics.runs.grid_range import gd_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
UD = "/home/dev/trade/user-data-ai"
PAIRS = ("ETH", "DOGE", "SUI")
CASES = (("f1a", "1h", "c_14", 0), ("gw8", "1h", "c_14", 2), ("k1", "2h", "h_1_2", 0), ("b4h", "4h", "s_1b", 0), ("b4h", "4h", "c_16", 0))
METRICS = ("poc_drift", "poc_drift_abs", "va_w", "vol_conc", "vol_slope", "vol_edge")
CUT = "2024-06-01"


def maxdiff(a: pd.Series, b: pd.Series) -> float:
    j = pd.concat([a.rename("a"), b.rename("b")], axis=1, join="inner")
    na, nb = j["a"].isna(), j["b"].isna()
    if (na != nb).any():
        return float("inf")
    d = (j["a"] - j["b"]).abs()[~na]
    return float(d.max()) if len(d) else 0.0


def main() -> None:
    from feature_lab.core.pipeline import build_all_groups
    from target_lab.core.data import load_feather
    L: List[str] = ["# d·c5 — группа Feature Lab grid_area: паритет со стендом, заглядывание, описание", "",
                    "## (1) Паритет стенд (`gd_stand.p4_table`) ↔ лаборатория (`features/grid_area`)", "",
                    "| пара | пресет · ТФ · узел | " + " | ".join(METRICS) + " | вердикт |", "|---|---|" + "---:|" * len(METRICS) + "---|"]
    ok_all = True
    cache = {}
    for pair in PAIRS:
        for preset, tf, tag, k in CASES:
            nd = gs.norm_node(json.load(open(os.path.join(BASE, f"nodes_{tag}.json")))[k])
            ctx = gs.build_ctx(pair, tf, [2022, 2023, 2024, 2025, 2026])
            ctx["out_dir"] = os.path.join(BASE, "out")
            ind = gs.indicators_for(ctx, nd)
            T = gs.p4_table(ctx, nd, ind)
            ref = {"poc_drift": T["poc_drift"], "poc_drift_abs": np.abs(T["poc_drift"]), "va_w": T["va_w"], "vol_conc": T["vol_conc"],
                   "vol_slope": T["vol_slope"], "vol_edge": T["vol_edge"]}
            key = (pair, tf)
            if key not in cache:
                df = load_feather(UD, "binance", f"{pair}/USDT:USDT", tf, "futures")
                raw, _ = build_all_groups(df, ["grid_area"])
                cache[key] = (df, raw)
            df, raw = cache[key]
            dates = pd.DatetimeIndex(ctx["dates"])
            md = []
            for m in METRICS:
                lab = raw[f"grid_area__ga_{preset}_{m}"]
                st = pd.Series(np.asarray(ref[m], dtype=float), index=dates)
                md.append(maxdiff(lab, st))
            ok = all(x <= 1e-9 for x in md)
            ok_all &= ok
            L.append(f"| {pair} | {preset} · {tf} · {tag}:{k} | " + " | ".join(f"{x:.1e}" for x in md) + f" | {'PARITY_OK' if ok else 'DIFF'} |")
    L += ["", f"**Итог паритета: {'OK' if ok_all else 'РАСХОЖДЕНИЕ'}**", "", f"## (2) Заглядывание: свечи до {CUT} против полных", "",
          "| пара | ТФ | колонок | отличаются на барах < даты | вердикт |", "|---|---|---:|---:|---|"]
    D = pd.Timestamp(CUT, tz="UTC")
    for pair in PAIRS:
        for tf in ("1h", "2h", "4h"):
            df, raw = cache[(pair, tf)]
            cut_raw, _ = build_all_groups(df[df.index < D], ["grid_area"])
            bad = [c for c in cut_raw.columns if not (maxdiff(raw[c][raw.index < D], cut_raw[c]) <= 1e-12)]
            L.append(f"| {pair} | {tf} | {cut_raw.shape[1]} | {len(bad)} | {'NO_LOOKAHEAD' if not bad else 'LOOKAHEAD: ' + ', '.join(bad[:6])} |")
    L += ["", "## (3) Описание (ETH, 2022–2025): заполненность и квантили", "", "| колонка | заполн. 2022 / 23 / 24 / 25 | q10 / q50 / q90 |", "|---|---|---|"]
    for tf in ("1h", "2h", "4h"):
        df, raw = cache[("ETH", tf)]
        yrs = raw.index.year
        for c in raw.columns:
            x = raw[c][(yrs >= 2022) & (yrs <= 2025)]
            q = x.quantile([0.1, 0.5, 0.9])
            L.append(f"| {c.split('__')[1]} | " + " / ".join(f"{100 * raw[c][yrs == y].notna().mean():.0f} %" for y in (2022, 2023, 2024, 2025))
                     + f" | {q.iloc[0]:.3g} / {q.iloc[1]:.3g} / {q.iloc[2]:.3g} |")
    os.makedirs(os.path.join(BASE, "out", "d_c"), exist_ok=True)
    open(os.path.join(BASE, "out", "d_c", "c5.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    main()
