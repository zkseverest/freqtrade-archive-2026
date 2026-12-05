"""
Генератор конфигов ветки XLM VolState (бриф `agent/factory/briefs/XLM_vol_state_2026-08.md`).

Использование: python3 analytics/runs/_gen_xvg.py <батч>
  xvg0 — регрессия механики (бриф §5.A1): референс с42 (флаги выкл), контроль «флаги вкл /
         гейт выкл» (+ лог VOLSTATE для паритета vol_rank), база и база с флагом
         (`startup_candle_count` 2300 — иначе окно ранга 365д не набирается, тест 2026-08-25).
  xvg1 — L1 (бриф §4): лонг-гейт T ∈ {0.75, 0.80, 0.85, 0.90} × сиды 42/44/46; контроли при
         T=0.80: шорт-гейт, гейт обоих направлений; база с лонг-гейтом T=0.80.
         Очередь `run_queue_xvg1.tsv` — IS (все узлы), `run_queue_xvg1p.tsv` — периоды
         2021/2022/2026 (только узлы T=0.80 и база).

Каркас: лайт q80×trailc1, референс `xlm_fc/xfc0_ref_v_q80_tc1_s42.json` (= mp5_xlm520_v_q80_tc1,
воспроизведён 570.8 в Ит.0 пилота); база `xlm_fc/xfc0_base_trailc1.json`.
Выход: user-data-ai/configs/pairs/xlm_vg/<батч>_*.json + run_queue_<батч>.tsv
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Optional

ROOT = Path("/home/dev/trade")
FC_DIR = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc"
OUT_DIR = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_vg"
REF = FC_DIR / "xfc0_ref_v_q80_tc1_s42.json"
BASE = FC_DIR / "xfc0_base_trailc1.json"
MODEL = "XGBoostMultiMACross"
SEEDS = (42, 44, 46)
STARTUP_BASE_VS = 2300           # vol_state.STARTUP_BARS: окно 2190 + ATR 14 + запас


def vol_state(gate_long: Optional[float] = None, gate_short: Optional[float] = None, **extra: object) -> dict:
    """Секция `macross.vol_state` (флаг включён, лог входов включён); extra — ключи L3 (veto_*)."""
    sec: dict = {"enabled": True, "gate_long": gate_long, "gate_short": gate_short, "log_entries": True}
    sec.update(extra)
    return sec


def ml_cfg(batch: str, name: str, seed: int, vs: Optional[dict] = None,
           regime: Optional[dict] = None) -> str:
    """Конфиг лайт-конструкции: свой identifier/bot_name, сид, секции флагов."""
    cfg = copy.deepcopy(json.loads(REF.read_text()))
    full = f"{batch}_{name}_s{seed}"
    cfg["bot_name"] = f"MACross-{batch.upper()}-{name}_s{seed}"
    cfg["freqai"]["identifier"] = full
    cfg["freqai"]["model_training_parameters"]["seed"] = seed
    if vs is not None:
        cfg["macross"]["vol_state"] = vs
    if regime is not None:
        cfg["macross"]["regime"] = regime
    (OUT_DIR / f"{full}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return full


def base_cfg(batch: str, name: str, vs: Optional[dict] = None) -> str:
    """Конфиг базы без ML; с флагом — увеличенный прогрев под окно ранга."""
    cfg = copy.deepcopy(json.loads(BASE.read_text()))
    full = f"{batch}_{name}"
    cfg["bot_name"] = f"MACross-{batch.upper()}-{name}"
    if vs is not None:
        cfg["macross"]["vol_state"] = vs
        cfg["startup_candle_count"] = STARTUP_BASE_VS
    (OUT_DIR / f"{full}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return full


def write_queue(fname: str, rows: list[tuple[str, str, str]]) -> None:
    """Очередь оркестратора: группа \\t конфиг \\t env \\t модель."""
    lines = [f"{g}\t{c}\t-\t{m}" for g, c, m in rows]
    (OUT_DIR / fname).write_text("\n".join(lines) + "\n")
    print(f"{fname}: {len(rows)} конфигов")


def gen_xvg0() -> None:
    rows = [
        ("ref", ml_cfg("xvg0", "ref", 42), MODEL),
        ("ref", ml_cfg("xvg0", "refvs", 42, vs=vol_state()), MODEL),
        ("ref", base_cfg("xvg0", "base"), "base"),
        ("ref", base_cfg("xvg0", "basevs", vs=vol_state()), "base"),
    ]
    write_queue("run_queue_xvg0.tsv", rows)


def gen_xvg1() -> None:
    is_rows: list[tuple[str, str, str]] = []
    p_rows: list[tuple[str, str, str]] = []
    for t in (0.75, 0.80, 0.85, 0.90):
        tag = f"L{int(round(t * 100))}"
        for s in SEEDS:
            name = ml_cfg("xvg1", tag, s, vs=vol_state(gate_long=t))
            is_rows.append(("long", name, MODEL))
            if t == 0.80:
                p_rows.append(("long", name, MODEL))
    for s in SEEDS:                                   # контроли при T=0.80
        n1 = ml_cfg("xvg1", "S80", s, vs=vol_state(gate_short=0.80))
        n2 = ml_cfg("xvg1", "B80", s, vs=vol_state(gate_long=0.80, gate_short=0.80))
        is_rows += [("ctrl", n1, MODEL), ("ctrl", n2, MODEL)]
        p_rows += [("ctrl", n1, MODEL), ("ctrl", n2, MODEL)]
    nb = base_cfg("xvg1", "baseL80", vs=vol_state(gate_long=0.80))
    is_rows.append(("base", nb, "base"))
    p_rows.append(("base", nb, "base"))
    write_queue("run_queue_xvg1.tsv", is_rows)
    write_queue("run_queue_xvg1p.tsv", p_rows)


REGIME_DIR_VPS = "/freqtrade/user_data/configs/regime"     # смонтированный configs/regime на VPS-2


def regime(file_tag: str, gate_p: Optional[float] = None, feature: bool = False,
           weight_mode: str = "", **kw: object) -> dict:
    """Секция `macross.regime`: внешняя колонка детектора `<file_tag>.csv` (date, regime_bad_prob)."""
    sec: dict = {"enabled": True, "file": f"{REGIME_DIR_VPS}/{file_tag}.csv", "gate_p": gate_p,
                 "feature": feature, "feature_fill": 0.5, "weight_mode": weight_mode,
                 "weight_floor": 0.1, "weight_bw": 0.5}
    sec.update(kw)
    return sec


def gen_xvg2(dets: list[str], pgrid: tuple[float, ...] = (0.5, 0.6, 0.7), batch: str = "xvg2") -> None:
    """
    L2.5-а (бриф §4): гейт «не входить при regime_bad_prob > p» для каждого детектора из `dets`
    (теги файлов в configs/regime/, напр. `A_k10_all` и контроль `A_k10_all_volrank`) × p × сиды.
    Очередь IS = все; очередь периодов (`xvg2p`, только 2026 — в 2021/2022 детектора нет: NaN = гейт
    не срабатывает, прогон тождественен референсу).
    """
    is_rows: list[tuple[str, str, str]] = []
    p_rows: list[tuple[str, str, str]] = []
    for det in dets:
        grp = "ctrl" if det.endswith("_volrank") else "det"
        short = det.replace("_all", "").replace("_volrank", "V").replace("_pf", "")
        for p in pgrid:
            tag = f"{short}p{int(round(p * 100))}"
            for s in SEEDS:
                # vol_state без гейта = бит-в-бит нейтрален (Ит.0), но даёт лог VOLSTATE с `rb=` по крестам
                name = ml_cfg(batch, tag, s, vs=vol_state(), regime=regime(det, gate_p=p))
                is_rows.append((grp, name, MODEL))
                p_rows.append((grp, name, MODEL))
    write_queue(f"run_queue_{batch}.tsv", is_rows)
    write_queue(f"run_queue_{batch}p.tsv", p_rows)


def gen_xvg4(dets: list[str], batch: str = "xvg4") -> None:
    """
    L2.5-б (бриф §4): выход детектора как (F) `%-`признак основной модели (добавляется в
    `macross_head_cols["&-sl"]`, NaN → feature_fill 0.5) и как множитель веса обучения:
    (WL) linear w = max(0.1, 1 − prob), (WK) kernel w = max(0.1, exp(−(prob/0.5)²)). Гейта нет.
    Очереди: IS (все) и 2026 (все).
    """
    is_rows: list[tuple[str, str, str]] = []
    p_rows: list[tuple[str, str, str]] = []
    for det in dets:
        short = det.replace("_all", "").replace("_volrank", "V").replace("_pf", "")
        variants = {
            "F": regime(det, gate_p=None, feature=True),
            "WL": regime(det, gate_p=None, weight_mode="linear"),
            "WK": regime(det, gate_p=None, weight_mode="kernel"),
        }
        for vname, sec in variants.items():
            for s in SEEDS:
                cfg_name = f"{short}{vname}"
                name = ml_cfg(batch, cfg_name, s, vs=vol_state(), regime=sec)
                if vname == "F":                     # признак должен попасть в голову явно
                    path = OUT_DIR / f"{name}.json"
                    cfg = json.loads(path.read_text())
                    cfg["freqai"]["macross_head_cols"]["&-sl"].append("%-regime_bad_prob")
                    path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
                is_rows.append((vname, name, MODEL))
                p_rows.append((vname, name, MODEL))
    write_queue(f"run_queue_{batch}.tsv", is_rows)
    write_queue(f"run_queue_{batch}p.tsv", p_rows)


def gen_xvg5(dets: list[str], pgrid: tuple[float, ...] = (0.5, 0.6, 0.7), batch: str = "xvg5") -> None:
    """
    L2.5-в (бриф §4): раздельная модель на «хорошем» состоянии — жёсткий синтетический набор:
    бары с regime_bad_prob > p исключаются из обучения (weight_mode hard, weight_p = p) И торговля
    только в «хорошем» состоянии (gate_p = p). Узлы p × колонки × сиды; очереди IS и 2026.
    """
    is_rows: list[tuple[str, str, str]] = []
    p_rows: list[tuple[str, str, str]] = []
    for det in dets:
        short = det.replace("_all", "").replace("_volrank", "V").replace("_pf", "")
        for p in pgrid:
            tag = f"{short}H{int(round(p * 100))}"
            for s in SEEDS:
                sec = regime(det, gate_p=p, weight_mode="hard", weight_p=p)
                name = ml_cfg(batch, tag, s, vs=vol_state(), regime=sec)
                is_rows.append(("hard", name, MODEL))
                p_rows.append(("hard", name, MODEL))
    write_queue(f"run_queue_{batch}.tsv", is_rows)
    write_queue(f"run_queue_{batch}p.tsv", p_rows)


QGRID = (0.7, 0.8, 0.9)


def gen_xvg6(batch: str = "xvg6") -> None:
    """
    L3 (бриф §4): порог вето по состоянию — q_low / q_high ∈ {70, 80, 90} (узел (80, 80) = база,
    включён как регрессия) на победителях (а): база L80 (лонг-гейт vol_rank>0.80) и база D60
    (гейт d30V p>0.6); состояние — vol_rank < 0.5 (обе базы) и, для D60, по детектору (prob > 0.6).
    """
    is_rows: list[tuple[str, str, str]] = []
    p_rows: list[tuple[str, str, str]] = []
    bases = {
        "L80v": (dict(gate_long=0.80), None, "vol_rank"),
        "D60v": (dict(), regime("A_d30_all_volrank", gate_p=0.6), "vol_rank"),
        "D60r": (dict(), regime("A_d30_all_volrank", gate_p=0.6), "regime"),
    }
    for bname, (vs_kw, rg, mode) in bases.items():
        for ql in QGRID:
            for qh in QGRID:
                tag = f"{bname}q{int(ql * 100)}{int(qh * 100)}"
                grp = "reg" if (ql == 0.8 and qh == 0.8) else bname
                for s in SEEDS:
                    if grp == "reg" and s != 42:
                        continue                     # регрессия — только сид 42
                    vs = vol_state(**vs_kw)
                    vs.update({"veto_q_low": ql, "veto_q_high": qh, "veto_state": mode,
                               "veto_split": 0.5, "veto_p": 0.6})
                    name = ml_cfg(batch, tag, s, vs=vs, regime=rg)
                    is_rows.append((grp, name, MODEL))
                    if grp != "reg":
                        p_rows.append((grp, name, MODEL))
    write_queue(f"run_queue_{batch}.tsv", is_rows)
    write_queue(f"run_queue_{batch}p.tsv", p_rows)


def gen_xvg7(batch: str = "xvg7") -> None:
    """
    Финалист (бриф §6.9) для баз, прошедших A2/A3/A4 на IS: L80 (лонг-гейт vol_rank>0.80) и D60
    (гейт d30V p>0.6). Очереди: `xvg7` — сиды 43/45 (6 лет: YEARS задаёт запуск), `xvg7e` — ансамбль
    k=3 тройками сидов 42/44/46 (IS), `xvg7j` — те же базовые конфиги сидов 42/44/46 для джиттера
    таймрейнджа (SHIFT=±1, SUFFIX=_jp/_jm; IS).
    """
    bases = {"L80": (dict(gate_long=0.80), None), "D60": (dict(), regime("A_d30_all_volrank", gate_p=0.6)),
             # L3-узел на базе L1 (Ит.8: риск-путь 3/3): вето q 0.70 при vol_rank<0.5, 0.80 иначе
             "L80q7080": (dict(gate_long=0.80, veto_q_low=0.7, veto_q_high=0.8, veto_state="vol_rank",
                               veto_split=0.5), None)}
    q_seeds: list[tuple[str, str, str]] = []
    q_ens: list[tuple[str, str, str]] = []
    q_jit: list[tuple[str, str, str]] = []
    for bname, (vs_kw, rg) in bases.items():
        for s in (43, 45):
            q_seeds.append((bname, ml_cfg(batch, bname, s, vs=vol_state(**vs_kw), regime=rg), MODEL))
        for s in SEEDS:
            name = ml_cfg(batch, f"{bname}e3", s, vs=vol_state(**vs_kw), regime=rg)
            path = OUT_DIR / f"{name}.json"
            cfg = json.loads(path.read_text())
            cfg["freqai"]["model_training_parameters"]["seed_ensemble_k"] = 3
            path.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
            q_ens.append((bname, name, MODEL))
            q_jit.append((bname, ml_cfg(batch, f"{bname}j", s, vs=vol_state(**vs_kw), regime=rg), MODEL))
    write_queue(f"run_queue_{batch}.tsv", q_seeds)
    write_queue(f"run_queue_{batch}e.tsv", q_ens)
    write_queue(f"run_queue_{batch}j.tsv", q_jit)


def gen_xvg8(batch: str = "xvg8") -> None:
    """
    D60 на 2022 (запрос пользователя 2026-08-26): детектор `A_d30_all_2022_volrank` — та же
    1-признаковая модель vol_rank на разметке A_d30_pf, для 2022 обучена только на 2021
    (`_xvg_l2_detector.py --from-year 2022`); строки 2023–2026 тождественны `A_d30_all_volrank`.
    Гейт p>0.6, сиды 42/44/46. Очередь одна — запуск с YEARS=2022. 2021 детектором не покрывается:
    сделок стратегии до 2021-03 нет (обучение 365 д от начала данных 2020-01-20) → меток нет.
    """
    rows: list[tuple[str, str, str]] = []
    for s in SEEDS:
        rows.append(("D60", ml_cfg(batch, "D60y22", s, vs=vol_state(),
                                   regime=regime("A_d30_all_2022_volrank", gate_p=0.6)), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_xvg9(batch: str = "xvg9") -> None:
    """
    D60 с метками базы (запрос пользователя 2026-08-26): детектор обучен на провальных 30-дневных окнах
    сделок БАЗЫ без ML (`base_A_d30_pf`), применяется гейтом p>0.6 на лайт-конструкции. Годы 2022–2026
    (expanding: 2022 ← база 2021, …), YEARS задаётся при запуске. Узлы: D60b — 1-признаковая модель
    vol_rank (= метод D60), D60bC — композит 130 признаков (контроль). Сиды 42/44/46.
    """
    rows: list[tuple[str, str, str]] = []
    nodes = {"D60b": "base_A_d30_all_2022_volrank", "D60bC": "base_A_d30_all_2022"}
    for tag, det in nodes.items():
        for s in SEEDS:
            rows.append((tag, ml_cfg(batch, tag, s, vs=vol_state(), regime=regime(det, gate_p=0.6)), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_xvg10(batch: str = "xvg10") -> None:
    """
    Журнал §9 шаг A (P9): D60 с детектором в боевой каденции. Узлы: Em (expanding, ежемесячно),
    R365m (окно 365 д, ежемесячно), R365w (окно 365 д, каждые 7 д = паритет 365/7) × {V = vol_rank-модель
    (метод D60), C = композит 130 признаков (контроль)}; гейт p>0.6; только сид 42 (скрин по протоколу
    2026-08-26), годы 2022–2026 при запуске (гейт — по IS 2023–25).
    """
    rows: list[tuple[str, str, str]] = []
    for cad in ("Em", "R365m", "R365w"):
        for kind, suffix in (("V", "_volrank"), ("C", "")):
            det = f"A_d30_{cad}{suffix}"
            rows.append((cad, ml_cfg(batch, f"{cad}{kind}", 42, vs=vol_state(), regime=regime(det, gate_p=0.6)), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_xvg11(batch: str = "xvg11", n_pockets: int = 5) -> None:
    """
    Журнал §9 шаг B (P7→P8): гейт «не входить в кармане» по правилам-карманам `pocket_<k>.csv`
    (флаг 1/0 по walk-forward порогам, годы без правила = NaN → гейт молчит), gate_p 0.5, сид 42.
    Годы 2023–2026 при запуске (в 2021–2022 карманов нет).
    """
    rows: list[tuple[str, str, str]] = []
    for k in range(1, n_pockets + 1):
        rows.append(("pocket", ml_cfg(batch, f"P{k}", 42, vs=vol_state(), regime=regime(f"pocket_{k}", gate_p=0.5)), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_xvg13(batch: str = "xvg13") -> None:
    """
    Порог гейта под ежемесячным детектором EmV (запрос пользователя 2026-08-26): p ∈ {0.5, 0.7}
    (p 0.6 = xvg10_EmV_s42), сид 42, годы 2022–2026 при запуске (гейт — IS 2023–25).
    """
    rows: list[tuple[str, str, str]] = []
    for p in (0.5, 0.7):
        tag = f"EmVp{int(round(p * 100))}"
        rows.append(("EmV", ml_cfg(batch, tag, 42, vs=vol_state(), regime=regime("A_d30_Em_volrank", gate_p=p)), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_seeds(batch: str, src_batch: str, nodes: list[str], seeds: tuple[int, ...] = (44, 46)) -> None:
    """
    Подтверждение топ-узлов на дополнительных сидах (протокол 2026-08-26: сид 42 → топ-3 → 44/46):
    копирует конфиг `<src_batch>_<узел>_s42.json` в `<batch>_<узел>_s<сид>.json`, меняя сид/identifier/bot_name.
    """
    rows: list[tuple[str, str, str]] = []
    for node in nodes:
        src = OUT_DIR / f"{src_batch}_{node}_s42.json"
        cfg0 = json.loads(src.read_text())
        for s in seeds:
            cfg = copy.deepcopy(cfg0)
            full = f"{batch}_{node}_s{s}"
            cfg["bot_name"] = f"MACross-{batch.upper()}-{node}_s{s}"
            cfg["freqai"]["identifier"] = full
            cfg["freqai"]["model_training_parameters"]["seed"] = s
            (OUT_DIR / f"{full}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
            rows.append((node, full, MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    batch = sys.argv[1] if len(sys.argv) > 1 else "xvg0"
    if batch == "xvg10":
        gen_xvg10(batch)
        return
    if batch == "xvg11":
        gen_xvg11(batch)
        return
    if batch == "xvg13":
        gen_xvg13(batch)
        return
    if batch == "seeds":                          # python3 _gen_xvg.py seeds <новый батч> <исходный батч> <узел,узел,...>
        gen_seeds(sys.argv[2], sys.argv[3], sys.argv[4].split(","))
        return
    if batch == "xvg9":
        gen_xvg9(batch)
        return
    if batch == "xvg8":
        gen_xvg8(batch)
        return
    if batch == "xvg7":
        gen_xvg7(batch)
        return
    if batch == "xvg6":
        gen_xvg6(batch)
        return
    if batch == "xvg5":
        dets = sys.argv[2].split(",") if len(sys.argv) > 2 else ["A_d30_all_volrank", "A_k10_all"]
        gen_xvg5(dets, batch=batch)
        return
    if batch == "xvg4":
        dets = sys.argv[2].split(",") if len(sys.argv) > 2 else ["A_d30_all_volrank", "A_k10_all"]
        gen_xvg4(dets, batch=batch)
        return
    if batch in ("xvg2", "xvg3"):                 # xvg2 = H-A детекторы, xvg3 = H-B (те же узлы)
        dets = sys.argv[2].split(",") if len(sys.argv) > 2 else ["A_k10_all", "A_k10_all_volrank"]
        pgrid = tuple(float(x) for x in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.5, 0.6, 0.7)
        gen_xvg2(dets, pgrid, batch=batch)
        return
    {"xvg0": gen_xvg0, "xvg1": gen_xvg1}[batch]()


if __name__ == "__main__":
    main()
