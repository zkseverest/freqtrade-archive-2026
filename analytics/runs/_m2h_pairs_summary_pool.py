#!/usr/bin/env python3
"""Сводка всех вариантов эшелона 1 фабрики пар и ZEC-линии по zip сделок (запуск на хосте VPS-2, стандартная библиотека).

Для каждого конфига (имя без года): по годам 2022–2026 — Σ USDT, PF, N, Σ стейков; максимальная просадка накопленного результата
по дате закрытия сделок за 2022–2026 (годовые бэктесты склеены по времени); секции конфига для описания (macross, freqai-ключи).
Выход — JSON-список в stdout.
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys
import zipfile

ZDIRS = ["/root/freqtrade-ai/backtest_results/m2h/m2h", "/root/freqtrade-ai/_restore_zec/zips"]
CDIR = "/root/freqtrade-ai/configs/pairs/m2h"
YEARS = (2022, 2023, 2024, 2025, 2026)

INC = re.compile(r"^(pp1_|pp3_|pp3x_|pp3b_|pp3c_|pp3d_|pp4a|pp4d_|pp4b_|pp5b_|pg0_|pg0L_|pg1L_|pg1M_|px6a_|px6b_|pu1_|pu1b_|pu2_|"
                 r"px7a_|px7b_|px7d_|px8a_|px8b_|px8c_|"
                 r"zvt_|zvtD_|zd_|zs42_|zs44_|zs46_|zk\d+s\d+_|zsz_|zic_|zex_|zex2_|zcb_|zcs_|zbl_|z1_zec_e520_s3_h36_zvt$)")
EXC = re.compile(r"(_regr|_x6reg|^pp0|^pp2|^pp5h_|^px8p|^px8d|^pg0t)")


def zip_path(cfg: str, y: int) -> str | None:
    for d in ZDIRS:
        p = f"{d}/{cfg}_{y}.zip"
        if os.path.exists(p):
            return p
    return None


def trades(p: str) -> list[tuple[int, float, float]]:
    with zipfile.ZipFile(p) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    out = []
    for s in d["strategy"].values():
        for t in s["trades"]:
            out.append((int(t["close_timestamp"]), float(t["profit_abs"]), float(t.get("stake_amount") or 0.0)))
    return out


def main() -> None:
    names: set[str] = set()
    for d in ZDIRS:
        for p in glob.glob(f"{d}/*_2024.zip"):
            n = os.path.basename(p)[: -len("_2024.zip")]
            if INC.search(n) and not EXC.search(n):
                names.add(n)
    res = []
    for cfg in sorted(names):
        yrs, alltr, ok = {}, [], True
        for y in YEARS:
            p = zip_path(cfg, y)
            if p is None:
                if y < 2026:
                    ok = False
                continue
            t = trades(p)
            pr = [x[1] for x in t]
            w, l = sum(x for x in pr if x > 0), -sum(x for x in pr if x < 0)
            yrs[y] = {"S": round(sum(pr), 2), "PF": (round(w / l, 3) if l > 0 else (99.0 if w > 0 else 0.0)), "N": len(pr),
                      "ST": round(sum(x[2] for x in t), 2)}
            alltr += t
        if not ok:
            continue
        alltr.sort()
        cum = peak = dd = 0.0
        for _, pr, _ in alltr:
            cum += pr
            peak = max(peak, cum)
            dd = max(dd, peak - cum)
        c = {}
        cp = f"{CDIR}/{cfg}.json"
        if os.path.exists(cp):
            j = json.load(open(cp))
            fa = j.get("freqai") or {}
            mp = fa.get("model_training_parameters") or {}
            c = {"pair": j["exchange"]["pair_whitelist"][0].split("/")[0], "macross": j.get("macross") or {},
                 "ml": bool(fa), "heads": fa.get("macross_heads"), "train": fa.get("train_period_days"),
                 "bt": fa.get("backtest_period_days"), "seed": mp.get("seed"), "k": mp.get("seed_ensemble_k"),
                 "wmul": fa.get("macross_sample_weight_multiplier"), "emb": fa.get("macross_embargo_bars"),
                 "natrw": fa.get("macross_natr_weight"),
                 "ts": (fa.get("data_split_parameters") or {}).get("test_size"),
                 "strategy": j.get("strategy"), "position_stacking": j.get("position_stacking"),
                 "mot": j.get("max_open_trades")}
        res.append({"cfg": cfg, "years": yrs, "DD": round(dd, 1), "cfgd": c})
    json.dump(res, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
