"""
Генератор батча №3 Части 2 (журнал MACrossFreqAI_4h_ETH_Part2.md §2.9, запуск §4.10).

Состав (порядок = приоритет §2.9, утверждён пользователем 2026-08-17):
  P-11a — плацебо-контроль win6: 30 случайных шестёрок rnd6_* × q30 (каркас = win6)
  P-11b — σ_run по сидам: win6 q30/q40 и оба cw-лидера P-2 × сиды 43–46
  P-7   — ансамбль × win6: подачи ww/wA/wB × гейты and2 (мягкая сетка) + score
  P-8   — ансамбль × лучшие оси P-1: подачи cw/ct × барьеры rr30 × профиль v0

Очередь 4 колонки: группа \t конфиг \t env \t модель ("-" = дефолт оркестратора).
Запуск:  cd /home/dev/trade && python3 analytics/runs/_gen_batch3_configs.py
"""
from __future__ import annotations

import copy
import json
import re
from pathlib import Path

BASE = Path("user-data-ai/configs/macross")
OUT = Path("user-data-ai/configs/macross2")
RUNS = Path("analytics/runs")
ENGINE = Path("user-data-ai/strategies_macross/MACrossFreqAI_4h.py")

REG = "XGBoostRegressorMACross"
MULTI = "XGBoostMultiMACross"
BLOCKS_EXT = ["geometry", "ext", "context"]

# профиль v0 — лучший профиль серии Ч1 и P-1
MTP_V0: dict = {
    "n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10,
    "subsample": 0.7, "colsample_bytree": 0.7, "gamma": 0, "reg_alpha": 0.5,
    "reg_lambda": 2.0, "tree_method": "hist", "n_jobs": 2, "verbosity": 0, "seed": 42,
}


def feature_sets() -> dict[str, list[str]]:
    """FEATURE_SETS движка текстом (вне контейнера freqtrade не импортируется)."""
    src = ENGINE.read_text()
    frag = re.search(r'(G, C = .*?# ── КОНЕЦ FEATURE_SETS ──)', src, re.S).group(1)
    ns: dict = {}
    exec(frag.replace('FEATURE_SETS: dict[str, list[str]] =', 'FEATURE_SETS ='), ns)
    return ns["FEATURE_SETS"]


FS = feature_sets()


def hc(fset: str) -> list[str]:
    """Колонки признаков головы, как их видит модель (`%-` префикс)."""
    return [f"%-{c}" for c in FS[fset]]


def base_cfg(name: str) -> dict:
    c = json.loads((BASE / "base_q50only_weights_q50.json").read_text())
    c["bot_name"] = f"MACross-{name}"
    c["freqai"]["identifier"] = name
    return c


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    q: list[str] = []

    # ── P-11a: плацебо-шестёрки. Каркас 1:1 с win6 q30 (блоки ext, q30, ×30, default) ──
    for i in range(30):
        name = f"p11a_rnd6_{i:02d}_q30"
        c = base_cfg(name)
        c["macross"]["pred_quantile"] = 0.30
        c["freqai"]["macross_feature_set"] = f"rnd6_{i:02d}"
        c["freqai"]["macross_feature_blocks"] = BLOCKS_EXT
        (OUT / f"{name}.json").write_text(json.dumps(c, indent=2))
        q.append(f"P11A\t{name}\t-\t{REG}")

    # ── P-11b: сиды 43–46 для четырёх ключевых конфигураций (сид 42 уже измерен) ──
    for src_name, model in [("p6_win6_q30", REG), ("p6_win6_q40", REG),
                            ("p2a_cw_t60_l70", MULTI), ("p2c_cw_l20_q80", MULTI)]:
        for seed in (43, 44, 45, 46):
            name = f"p11b_{src_name}_s{seed}"
            c = json.loads((OUT / f"{src_name}.json").read_text())
            c["bot_name"] = f"MACross-{name}"
            c["freqai"]["identifier"] = name
            c["freqai"]["model_training_parameters"]["seed"] = seed
            (OUT / f"{name}.json").write_text(json.dumps(c, indent=2))
            q.append(f"P11B\t{name}\t-\t{model}")

    # ── P-7: ансамбль × win6, барьеры база (изолируем эффект набора) ──
    # подачи: ww (обе головы win6) · wA (tp←win6, sl←weights) · wB (tp←win6, sl←context)
    feeds: list[tuple[str, str, tuple[str, str] | None]] = [
        ("ww", "win6", None),
        ("wA", "win6_weights", ("win6", "weights")),
        ("wB", "win6_context", ("win6", "context")),
    ]
    for tag, fset, split in feeds:
        common = dict(fset=fset, split=split)
        # and2 — МЯГКАЯ сетка (урок P-2: жёсткая резала объём до 6–16 сделок/год)
        for t1 in (30, 40, 50):
            for t2 in (50, 70):
                name = f"p7_{tag}_a_t{t1}_l{t2}"
                q.append(f"P7\t{name}\t-\t{MULTI}")
                _write_ens(name, gate="and2", q1=t1, q2=t2, **common)
        # score
        for lam in (0.5, 1.0, 2.0):
            for thr in (30, 40, 50, 60, 70, 80):
                name = f"p7_{tag}_c_l{str(lam).replace('.', '')}_q{thr}"
                q.append(f"P7\t{name}\t-\t{MULTI}")
                _write_ens(name, gate="score", q1=thr, lam=lam, **common)

    # ── P-8: лучшие оси P-1 на ансамбле: rr30 + v0, подачи cw и ct ──
    for tag, fset, split in [("cw", "top23", ("context", "weights")),
                             ("ct", "context", None)]:
        common = dict(fset=fset, split=split, rr30=True, v0=True)
        for lam in (1.0, 2.0):
            for thr in (30, 40, 50, 60, 70, 80):
                name = f"p8_{tag}_c_l{str(lam).replace('.', '')}_q{thr}"
                q.append(f"P8\t{name}\t-\t{MULTI}")
                _write_ens(name, gate="score", q1=thr, lam=lam, **common)
        for t1 in (50, 60):
            name = f"p8_{tag}_a_t{t1}_l70"
            q.append(f"P8\t{name}\t-\t{MULTI}")
            _write_ens(name, gate="and2", q1=t1, q2=70, **common)

    (RUNS / "run_queue_b3.tsv").write_text("\n".join(q) + "\n")
    by: dict[str, int] = {}
    for line in q:
        by[line.split("\t")[0]] = by.get(line.split("\t")[0], 0) + 1
    print(" · ".join(f"{k}: {v}" for k, v in sorted(by.items())))
    print(f"итого {len(q)} конфигураций · {len(q) * 4} прогонов")


def _write_ens(name: str, *, gate: str, q1: int, q2: int = 50, lam: float = 1.0,
               fset: str, split: tuple[str, str] | None, rr30: bool = False,
               v0: bool = False) -> None:
    """Конфиг двухголового ансамбля (головы tp/sl)."""
    c = base_cfg(name)
    m = c["macross"]
    m["pred_quantile"] = q1 / 100.0
    m["gate"] = gate
    if gate == "and2":
        m["pred_quantile_2"] = q2 / 100.0
    if gate == "score":
        m["score_lam"] = lam
    if rr30:
        m["sl_mult"], m["tp_mult"] = 2.0, 6.0
    f = c["freqai"]
    f["macross_heads"] = ["tp", "sl"]
    f["macross_feature_set"] = fset
    f["macross_feature_blocks"] = BLOCKS_EXT
    if split:
        f["macross_head_cols"] = {"&-tp": hc(split[0]), "&-sl": hc(split[1])}
    if v0:
        f["model_training_parameters"] = copy.deepcopy(MTP_V0)
    (OUT / f"{name}.json").write_text(json.dumps(c, indent=2))


if __name__ == "__main__":
    main()
