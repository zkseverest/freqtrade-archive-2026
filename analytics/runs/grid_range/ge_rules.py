"""
Grid 1h, часть 7, блок G (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.3): правило-контроль — простые правила на топ-3 признаках головы (по рангу пермутаций набора P15 отбора
`out/e_2/sel_<car>/<голова>.json`). Правило k головы h — балл ref_r<k>_<h> = знак × значение признака на сетапе (знак — Спирмен признака и метки на сетапах 2022-01 … 2025-01 − purge,
то есть окно отбора, без hold-out); вето — тем же гейтом стенда (vetoB / vetoL / vetoS:ref_r<k>_<h>:q, порог по портфелю) — сравнение «модель против правила» при равной доле.
Колонки дописываются в КОПИЮ дампа (`pred_h/<id>r/<пара>.feather`: прогнозы и do_predict — как в исходном, новый ключ событий порога); `_rules.json` — признаки, знаки, IC.
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_rules.py --id e_f1a_P15_s42 --car f1a --heads cont_p50 cont_p80 extw12
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402

BASE = gp.BASE


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--car", required=True)
    ap.add_argument("--heads", nargs="+", required=True)
    ap.add_argument("--set", default="P15")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--dst", default="", help="каталог-копия дампа с правилами (по умолчанию <id>r)")
    ap.add_argument("--sel-suffix", default="", help="цикл 2: файл отбора sel_<car>/<голова><суффикс>.json (пул п. 2 — _q, наборы Q*)")
    ap.add_argument("--sel-car", default="", help="цикл 3: опора файла отбора sel_<sel-car>/… (по умолчанию = --car; популяция (б) f1anw — отбор на f1a)")
    a = ap.parse_args()
    rules = {}
    feats = []
    for h in a.heads:
        sel = json.load(open(os.path.join(BASE, "out", "e_2", f"sel_{a.sel_car or a.car}", f"{h}{a.sel_suffix}.json")))
        top = [f for f in sel["sets"][a.set] if f != "side"][:a.top]
        rules[h] = top
        feats += top
    feats = list(dict.fromkeys(feats))
    pairs = [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = gp.load(a.car, feats, a.heads, pairs, [])
    T = np.concatenate([b["T"] for b in D["blocks"]])
    t1 = pd.Timestamp("2025-01-01", tz="UTC").value - gp.PURGE_BARS * 3600 * 10 ** 9
    t0 = pd.Timestamp("2022-01-01", tz="UTC").value
    win = (T >= t0) & (T < t1)
    X = np.concatenate([b["X"] for b in D["blocks"]])
    meta = {}
    for h in a.heads:
        y = np.concatenate([b["Y"][h] for b in D["blocks"]])
        for k, f in enumerate(rules[h], 1):
            x = X[:, feats.index(f)].astype(float)
            ic = gp.spearman(x[win], y[win])
            sgn = 1.0 if (np.isfinite(ic) and ic >= 0) else -1.0
            meta[f"ref_r{k}_{h}"] = {"feature": f, "sign": sgn, "ic_sel": ic}
    src = os.path.join(gp.PRED, a.id)
    od = os.path.join(gp.PRED, a.dst or (a.id + "r"))                   # копия дампа: новый ключ файла событий порога стенда (_pf) — события с баллами правил
    os.makedirs(od, exist_ok=True)
    json.dump(json.load(open(os.path.join(src, "_meta.json"))), open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    for b in D["blocks"]:
        p = b["pair"]
        path = os.path.join(od, f"{p}.feather")
        d = pd.read_feather(os.path.join(src, f"{p}.feather"))
        n = len(d)
        for col, m in meta.items():
            v = np.full(n, np.nan)
            v[b["rows"]] = m["sign"] * b["X"][:, feats.index(m["feature"])].astype(float)
            d[col] = v
        d.to_feather(path + ".tmp", compression="zstd")
        os.replace(path + ".tmp", path)
    json.dump(meta, open(os.path.join(od, "_rules.json"), "w"), ensure_ascii=False, indent=1)
    for k, v in meta.items():
        print(f"{k}: {v['feature']} знак {v['sign']:+.0f} (IC окна отбора {v['ic_sel']:+.3f})")
    print("RULES_OK")


if __name__ == "__main__":
    main()
