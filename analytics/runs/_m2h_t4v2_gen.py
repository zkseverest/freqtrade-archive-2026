#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §11 (поправка v2, решение пользователя 19.10.2026) — генератор конфигов v2 эшелона 4: ТОЛЬКО OP, префикс `t4v2`,
каталог `analytics/runs/m2h/t4v2/`. Каркас «чемпион» OP и функции конфигов — из `_m2h_t4_gen.py` (импорт как библиотеки, генератор v1 не меняется).
Окна (§11.1): признаки — на всём IS без ML (OP 2023–2025), hold-out 2025 не считается; 2026 = январь–сентябрь (оркестратор `orchestrator_m2h_t4v2*.sh`).

Режимы (docker VPS-2, пути /freqtrade/...):
  --mode reg   копии ключевых объектов v1 под `t4v2r_op_*` (регрессия IS бит-в-бит с zip v1 + OOS 2026 янв–сен): база «чемпион», вариант без ML с К3
               (докупка 0.35 / 3 + ×2/×0.5), OP A C1, топ-3 объектов фазы 5 (C6 — расширенный движок, очередь `t4v2rx`), соло tp24 c25 (лучшая голова v1).
  --mode fl    YAML Feature Lab под новые метки v2 (окно 2023–2025, маска креста каркаса, ёмкость 14) → `t4_op_<метка>`; список `t4v2/fl/fl_t4v2.tsv`.
  --mode auc   M3: непрерывный walk-forward, gate none, голова mae H {6, 12, 18, 36} → `t4v2a_op_mae<H>` (список `t4v2/m3/auc.list`).
  --mode m5    M5 инверсия (диагностика): голова mae H {18, 36} с `slveto` (отсев крестов с НАИМЕНЬШИМ предсказанным MAE), отсечь {25, 40} → `t4v2m5_*`.
  --mode m6    M6 формы MAE: mae H {6, 8, 12} × отсечь {25, 40} (score λ 0); одиночные метки `stopsurv` / `quality_mae` H {12, 24} × pred_quantile {0.25, 0.5};
               and_up tp H24 c25 × mae H {6, 12} c25 → `t4v2m6_*`.
  --mode l1    L1 одиночные метки движка: regime_persist H {24, 48}, fwd_eff H {24, 48}, quality_mfe H24, outcome_pct H48 × pred_quantile {0.25, 0.5} → `t4v2l1_*`.
Контроль всех ML-конфигов — копия базы `t4v2r_op_base` (2026 янв–сен, как у v2). Сид 42, каденция 30 (шаблон `t2_ml_template`) — проверяется при записи.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t4_gen as G  # noqa: E402  библиотека v1: ml_cfg, set_heads, latest_set, target_of, base_cfg

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/t4v2"
FL_DIR = ROOT / "analytics/feature_lab/configs"
P = "OP"
CTL = "t4v2r_op_base"
REG = {"base": "t4p1_op_e10_40_s3t6_h48", "k3": "t4ix_op_k0.35_m3_sz05", "C1": "t4p4c_op_tp24_c25_em60_C1", "C3": "t4p4c_op_tp24_c25_em60_C3",
       "s205": "t4p4_op_tp24_c25_em60_s2_0.5", "tp24": "t4p3_op_tp24_c25"}
REG_X = {"C6": "t4p4c_op_tp24_c25_em60_C6"}                      # слой regime_dcbb — только расширенный движок
# метки v2 для лабораторий: код → (модуль Target Lab, параметры); код совпадает с суффиксом набора `t4_op_<код>`
NEW_LABELS = ("mae8", "mae24", "ss12", "ss24", "rp24", "rp48", "fe24", "fe48", "mfe24", "pct48")


def frame() -> dict:
    return G.load_frames()[P]["ch"]


def target_v2(label: str, f: dict) -> dict:
    """Метка лаборатории под одиночную метку движка (паритет `check_label_parity.py --family macross2h`): ss — stopsurv, rp — regime_persist,
    fe — fwd_eff, pct — outcome_pct; mae / mfe / tp / r — как в v1 (`_m2h_t4_gen.target_of`)."""
    import re
    kind, h = re.fullmatch(r"([a-z]+)(\d+)", label).groups()
    h = int(h)
    cr = {"short": f["short"], "long": f["long"], "kind": f["kind"]}
    if kind == "ss":
        return {"module": "ma_cross_stop_survival", "params": {"horizon": h, "sl_mult": f["sl"], "mode": "margin", "clip": 6.0, "tp_mult": f["tp"], **cr}}
    if kind in ("rp", "fe"):
        return {"module": "ma_cross_path", "params": {"horizon": h, "mode": {"rp": "regime_persist", "fe": "fwd_eff"}[kind], **cr}}
    if kind == "pct":
        return {"module": "ma_cross_outcome", "params": {"horizon": h, "sl_mult": f["sl"], "tp_mult": f["tp"], "cost_frac": 0.0012, "mode": "pct", **cr}}
    return G.target_of(label, f)


def need(label: str) -> list[str]:
    s = G.latest_set(G.set_name(P, label))
    if not s:
        raise ValueError(f"нет набора {G.set_name(P, label)} — сначала --mode fl и лаборатория")
    return s


def write_batch(tag: str, sub: str, items: list[tuple[str, dict, str, str, str]], write: bool) -> None:
    """items: (имя, конфиг, контроль, блок, модель) → `t4v2/<sub>/run_queue_<tag>.tsv`, `controls_<tag>.csv`."""
    d = OUT / sub
    d.mkdir(parents=True, exist_ok=True)
    q, ctl = [], ["cfg,pair,control,block"]
    for name, c, control, blk, model in items:
        c["bot_name"] = f"MACross-2H-{name}"
        if "freqai" in c:
            fq = c["freqai"]
            fq["identifier"] = name
            assert fq["backtest_period_days"] == 30 and fq["live_retrain_hours"] == 720, f"{name}: каденция ≠ 30"
            sd = fq["model_training_parameters"]["seed"]
            assert sd == 42 or (sd in (44, 46) and name.endswith(f"_s{sd}")), f"{name}: сид {sd} (44 / 46 — только C2, имя *_s44 / *_s46)"
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        q.append(f"{tag.upper()}\tm2h/{name}\t-\t{model}\n")
        ctl.append(f"{name},{P},{control},{blk}")
    if write:
        (d / f"run_queue_{tag}.tsv").write_text("".join(q))
        (d / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
    print(f"{tag}: {len(q)} конфигов")


def mode_reg(write: bool) -> None:
    items, xitems = [], []
    for key, src in {**REG, **REG_X}.items():
        c = json.loads((CDIR / f"{src}.json").read_text())
        name = f"t4v2r{'x' if key in REG_X else ''}_op_{key}"
        model = "XGBoostMultiMACross" if "freqai" in c else "base"
        (xitems if key in REG_X else items).append((name, c, CTL, f"REG-{key}←{src}", model))
    write_batch("t4v2r", "r", items, write)
    write_batch("t4v2rx", "r", xitems, write)


def mode_fl(write: bool) -> None:
    f, rows = frame(), []
    tpl = yaml.safe_load((FL_DIR / f"{G.FL_TEMPLATE}.yaml").read_text())
    for lab in NEW_LABELS:
        name = G.set_name(P, lab)
        if G.latest_set(name):
            print(f"{name}: набор уже есть — пропуск")
            continue
        c = copy.deepcopy(tpl)
        c["name"], c["pair"], c["target"], c["mask"] = name, f"{P}/USDT:USDT", target_v2(lab, f), "ma_cross_any"
        c["timerange"], c["selection"]["final_top_n"] = G.LAB_TR[P], 14
        if write:
            (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        rows.append(f"{P}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl").mkdir(parents=True, exist_ok=True)
        (OUT / "fl" / "fl_t4v2.tsv").write_text("\n".join(rows) + ("\n" if rows else ""))
    print(f"FL fl_t4v2: {len(rows)} наборов")


def ml(name: str) -> dict:
    c = G.ml_cfg(P, frame())
    c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
    return c


def single(name: str, kind: str, H: int, label: str, pq: float) -> dict:
    """Одиночная метка движка (`macross.target`): одна колонка `&-outcome`, порог — доля отсекаемых `pred_quantile` (выше — лучше)."""
    c = ml(name)
    m, fq = c["macross"], c["freqai"]
    for k in ("gate", "score_lam", "pred_quantile_2", "head_bars"):
        m.pop(k, None)
    m.update({"target": kind, "label_bars": H, "pred_quantile": pq})
    fq.pop("macross_heads", None)
    fq["macross_head_cols"] = {"&-outcome": need(label)}
    fq["label_period_candles"] = H
    fq.setdefault("feature_parameters", {})["label_period_candles"] = H
    return c


def mode_auc(write: bool) -> None:
    names = []
    for H in (6, 12, 18, 36):
        name = f"t4v2a_op_mae{H}"
        c = ml(name)
        c["macross"]["gate"] = "none"
        G.set_heads(c, {"&-mae": need(f"mae{H}")}, 24, {"mae": H})
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        names.append(name)
    if write:
        (OUT / "m3").mkdir(parents=True, exist_ok=True)
        (OUT / "m3" / "auc.list").write_text("\n".join(names) + "\n")
    print(f"AUC (M3): {len(names)} конфигов")


def mode_m5(write: bool) -> None:
    items = []
    for H in (18, 36):
        for cut in (25, 40):
            name = f"t4v2m5_op_mae{H}_inv{cut}"
            c = ml(name)
            c["macross"].update({"gate": "slveto", "pred_quantile": round(1 - cut / 100, 4)})
            # slveto берёт ПЕРВУЮ голову (движок, `cols[0]`) и оставляет кресты с предсказанием НИЖЕ перцентиля pred_quantile (= доля пропускаемых);
            # голова mae = −MAE → остаются кресты с наибольшим предсказанным MAE, отсекаются — с наименьшим (инверсия соло A)
            G.set_heads(c, {"&-mae": need(f"mae{H}")}, H)
            items.append((name, c, CTL, f"M5-inv-mae{H}-c{cut}", "XGBoostMultiMACross"))
    write_batch("t4v2m5", "m5", items, write)


def mode_m6(write: bool) -> None:
    items = []
    for H in (6, 8, 12):
        for cut in (25, 40):
            name = f"t4v2m6_op_mae{H}_c{cut}"
            c = ml(name)
            c["macross"].update({"gate": "score", "pred_quantile": cut / 100, "score_lam": 0.0})
            G.set_heads(c, {"&-mae": need(f"mae{H}"), "&-sl": need(f"mae{H}")}, H)     # как соло A фазы 3 v1
            items.append((name, c, CTL, f"M6-mae{H}-c{cut}", "XGBoostMultiMACross"))
    for kind, code in (("stopsurv", "ss"), ("quality_mae", "mae")):
        for H in (12, 24):
            for pq in (0.25, 0.5):
                name = f"t4v2m6_op_{kind}{H}_q{int(pq * 100)}"
                items.append((name, single(name, kind, H, f"{code}{H}", pq), CTL, f"M6-{kind}{H}-q{int(pq * 100)}", "XGBoostMultiMACross"))
    for H in (6, 12):
        name = f"t4v2m6_op_D_tp24c25_mae{H}c25"
        c = ml(name)
        c["macross"].update({"gate": "and_up", "pred_quantile": 0.25, "pred_quantile_2": 0.25})
        G.set_heads(c, {"&-tp": need("tp24"), "&-mae": need(f"mae{H}")}, 24, {"mae": H})
        items.append((name, c, CTL, f"M6-andup-tp24c25-mae{H}c25", "XGBoostMultiMACross"))
    write_batch("t4v2m6", "m6", items, write)


def mode_l1(write: bool) -> None:
    items = []
    for kind, code, hs in (("regime_persist", "rp", (24, 48)), ("fwd_eff", "fe", (24, 48)), ("quality_mfe", "mfe", (24,)), ("outcome_pct", "pct", (48,))):
        for H in hs:
            for pq in (0.25, 0.5):
                name = f"t4v2l1_op_{kind}{H}_q{int(pq * 100)}"
                items.append((name, single(name, kind, H, f"{code}{H}", pq), CTL, f"L1-{kind}{H}-q{int(pq * 100)}", "XGBoostMultiMACross"))
    write_batch("t4v2l1", "l1", items, write)


def mode_l2(write: bool) -> None:
    """L2 (бриф §11.3): сочетание новой метки с рабочей головой tp H24 — только где движок умеет: голова `mfe` (= метка quality_mfe) вторым слотом `and_up`
    (tp24 c25 × mfe H24 {c25, c50}); regime_persist / fwd_eff — только одиночные метки (`macross.target`), сочетание с головой — правка движка (эскалация).
    + C2 (бриф §11.4): сиды 44 / 46 для лучшего нового варианта v2 — одиночная quality_mfe H24 q 0.5 (`t4v2l1_op_quality_mfe24_q50`)."""
    items = []
    for cut in (25, 50):
        name = f"t4v2l2_op_D_tp24c25_mfe24c{cut}"
        c = ml(name)
        c["macross"].update({"gate": "and_up", "pred_quantile": 0.25, "pred_quantile_2": cut / 100})
        G.set_heads(c, {"&-tp": need("tp24"), "&-mfe": need("mfe24")}, 24, {"mfe": 24})
        items.append((name, c, CTL, f"L2-andup-tp24c25-mfe24c{cut}", "XGBoostMultiMACross"))
    src = json.loads((CDIR / "t4v2l1_op_quality_mfe24_q50.json").read_text())
    for sd in (44, 46):
        name = f"t4v2l2_op_quality_mfe24_q50_s{sd}"
        c = copy.deepcopy(src)
        c["freqai"]["model_training_parameters"]["seed"] = sd
        c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
        items.append((name, c, CTL, f"C2-quality_mfe24_q50-seed{sd}", "XGBoostMultiMACross"))
    write_batch("t4v2l2", "l2", items, write)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["reg", "fl", "auc", "m5", "m6", "l1", "l2"])
    ap.add_argument("--tag", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    {"reg": mode_reg, "fl": mode_fl, "auc": mode_auc, "m5": mode_m5, "m6": mode_m6, "l1": mode_l1, "l2": mode_l2}[a.mode](a.write)


if __name__ == "__main__":
    main()
