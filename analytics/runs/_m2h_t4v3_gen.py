#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §12 (поправка v3, решение пользователя 20.10.2026) — генератор конфигов v3 эшелона 4: ТОЛЬКО OP, префикс `t4v3`,
очередь — `analytics/runs/m2h/t4v2/v3/` (раннер v2 `_m2h_t4v2_batch.sh`, оркестратор v2: 2026 = январь–сентябрь). Генераторы v1 / v2 не меняются.

Режимы (docker VPS-2, пути /freqtrade/...):
  --mode f4b    F4b (журнал v3-2): одиночная метка regime_persist H24 q 0.25 — копия `t4v2l1_op_regime_persist24_q25`, отличие ТОЛЬКО набор признаков
                `&-outcome` = стабильный набор без блока волатильности (`t4v3_op_rp24_nv`, отбор 2023–2025) → `t4v3f_op_rp24nv_q25`.
  --mode seeds  сиды 44 / 46 для указанного `--src` (C2 брифа §11.4 / §12.2) → `<src>_s44`, `<src>_s46`, очередь `t4v3s`.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t4_gen as G  # noqa: E402  библиотека v1: latest_set
import _m2h_t4v2_gen as V2  # noqa: E402  библиотека v2: write_batch, CDIR, CTL

SUB = "v3"


def with_set(src: str, name: str, set_name: str) -> dict:
    """Копия конфига `src` с набором признаков `set_name` в единственной колонке `&-outcome`."""
    c = json.loads((V2.CDIR / f"{src}.json").read_text())
    fq = c["freqai"]
    assert list(fq["macross_head_cols"]) == ["&-outcome"], f"{src}: ожидалась одиночная метка"
    feats = G.latest_set(set_name)
    if not feats:
        raise ValueError(f"нет набора {set_name}")
    fq["macross_head_cols"] = {"&-outcome": feats}
    c["bot_name"], fq["identifier"] = f"MACross-2H-{name}", name
    print(f"{name}: {src} + набор {set_name} ({len(feats)}): {feats}")
    return c


def mode_f4b(write: bool) -> None:
    name = "t4v3f_op_rp24nv_q25"
    items = [(name, with_set("t4v2l1_op_regime_persist24_q25", name, "t4v3_op_rp24_nv"), V2.CTL, "F4b-rp24-q25-nv", "XGBoostMultiMACross")]
    V2.write_batch("t4v3f", SUB, items, write)


def mode_seeds(src: str, write: bool) -> None:
    base = json.loads((V2.CDIR / f"{src}.json").read_text())
    items = []
    for sd in (44, 46):
        name = f"{src}_s{sd}"
        c = copy.deepcopy(base)
        c["freqai"]["model_training_parameters"]["seed"] = sd
        c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
        items.append((name, c, V2.CTL, f"C2-{src}-seed{sd}", "XGBoostMultiMACross"))
    V2.write_batch("t4v3s", SUB, items, write)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["f4b", "seeds"])
    ap.add_argument("--src", default="")
    ap.add_argument("--tag", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.mode == "f4b":
        mode_f4b(a.write)
    else:
        mode_seeds(a.src, a.write)


if __name__ == "__main__":
    main()
