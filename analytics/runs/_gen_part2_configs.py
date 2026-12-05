"""
Генератор конфигов Части 2 линии MACross (журнал MACrossFreqAI_4h_ETH_Part2.md, §2).

P-3: rank-нормировка на деньгах — 24 конфига (наборы × пороги), env MA_GEOM_NORM=rank.
P-1: победители × recency × расширенные пороги — 558 конфигов.

Пишет:
  user-data-ai/configs/macross2/<cfg>.json
  analytics/runs/run_queue_p3.tsv   (группа \t конфиг \t env)
  analytics/runs/run_queue_p1.tsv   (группа \t конфиг \t -)

Шаблон — конфиг серии Ч1 `base_q50only_weights_q50.json`; меняются только оси программы.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

BASE = Path("user-data-ai/configs/macross")
OUT = Path("user-data-ai/configs/macross2")
RUNS = Path("analytics/runs")

THRESHOLDS: list[int] = [30, 40, 50, 60, 70, 80]

# профили модели (Ч1 §3.16): default = E-1, v0 = лучший профиль серии
MTP_DEFAULT: dict = {
    "n_estimators": 500, "learning_rate": 0.04, "max_depth": 5, "min_child_weight": 15,
    "subsample": 0.85, "colsample_bytree": 0.8, "gamma": 0.05, "reg_alpha": 0.03,
    "reg_lambda": 2.0, "tree_method": "hist", "n_jobs": 2, "verbosity": 0, "seed": 42,
}
MTP_V0: dict = {
    "n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10,
    "subsample": 0.7, "colsample_bytree": 0.7, "gamma": 0, "reg_alpha": 0.5,
    "reg_lambda": 2.0, "tree_method": "hist", "n_jobs": 2, "verbosity": 0, "seed": 42,
}
BARRIERS: dict[str, tuple[float, float]] = {"b": (1.5, 3.0), "r": (2.0, 6.0)}  # base / rr30


def make(template: dict, name: str, *, fset: str, thr: int, barr: str = "b",
         prof: str = "d", half_life: int = 0, weight: int = 30,
         target: str | None = None) -> dict:
    """Один конфиг Части 2 из шаблона серии."""
    c = copy.deepcopy(template)
    c["bot_name"] = f"MACross-{name}"
    sl, tp = BARRIERS[barr]
    c["macross"]["sl_mult"], c["macross"]["tp_mult"] = sl, tp
    c["macross"]["pred_quantile"] = thr / 100.0
    if target:
        c["macross"]["target"] = target
    f = c["freqai"]
    f["identifier"] = name                      # каждому конфигу свой identifier (Ч2 §3.2 п.1)
    f["macross_feature_set"] = fset
    f["macross_sample_weight_multiplier"] = weight
    if half_life > 0:
        f["macross_recency_half_life_days"] = half_life
    f["model_training_parameters"] = copy.deepcopy(MTP_V0 if prof == "v0" else MTP_DEFAULT)
    return c


def main() -> None:
    template = json.loads((BASE / "base_q50only_weights_q50.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    q_p3: list[str] = []
    q_p1: list[str] = []

    # ── P-3: rank-нормировка, базовые оси, env-переключатель ──
    for fset in ["weights", "context", "axes", "top23"]:
        for thr in THRESHOLDS:
            name = f"p3rank_{fset}_q{thr}"
            (OUT / f"{name}.json").write_text(
                json.dumps(make(template, name, fset=fset, thr=thr), indent=2))
            q_p3.append(f"P3\t{name}\tMA_GEOM_NORM=rank")

    # ── P-1: победители × recency × пороги ──
    sets_all = ["weights", "context", "axes", "top23", "top32"]
    for barr in ["b", "r"]:
        for prof in ["d", "v0"]:
            for hl in [0, 180, 90]:
                grp = f"P1_{barr}_{prof}_h{hl}"
                for fset in sets_all:
                    for thr in THRESHOLDS:
                        name = f"p1_{barr}_{prof}_h{hl}_w30_{fset}_q{thr}"
                        (OUT / f"{name}.json").write_text(json.dumps(make(
                            template, name, fset=fset, thr=thr, barr=barr,
                            prof=prof, half_life=hl), indent=2))
                        q_p1.append(f"{grp}\t{name}\t-")

    # большие наборы дополнительно при весе ×10 (бюджет: N_eff 917 → ~40 набл./признак)
    for barr in ["b", "r"]:
        for prof in ["d", "v0"]:
            for hl in [0, 180, 90]:
                grp = f"P1w10_{barr}_{prof}_h{hl}"
                for fset in ["top23", "top32"]:
                    for thr in THRESHOLDS:
                        name = f"p1_{barr}_{prof}_h{hl}_w10_{fset}_q{thr}"
                        (OUT / f"{name}.json").write_text(json.dumps(make(
                            template, name, fset=fset, thr=thr, barr=barr,
                            prof=prof, half_life=hl, weight=10), indent=2))
                        q_p1.append(f"{grp}\t{name}\t-")

    # ячейка stopsurv: лучший по устойчивости таргет серии (28/28 конфигураций в плюсе)
    for hl in [0, 180, 90]:
        grp = f"P1s_h{hl}"
        for fset in ["event_core", "weights", "context"]:
            for thr in THRESHOLDS:
                name = f"p1s_h{hl}_{fset}_q{thr}"
                (OUT / f"{name}.json").write_text(json.dumps(make(
                    template, name, fset=fset, thr=thr, half_life=hl,
                    target="stopsurv"), indent=2))
                q_p1.append(f"{grp}\t{name}\t-")

    (RUNS / "run_queue_p3.tsv").write_text("\n".join(q_p3) + "\n")
    (RUNS / "run_queue_p1.tsv").write_text("\n".join(q_p1) + "\n")
    print(f"конфигов P-3: {len(q_p3)} · P-1: {len(q_p1)} · всего файлов: {len(q_p3) + len(q_p1)}")
    print(f"прогонов: P-3 {len(q_p3) * 4} · P-1 {len(q_p1) * 4}")


if __name__ == "__main__":
    main()


def gen_p5() -> None:
    """P-5: малые наборы по итогам реверс-инжиниринга (журнал Ч2 §2.7).

    Оси: 5 наборов × 6 порогов. Барьеры база, профиль default, вес ×30, без recency —
    чтобы отличие от уже измеренного было ТОЛЬКО в составе признаков.
    Блоки: geometry+ext+context (наборы содержат признаки из ma_geometry_ext).
    """
    import json as _json
    template = _json.loads((BASE / "base_q50only_weights_q50.json").read_text())
    OUT.mkdir(parents=True, exist_ok=True)
    q: list[str] = []
    for fset in ["rev3_wf", "rev4_wf", "rev4_stable", "rev4_insample", "rev4_cross"]:
        for thr in THRESHOLDS:
            name = f"p5_{fset}_q{thr}"
            c = make(template, name, fset=fset, thr=thr)
            c["freqai"]["macross_feature_blocks"] = ["geometry", "ext", "context"]
            (OUT / f"{name}.json").write_text(_json.dumps(c, indent=2))
            q.append(f"P5\t{name}\t-")
    (RUNS / "run_queue_p5.tsv").write_text("\n".join(q) + "\n")
    print(f"P-5: конфигов {len(q)} · прогонов {len(q) * 4}")
