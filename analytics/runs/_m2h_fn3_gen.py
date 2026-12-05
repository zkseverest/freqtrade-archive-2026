#!/usr/bin/env python3
"""
§29.6 (17.09.2026, указание пользователя): ПЕРЕОТБОР признаков под голову `sl` и перепрогон r3.

Метка отбора = метка головы бит-в-бит: `ma_cross_stop_survival` mode=sl_first (стоп раньше тейка за horizon,
барьеры sl_mult/tp_mult × ATR) — проверяется `check_lab_engine_parity.py` (колонка `&-sl`). Признаки лаборатории =
признаки движка при `feature_bars_scale 1` (паритет §29.2). Прогрев WARMUP 6 (ошибка #44).

  --mode fl   конфиги Feature Lab `fn3_<PAIR>_slf.yaml` (из `fn_<PAIR>_sl14.yaml`: тот же крест/стоп, mode sl_first,
              tp_mult из конфига пары) + `zec3_e520_slf.yaml`; список `fn3_fl_list.tsv` (pair, yaml, cross).
  --mode ml   конфиги r3: фабрика — 4 конструкции × пара из `r2_fn1_<pair>_<kind>.json` с новым набором;
              трек ZEC — конфиги r2zec семейства sl14 (имя содержит `sl14`, кроме `slB14`, либо `zs_*` с набором
              лаборатории) с новым набором ZEC; очереди run_queue_r3fn1.tsv / run_queue_r3zec.tsv.
Запуск в docker (GEN из _fnight.sh): python3 /freqtrade/analytics/runs/_m2h_fn3_gen.py --mode fl|ml --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import yaml

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
FL_DIR = ROOT / "analytics/feature_lab/configs"
OUT = ROOT / "analytics/runs/m2h/fn3"
KINDS = ("sv50", "sv70", "sv50i", "sv50t25")


def latest_set(name: str) -> list[str] | None:
    """Последний завершённый отбор лаборатории для конфига `name` → список `%-…`."""
    runs = sorted((ROOT / "analytics/runs/feature_lab").glob(f"*_{name}"))
    for r in reversed(runs):
        p = r / "selected_features.yaml"
        if p.exists():
            feats = yaml.safe_load(p.read_text()).get("features") or []
            if feats:
                return [f"%-{f}" for f in feats]
    return None


def mode_fl(write: bool) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for y in sorted(FL_DIR.glob("fn_*_sl14.yaml")):
        pair = y.stem.split("_")[1]
        c = yaml.safe_load(y.read_text())
        m = json.loads((CDIR / f"fn1_{pair.lower()}_sv50.json").read_text())["macross"]
        p = c["target"]["params"]
        assert float(p["sl_mult"]) == float(m["sl_mult"]) and int(p["short"]) == int(m["short"]), pair
        p["mode"] = "sl_first"
        p["tp_mult"] = float(m["tp_mult"])
        c["name"] = f"fn3_{pair}_slf"
        if write:
            (FL_DIR / f"fn3_{pair}_slf.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        rows.append(f"{pair}\tfeature_lab/configs/fn3_{pair}_slf.yaml\t{p['short']}/{p['long']}/{p['kind']}")
    z = yaml.safe_load((FL_DIR / "zec2h_e520_sl14_h24.yaml").read_text())
    z["name"] = "zec3_e520_slf"
    z["target"]["params"].update({"mode": "sl_first", "tp_mult": 6.0})
    z.pop("mask_diagnostic", None)
    if write:
        (FL_DIR / "zec3_e520_slf.yaml").write_text(yaml.safe_dump(z, allow_unicode=True, sort_keys=False))
    rows.append("ZEC\tfeature_lab/configs/zec3_e520_slf.yaml\t5/20/ema")
    if write:
        (OUT / "fn3_fl_list.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL-конфигов fn3: {len(rows)} (в т.ч. ZEC)")


def mode_ml(write: bool) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    eth14 = set(json.loads((CDIR / "z9_cmp_eth14_n_q80.json").read_text())["freqai"]["macross_head_cols"]["&-sl"])
    q_fn, q_zec, missing = [], [], []
    for y in sorted(FL_DIR.glob("fn3_*_slf.yaml")):
        pair = y.stem.split("_")[1]
        feats = latest_set(f"fn3_{pair}_slf")
        if not feats:
            missing.append(pair); continue
        for kind in KINDS:
            src = CDIR / f"r2_fn1_{pair.lower()}_{kind}.json"
            if not src.exists():
                continue
            c = json.loads(src.read_text())
            c["freqai"]["macross_head_cols"] = {"&-sl": feats}
            c["freqai"]["identifier"] = f"r3_fn1_{pair.lower()}_{kind}"
            c["macross"]["feature_bars_scale"] = 1
            if write:
                (CDIR / f"r3_fn1_{pair.lower()}_{kind}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            q_fn.append(f"{pair}\tm2h/r3_fn1_{pair.lower()}_{kind}\t-\tXGBoostMultiMACross\n")
    zfeats = latest_set("zec3_e520_slf")
    if zfeats:
        for line in (ROOT / "run_queue_r2zec.tsv").read_text().splitlines():
            cfg = line.split("\t")[1].split("/")[-1]          # r2_<name>
            base = cfg[3:]
            fam = ("sl14" in base and "slB14" not in base) or base.startswith("zs_")
            if not fam:
                continue
            c = json.loads((CDIR / f"{cfg}.json").read_text())
            cols = set(sum((c["freqai"].get("macross_head_cols") or {}).values(), []))
            if not cols or cols == eth14:
                continue
            c["freqai"]["macross_head_cols"] = {k: zfeats for k in c["freqai"]["macross_head_cols"]}
            c["freqai"]["identifier"] = f"r3_{base}"
            if write:
                (CDIR / f"r3_{base}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            q_zec.append(f"ZEC\tm2h/r3_{base}\t-\tXGBoostMultiMACross\n")
    else:
        missing.append("ZEC")
    if write:   # очереди — в смонтированный каталог OUT; сценарий копирует их в корень хоста
        (OUT / "run_queue_r3fn1.tsv").write_text("".join(q_fn))
        (OUT / "run_queue_r3zec.tsv").write_text("".join(q_zec))
    print(f"r3fn1: {len(q_fn)} конфигов; r3zec: {len(q_zec)}; без набора: {missing or 'нет'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["fl", "ml"], required=True)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    (mode_fl if a.mode == "fl" else mode_ml)(a.write)


if __name__ == "__main__":
    main()
