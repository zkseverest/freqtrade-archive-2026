"""
Grid 1h / 4h, часть 5, блок H → freqtrade: паритет признаков правила шорта (vhf28, htf_age) «кэш Feature Lab ↔ стенд ↔ движок» на 36 парах 4h (#43): кэш — колонки
grid_geometry__vhf28 / mr_geometry__htf_age (`GRID_XCACHE`, дата строки = начало бара); стенд — `grid_hrule.features` на сетке ТФ стенда; движок — та же функция на кадре свечей с диска
(как у freqtrade). Сравнение на датах ≥ 2022-01-01: max |Δ| по признаку и совпадение флага правила «vhf28 ≥ v И htf_age ≤ a».
    GRID_XCACHE=… bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_hparity.py --rule "vhf28:0.347:+htf_age::0.783" --out out/c_16/hparity
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402
from analytics.signals import grid_hrule  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
T0 = pd.Timestamp("2022-01-01", tz="UTC")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rule", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    xc = os.environ["GRID_XCACHE"]
    L: List[str] = ["# Паритет признаков правила шорта H: кэш Feature Lab ↔ стенд ↔ движок (4h, 36 пар, даты ≥ 2022-01-01)", "",
                    f"Правило: `{a.rule}`. Δ — max |разность| на общих датах; флаг — доля дат, где флаг правила совпал.", "",
                    "| пара | дат | vhf28 кэш↔стенд | htf_age кэш↔стенд | vhf28 стенд↔движок | htf_age стенд↔движок | флаг кэш = стенд | флаг стенд = движок |", "|---|---:|---|---|---|---|---:|---:|"]
    worst = {"cs": 0.0, "se": 0.0, "fcs": 1.0, "fse": 1.0}
    for pair in gs.PAIRS_ALL:
        try:
            ctx = gs.build_ctx(pair, "4h", [2022, 2023, 2024, 2025, 2026])
        except RuntimeError:
            continue
        st = grid_hrule.features(ctx["tfdf"], "4h")
        raw = gs._read(f"{gs.DATA_DIR}/{pair}_USDT_USDT-4h-futures.feather")
        en = grid_hrule.features(raw[["date", "open", "high", "low", "close", "volume"]], "4h")
        en.index = pd.DatetimeIndex(raw["date"])
        c = pd.read_feather(os.path.join(xc, f"{pair}.feather"), columns=["date", "grid_geometry__vhf28", "mr_geometry__htf_age"])
        c["date"] = pd.to_datetime(c["date"], utc=True)
        c = c.drop_duplicates("date").set_index("date").rename(columns={"grid_geometry__vhf28": "vhf28", "mr_geometry__htf_age": "htf_age"})
        idx = st.index[st.index >= T0].intersection(c.index).intersection(en.index)
        s_, c_, e_ = st.loc[idx], c.loc[idx], en.loc[idx]
        def mx(x, y):
            d = (x - y).abs()
            return float(d.max()) if d.notna().any() else float("nan")
        r = {"cs_v": mx(c_["vhf28"], s_["vhf28"]), "cs_a": mx(c_["htf_age"], s_["htf_age"]), "se_v": mx(s_["vhf28"], e_["vhf28"]), "se_a": mx(s_["htf_age"], e_["htf_age"])}
        fc, fs, fe = grid_hrule.short_mask(c_, a.rule), grid_hrule.short_mask(s_, a.rule), grid_hrule.short_mask(e_, a.rule)
        r["fcs"], r["fse"] = float((fc == fs).mean()), float((fs == fe).mean())
        worst["cs"] = max(worst["cs"], np.nanmax([r["cs_v"], r["cs_a"]]))
        worst["se"] = max(worst["se"], np.nanmax([r["se_v"], r["se_a"]]))
        worst["fcs"], worst["fse"] = min(worst["fcs"], r["fcs"]), min(worst["fse"], r["fse"])
        L.append(f"| {pair} | {len(idx)} | {r['cs_v']:.1e} | {r['cs_a']:.1e} | {r['se_v']:.1e} | {r['se_a']:.1e} | {100 * r['fcs']:.2f} % | {100 * r['fse']:.2f} % |")
    L += ["", f"**Итог:** max |Δ| кэш↔стенд {worst['cs']:.1e}, стенд↔движок {worst['se']:.1e}; мин. совпадение флага кэш = стенд {100 * worst['fcs']:.2f} %, стенд = движок {100 * worst['fse']:.2f} %"]
    od = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(od), exist_ok=True)
    open(od + ".md", "w").write("\n".join(L) + "\n")
    print(L[-1], flush=True)


if __name__ == "__main__":
    main()
