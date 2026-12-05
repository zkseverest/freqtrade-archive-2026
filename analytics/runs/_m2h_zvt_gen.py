#!/usr/bin/env python3
"""
§29.7 (17–18.09.2026, запрос пользователя): ZEC 2h — исследование MAE-стоп-головы (батч `zvt`).

Каркас трека ZEC, ячейка `n` (без EmV): крест ema 5/20, стоп 3.0 ATR, тейк 6.0 ATR, выход через 36 баров, сид 42,
признаки движка при масштабе 1 (= лаборатория), прогрев WARMUP 6 (оркестратор). Меняются ТОЛЬКО метка вето,
её горизонт, порог и сочетание голов. У КАЖДОЙ метки свой набор признаков, отобранный под неё (правило #47).

Наборы (Feature Lab, ёмкость 14, окно 2022–2025, маска ma_cross_e5_20_any, крест 5/20 ema):
  zec4_e520_mae_h{6,12,24,36}  — метка `ma_cross_quality` mode=mae, H (= голова `mae` движка со знаком минус)
  zec5_e520_slf_h{6,12,36}     — метка `ma_cross_stop_survival` mode=sl_first, H (= голова `sl`); H=24 — готовый `zec3_e520_slf`
  zec6_e520_r_h24              — метка `ma_cross_outcome` mode=r (= голова `r`, тройной барьер в R) — для блока D

Сетки (имя `c<NN>` = доля отсекаемых крестов; для slveto q = 1 − cut, для score/and2 по `mae` q = cut):
  A. MAE соло  `zvt_mae{H}_c{cut}`      — гейт score λ=0 по голове `mae`; H ∈ 6/12/24/36 × cut ∈ 25/40/50/60 (16)
  B. sl соло   `zvt_sl{H}_c{cut}`       — гейт slveto по голове `sl`;      H ∈ 6/12/24/36 × cut ∈ 25/50      (8)
  C. комбинации на ОДНОМ горизонте (движок как есть):
     C1 `zvt_and{H}_m{cm}s{cs}` — and2: `mae` выше своей квантили И `sl` ниже своей; H ∈ 12/24 × cm ∈ 25/50 × cs ∈ 25/50 (8)
     C2 `zvt_sc{H}_l{λ}_c50`    — score `mae − λ·sl`, λ ∈ 1/2/4, H=12, cut 50 (3)
  D. РАЗНЫЕ горизонты голов — требуется правка движка (per-head `macross.head_bars`, голова `r`, гейт `and_up`):
     D1 `zvtD_and_m{Hm}c{cm}_s24c{cs}`   — and2: `mae` H ∈ 6/12 (cut 40/60) И `sl` H=24 (cut 25) (4)
     D2 `zvtD_up_m{Hm}c{cm}_r24c{cr}`    — and_up: `mae` H ∈ 6/12 (cut 40/60) И `r` H=24 (cut 25/50) — схема Ишимоку (8)
  Контроли: база без ML (`z1_zec_e520_s3_h36_zvt`) и `zvt_none` (ML обучается, фильтра нет).

Режимы (docker):
  --mode fl  — FL-конфиги + список `analytics/runs/m2h/zvt/zvt_fl_list.tsv`
  --mode ml  — ML-конфиги `configs/pairs/m2h/zvt*.json` + очереди `run_queue_zvt.tsv` (A+B+C) и `run_queue_zvtD.tsv` (D);
               конфиги без готового набора пропускаются и печатаются.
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
OUT = ROOT / "analytics/runs/m2h/zvt"
BASE_ML = "r2_z9_cmp_sl14_n_q50"          # каркас ячейки n (масштаб 1)
BASE_NOML = "z1_zec_e520_s3_h36"          # та же конструкция без ML
MAE_H = (6, 12, 24, 36)
SLF_H = (6, 12, 36)                        # H=24 уже отобран (zec3_e520_slf)
CROSS = dict(short=5, long=20, kind="ema")
SL, TP = 3.0, 6.0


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
    tpl = yaml.safe_load((FL_DIR / "zec3_e520_slf.yaml").read_text())
    rows = []

    def put(name: str, target: dict) -> None:
        c = copy.deepcopy(tpl)
        c["name"], c["target"] = name, target
        if write:
            (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        rows.append(f"ZEC\tfeature_lab/configs/{name}.yaml\t5/20/ema")

    for h in MAE_H:
        put(f"zec4_e520_mae_h{h}", {"module": "ma_cross_quality",
                                    "params": {"horizon": h, "mode": "mae", "cost_frac": 0.0012, "clip": 8.0, **CROSS}})
    for h in SLF_H:
        put(f"zec5_e520_slf_h{h}", {"module": "ma_cross_stop_survival",
                                    "params": {"horizon": h, "sl_mult": SL, "mode": "sl_first", "tp_mult": TP, **CROSS}})
    put("zec6_e520_r_h24", {"module": "ma_cross_outcome",
                            "params": {"horizon": 24, "sl_mult": SL, "tp_mult": TP, "cost_frac": 0.0012,
                                       "mode": "r", **CROSS}})
    if write:
        (OUT / "zvt_fl_list.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL-конфигов zvt: {len(rows)} — {[r.split(chr(9))[1].split('/')[-1][:-5] for r in rows]}")


def ml_cfg(base: dict, name: str, gate: str, q: float, heads: list[str], cols: dict[str, list[str]],
           label_bars: int, q2: float | None = None, lam: float | None = None,
           head_bars: dict[str, int] | None = None) -> dict:
    """ML-конфиг батча zvt. `head_bars` — горизонты отдельных голов (блок D, требует правки движка)."""
    c = copy.deepcopy(base)
    m, f = c["macross"], c["freqai"]
    m["gate"], m["pred_quantile"], m["label_bars"] = gate, q, label_bars
    if q2 is not None:
        m["pred_quantile_2"] = q2
    if lam is not None:
        m["score_lam"] = lam
    if head_bars:
        m["head_bars"] = head_bars
    f["macross_heads"] = heads
    f["macross_head_cols"] = cols
    f["identifier"] = name
    f["label_period_candles"] = label_bars
    f.setdefault("feature_parameters", {})["label_period_candles"] = label_bars
    f.pop("macross_head_missing_ok", None)
    f["model_training_parameters"]["seed"] = 42
    return c


def mode_ml(write: bool) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = json.loads((CDIR / f"{BASE_ML}.json").read_text())
    mae = {h: latest_set(f"zec4_e520_mae_h{h}") for h in MAE_H}
    slf = {24: latest_set("zec3_e520_slf")}
    slf.update({h: latest_set(f"zec5_e520_slf_h{h}") for h in SLF_H})
    r24 = latest_set("zec6_e520_r_h24")
    plan: list[tuple] = []
    miss: list[str] = []

    def add(name, gate, q, heads, cols, lb, q2=None, lam=None, head_bars=None, block="main"):
        if any(v is None for v in cols.values()):
            miss.append(name); return
        plan.append((name, gate, q, heads, cols, lb, q2, lam, head_bars, block))

    # контроль стенда: ML обучается, фильтра нет
    add("zvt_none", "none", 0.5, ["sl"], {"&-sl": slf[24]}, 24)
    # A. MAE соло (score λ=0: вход, если предсказанный −MAE выше квантили `cut`)
    for h in MAE_H:
        for cut in (25, 40, 50, 60):
            add(f"zvt_mae{h}_c{cut}", "score", cut / 100, ["mae", "sl"],
                {"&-mae": mae[h], "&-sl": mae[h]}, h, lam=0.0)
    # B. sl соло (slveto: вход, если P(стоп) ниже квантили 1 − cut)
    for h in MAE_H:
        for cut in (25, 50):
            add(f"zvt_sl{h}_c{cut}", "slveto", 1 - cut / 100, ["sl"], {"&-sl": slf.get(h)}, h)
    # C1. and2 на одном горизонте: `mae` выше своей квантили И `sl` ниже своей
    for h in (12, 24):
        for cm in (25, 50):
            for cs in (25, 50):
                add(f"zvt_and{h}_m{cm}s{cs}", "and2", cm / 100, ["mae", "sl"],
                    {"&-mae": mae[h], "&-sl": slf.get(h)}, h, q2=1 - cs / 100)
    # C2. score `mae − λ·sl` (обе головы в одном балле)
    for lam in (1.0, 2.0, 4.0):
        add(f"zvt_sc12_l{int(lam)}_c50", "score", 0.50, ["mae", "sl"],
            {"&-mae": mae[12], "&-sl": slf.get(12)}, 12, lam=lam)
    # D. разные горизонты голов — ТРЕБУЕТ правки движка (head_bars + голова `r` + гейт and_up)
    for hm in (6, 12):
        for cm in (40, 60):
            add(f"zvtD_and_m{hm}c{cm}_s24c25", "and2", cm / 100, ["mae", "sl"],
                {"&-mae": mae[hm], "&-sl": slf[24]}, 24, q2=0.75, head_bars={"mae": hm}, block="D")
            for cr in (25, 50):
                add(f"zvtD_up_m{hm}c{cm}_r24c{cr}", "and_up", cm / 100, ["mae", "r"],
                    {"&-mae": mae[hm], "&-r": r24}, 24, q2=cr / 100, head_bars={"mae": hm}, block="D")

    q_main = [f"ZEC\tm2h/{BASE_NOML}_zvt\t-\tbase\n"]
    q_d: list[str] = []
    if write:
        b = json.loads((CDIR / f"{BASE_NOML}.json").read_text())
        (CDIR / f"{BASE_NOML}_zvt.json").write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
    for name, gate, q, heads, cols, lb, q2, lam, hb, block in plan:
        if write:
            cfg = ml_cfg(base, name, gate, q, heads, cols, lb, q2, lam, hb)
            (CDIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
        (q_d if block == "D" else q_main).append(f"ZEC\tm2h/{name}\t-\tXGBoostMultiMACross\n")
    if write:
        (OUT / "run_queue_zvt.tsv").write_text("".join(q_main))
        (OUT / "run_queue_zvtD.tsv").write_text("".join(q_d))
    print(f"zvt (A+B+C, с базой): {len(q_main)} конфигов × 5 лет = {len(q_main) * 5} прогонов")
    print(f"zvtD (разные горизонты голов, нужна правка движка): {len(q_d)} конфигов × 5 лет = {len(q_d) * 5} прогонов")
    print(f"без набора (нужен отбор): {len(miss)} — {miss or 'нет'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["fl", "ml"], required=True)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    (mode_fl if a.mode == "fl" else mode_ml)(a.write)


if __name__ == "__main__":
    main()
