#!/usr/bin/env python3
"""MACross-2H, фабрика v2 — блок ZEC (запрос пользователя 08.09.2026, журнал §26.3.1).

Цель: разными осями поднять PF 2023 у ZEC (единственный отрицательный год базы w10/50 SL 2 / TP 6 hb72).
Группы конфигов `v2z_zec_<код>` на базе v2b_zec_r1:
  A  a{P}_{sl}_{tp}   окно ATR барьеров P ∈ {14, 20, 30, 50} × SL/TP ∈ {2/6, 1.5/4, 1.5/6, 2/5} (без базы 14·2/6)
  B  b_<версия>       альтернативные базы с one-карты: s10/40 3/3 hb96, s10/40 3/5 hb96, e5/20 3/3 hb48, w10/50 1.5/4 hb72
  F  f_<фильтр>       ручные фильтры матрицы M1b (`macross.filter`): vol25, vol40, volband, volband2, nochop,
                      eff30, adx20, adx25, distmed, ema200 (200-барные окна — внутри прогрева 2400)
  C  c_<комбо>        сочетания того, что поднимало 2023 в v2l1: atr20 × dq67/dq75/wa/w1, dq67 × wa, + volband/nochop/eff30
Очередь `run_queue_v2z.tsv` (группа ZEC, base), таблица чемпиона для `_m2h_v2l1_eval.py --lines-dir v2_lines_zec`.

Запуск на VPS-2 (docker):  python3 analytics/runs/_m2h_zec_block.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

ATR_PERIODS = (14, 20, 30, 50)
SLTP = ((2.0, 6.0), (1.5, 4.0), (1.5, 6.0), (2.0, 5.0))
ALT_BASES = {
    "b_s1040_3_3_96": {"kind": "sma", "short": 10, "long": 40, "sl_mult": 3.0, "tp_mult": 3.0, "max_bars": 96},
    "b_s1040_3_5_96": {"kind": "sma", "short": 10, "long": 40, "sl_mult": 3.0, "tp_mult": 5.0, "max_bars": 96},
    "b_e520_3_3_48": {"kind": "ema", "short": 5, "long": 20, "sl_mult": 3.0, "tp_mult": 3.0, "max_bars": 48},
    "b_w1050_15_4_72": {"kind": "wma", "short": 10, "long": 50, "sl_mult": 1.5, "tp_mult": 4.0, "max_bars": 72},
}
FILTERS = ("vol25", "vol40", "volband", "volband2", "nochop", "eff30", "adx20", "adx25", "distmed", "ema200")
DQ67 = {"dtrend_gate": {"max_q": 0.67}}
DQ75 = {"dtrend_gate": {"max_q": 0.75}}
WA = {"sizing": {"wtrend": {"up": 2.0, "down": 0.5}}}
W1 = {"sizing": {"wtrend": {"up": 1.5, "down": 0.67}}}
COMBOS = {
    "c_a20_dq67": [{"atr_period": 20}, DQ67],
    "c_a20_dq75": [{"atr_period": 20}, DQ75],
    "c_a20_wa": [{"atr_period": 20}, WA],
    "c_a20_w1": [{"atr_period": 20}, W1],
    "c_dq67_wa": [DQ67, WA],
    "c_a20_dq67_wa": [{"atr_period": 20}, DQ67, WA],
    "c_a20_volband": [{"atr_period": 20}, {"filter": "volband"}],
    "c_dq67_volband": [DQ67, {"filter": "volband"}],
    "c_a20_nochop": [{"atr_period": 20}, {"filter": "nochop"}],
    "c_a20_eff30": [{"atr_period": 20}, {"filter": "eff30"}],
}


def fmt(x: float) -> str:
    """1.5 → '15', 2.0 → '2'."""
    return str(x).replace(".0", "").replace(".", "")


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: конфиги блока ZEC")
    ap.add_argument("--base", default="/freqtrade/configs/pairs/m2h/v2b_zec_r1.json")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines_zec")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    base = json.loads(Path(args.base).read_text())
    cdir, out = Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    variants: dict[str, dict] = {}

    def add(code: str, patch_list: list[dict] | dict, replace_core: dict | None = None) -> None:
        c = copy.deepcopy(base)
        if replace_core:
            c["macross"] = {**replace_core}
        for p in (patch_list if isinstance(patch_list, list) else [patch_list]):
            c["macross"].update(copy.deepcopy(p))
        c["bot_name"] = f"MACross-2H-v2z_zec_{code}"
        variants[f"v2z_zec_{code}"] = c

    for P in ATR_PERIODS:                                            # A: окно ATR × SL/TP
        for sl, tp in SLTP:
            if P == 14 and (sl, tp) == (2.0, 6.0):
                continue
            add(f"a{P}_{fmt(sl)}_{fmt(tp)}", {"atr_period": P, "sl_mult": sl, "tp_mult": tp})
    for code, core in ALT_BASES.items():                             # B: альтернативные базы
        add(code, {}, replace_core=core)
    for f in FILTERS:                                                # F: фильтры M1b
        add(f"f_{f}", {"filter": f})
    for code, patches in COMBOS.items():                             # C: комбо
        add(code, patches)

    queue = [f"ZEC\tm2h/{name}\t-\tbase" for name in variants]
    if args.write:
        for name, c in variants.items():
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        (out / "run_queue_v2z.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame([{"pair": "ZEC", "champion": "v2b_zec_r1", "version": "w10/50 2.0/6.0 hb72",
                       "note": "БЕЗ гейта (мин PF 0.73), Σ 705", "configs": len(variants), "emv": True}]
                     ).to_csv(out / "v2_champions.csv", index=False)
    print(f"конфигов блока ZEC: {len(variants)} ({'записаны' if args.write else 'НЕ записаны, без --write'}), прогонов × 6 лет = {len(variants) * 6}")
    for name in variants:
        print(" ", name, json.dumps({k: v for k, v in variants[name]['macross'].items()}, ensure_ascii=False))


if __name__ == "__main__":
    main()
