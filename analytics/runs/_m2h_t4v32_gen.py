#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §14.2 (поправка v3.2, решение пользователя 20.10.2026) — генератор конфигов блока H: «жёсткая» модель OP в freqtrade.
Только связки «метка × узел × вариант признаков», выполнившие условие брифа (IC выше пола хотя бы в двух годах скользящего прогона стенда
`_t4v31_op_engine.py`; журнал v3.2-2). Очередь — `analytics/runs/m2h/t4v2/v32/` (раннер v2 `_m2h_t4v2_batch.sh`, оркестратор v2: 2026 = январь–сентябрь).
Генераторы v1 / v2 / v3 не меняются (импорт как библиотеки).

Режимы (docker VPS-2, пути /freqtrade/...):
  --mode h      голова tp H24 c25: носитель A (`t4v2r_op_tp24` = `t4p3_op_tp24_c25` ключ в ключ) и A C1 (`t4v2r_op_C1` = `t4p4c_op_tp24_c25_em60_C1`)
                с параметрами узла `--node` в `model_training_parameters` (конфиг, не движок). Вариант признаков `--var`:
                  pool — у головы `&-tp` список `macross_head_cols` снят (голова учится на всём X движка: 129 признаков трёх блоков + метка креста);
                  fl   — набор головы не меняется.
                Голова `&-sl` и её набор не меняются (гейт score, score_lam 0 → вход решает только `&-tp`). → `t4v32h_op_{tp24,C1}_<узел>`, очередь `t4v32h`.
  --mode seeds  сиды 44 / 46 для `--src` (бриф §14.2: лучший — сиды 44 / 46) → `<src>_s44`, `<src>_s46`, очередь `t4v32s`.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t4v2_gen as V2  # noqa: E402  библиотека v2: write_batch, CDIR, CTL

SUB = "v32"
# узлы блока H — те же, что в стенде `_t4v31_op_engine.py` (NODES); опора = параметры движка (400 / 0.02 / 6 / 10)
REF = {"n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10}
NODES: dict[str, dict] = {
    "n100_d3_m50": dict(n_estimators=100, max_depth=3, min_child_weight=50, learning_rate=0.05),
    "n100_d6_m10": dict(n_estimators=100, max_depth=6, min_child_weight=10, learning_rate=0.05),
    "n400_d3_m50": dict(n_estimators=400, max_depth=3, min_child_weight=50),
    "n400_d3_m10": dict(n_estimators=400, max_depth=3, min_child_weight=10),
}
SRC = {"tp24": "t4v2r_op_tp24", "C1": "t4v2r_op_C1"}


def with_node(src: str, name: str, node: str, var: str) -> dict:
    """Копия конфига `src` с параметрами узла `node` и вариантом признаков головы `&-tp`."""
    c = json.loads((V2.CDIR / f"{src}.json").read_text())
    fq = c["freqai"]
    mtp = fq["model_training_parameters"]
    assert {k: mtp[k] for k in REF} == REF, f"{src}: параметры XGB ≠ опора движка {REF}: {mtp}"
    assert fq["macross_heads"] == ["tp", "sl"] and c["macross"]["gate"] == "score" and float(c["macross"]["score_lam"]) == 0.0, \
        f"{src}: ожидались головы tp / sl, гейт score, score_lam 0"
    mtp.update(NODES[node])
    hc = fq["macross_head_cols"]
    if var == "pool":
        hc.pop("&-tp")
    elif var != "fl":
        raise ValueError(f"вариант признаков {var}: только pool / fl")
    c["bot_name"], fq["identifier"] = f"MACross-2H-{name}", name
    xgb = ", ".join(f"{k}: {mtp[k]}" for k in REF)
    tp_desc = "весь X (пул)" if var == "pool" else f"набор {len(hc['&-tp'])}"
    print(f"{name}: {src} + узел {node} {NODES[node]} → XGB {{{xgb}}}; &-tp: {tp_desc}; &-sl: набор {len(hc['&-sl'])}")
    return c


def mode_h(node: str, var: str, write: bool) -> None:
    items = []
    for key, src in SRC.items():
        name = f"t4v32h_op_{key}_{node}" + ("" if var == "pool" else "_fl")
        items.append((name, with_node(src, name, node, var), V2.CTL, f"H-{key}-{node}-{var}", "XGBoostMultiMACross"))
    V2.write_batch("t4v32h", SUB, items, write)


def mode_seeds(src: str, write: bool) -> None:
    base = json.loads((V2.CDIR / f"{src}.json").read_text())
    items = []
    for sd in (44, 46):
        name = f"{src}_s{sd}"
        c = copy.deepcopy(base)
        c["freqai"]["model_training_parameters"]["seed"] = sd
        c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
        items.append((name, c, V2.CTL, f"H-{src}-seed{sd}", "XGBoostMultiMACross"))
    V2.write_batch("t4v32s", SUB, items, write)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["h", "seeds"])
    ap.add_argument("--node", default="n400_d3_m10", choices=sorted(NODES))
    ap.add_argument("--var", default="pool", choices=["pool", "fl"])
    ap.add_argument("--src", default="")
    ap.add_argument("--tag", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.mode == "h":
        mode_h(a.node, a.var, a.write)
    else:
        mode_seeds(a.src, a.write)


if __name__ == "__main__":
    main()
