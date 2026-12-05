"""
Grid 1h, часть 7, цикл 3 (бриф §2.7 п. 1, §2.4): конфиг freqtrade движка GridRangeP5ML (модель в боте) из готового конфига узла (например K4b части 5 — F1а-фин · фикс 5 · без
лимита = bot52) — только stdlib (на хосте ВПС2 нет pandas). Дописывает grid.ml (атомы сторон стенда), grid.ml_src (pool | file:<дамп>), grid.ml_out (события портфеля для
сверки), grid.pool (набор признаков голов из sets_f1a.json, окна, мин. строк, сид) и, по запросу, лимит позиций (--max-open).
    python3 analytics/runs/grid_range/ge_mlcfg.py --base runs/grid_1h4h_p5/bt/gc_K4b_src.json --ml vetoL:extw12:0.4+vetoS:extw12:0.4 --set R15x \
        --ml-out /freqtrade/user_data/configs_grid/ge_M2_ml.feather --out runs/grid_1h4h_p7/bt/ge_M2_src.json
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--ml", default="none")
    ap.add_argument("--src", default="pool", help="pool | file:<каталог дампа в контейнере>")
    ap.add_argument("--sets", default=os.path.join(HERE, "out", "e_2", "sets_f1a.json"))
    ap.add_argument("--set", default="R15x")
    ap.add_argument("--min-rows", type=int, default=200)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--max-open", type=int, default=0, help="лимит позиций (0 — как в базе)")
    ap.add_argument("--leverage", type=int, default=0, help="фикс. плечо (0 — как в базе)")
    ap.add_argument("--ml-out", default="")
    ap.add_argument("--train-pop", default="setups", choices=["setups", "nowidth"], help="популяция обучения модели в боте: (а) события узла / (б) без фильтра ширины")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.load(open(a.base))
    g = dict(cfg["grid"])
    g["ml"] = a.ml
    if a.ml != "none":
        heads = sorted({atom.split(":")[1] for atom in a.ml.split("@")[0].split("+")})
        sets = json.load(open(a.sets))[a.set]
        g["ml_src"] = a.src
        g["ml_out"] = a.ml_out
        g["pool"] = {"features": {h: list(sets[h]) for h in heads}, "cadence": 30, "train_days": 365, "start": "2021-07-01", "end": "2026-10-16",
                     "min_rows": a.min_rows, "seed": a.seed, "threads": a.threads, "set": a.set, "train_pop": a.train_pop}
    if a.leverage:
        g["leverage"] = a.leverage
    cfg["grid"] = g
    if a.max_open:
        cfg["max_open_trades"] = a.max_open
    cfg["_comment_p7"] = (f"Grid 1h ч.7 цикл 3: GridRangeP5ML, ml {a.ml}, источник {a.src}, набор {a.set}, популяция {a.train_pop}, мин. строк {a.min_rows}, "
                          f"лимит {a.max_open or cfg.get('max_open_trades')}, база {a.base}")
    json.dump(cfg, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(f"OK {a.out}: ml {a.ml}, лимит {cfg.get('max_open_trades')}, плечо {g.get('leverage')}")


if __name__ == "__main__":
    main()
