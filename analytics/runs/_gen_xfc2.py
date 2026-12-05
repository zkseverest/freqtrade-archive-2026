"""
Генератор Итерации 2 фабрики XLM (бриф §4.H3 + §5.A1 плацебо-контроль):
  • placebo14 — 30 случайных наборов по 14 признаков из полного пула 129 (контроль размера:
    положение референса weights-14 с42 в распределении случайных наборов ТОГО ЖЕ размера);
  • h3 — lean-наборы из permutation-важности (`analytics/runs/xlm_fc/perm14_it2/`):
    strict (падение AUC > 0 во всех IS-годах), soft (≥2 из 3 лет), top2 (два лидера по
    среднему падению — крайняя точка чистки);
  • placebo_k — по 30 случайных наборов размера каждого lean-набора (Ч2 P-11a).
Каркас: лайт q80×trailc1, референс mp5_xlm520_v_q80_tc1, сид 42, IS-3г (годы задаёт оркестратор).
Механизм набора: без `macross_feature_set`, блоки [geometry, ext, context], список в
`macross_head_cols["&-sl"]` (проверен в Итерации 0).
Выход: user-data-ai/configs/pairs/xlm_fc/xfc2_*.json + run_queue_xfc2.tsv + _xfc2_sets.json
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/home/dev/trade")
CFG_DIR = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc"
REF = CFG_DIR / "_ref_mp5_xlm520_v_q80_tc1.json"
POOL_CSV = ROOT / "analytics" / "runs" / "xlm_fc" / "win6_it1" / "auc_by_year.csv"
PERM_DIR = ROOT / "analytics" / "runs" / "xlm_fc" / "perm14_it2"
MODEL = "XGBoostMultiMACross"
N_RANDOM = 30
MIN_LEAN = 2


def mk(base: dict, name: str, sl_cols: list[str]) -> None:
    """Конфиг лайт-конструкции с заданной sl-головой; свой identifier и bot_name."""
    cfg = copy.deepcopy(base)
    cfg["bot_name"] = f"MACross-XFC2-{name}"
    cfg["freqai"]["identifier"] = name
    cfg["freqai"].pop("macross_feature_set", None)
    cfg["freqai"]["macross_feature_blocks"] = ["geometry", "ext", "context"]
    cfg["freqai"]["macross_heads"] = ["sl"]
    cfg["freqai"]["macross_head_cols"] = {"&-sl": sl_cols}
    (CFG_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))


def random_sets(pool: list[str], k: int, n: int, seed: int) -> dict[str, list[str]]:
    """n случайных наборов размера k из пула (без повторов внутри набора)."""
    rng = np.random.default_rng(seed)
    return {f"rnd{k}_{i:02d}": sorted(rng.choice(pool, size=k, replace=False).tolist()) for i in range(n)}


def main() -> None:
    base = json.loads(REF.read_text())
    pool: list[str] = pd.read_csv(POOL_CSV).feature.tolist()
    lean = json.loads((PERM_DIR / "lean.json").read_text())
    perm = pd.read_csv(PERM_DIR / "perm_by_year.csv").sort_values("drop_mean", ascending=False)
    candidates: dict[str, list[str]] = {
        "s": lean["lean_strict"],
        "f": lean["lean_soft"],
        "t": [f"%-{c}" for c in perm.feature.head(2).tolist()],
    }
    q: list[str] = []
    sets_log: dict[str, list[str]] = {}

    # placebo14 — контроль размера (сид генератора 13 ≠ 11 у rnd4 Итерации 1)
    for key, cols in random_sets(pool, 14, N_RANDOM, 13).items():
        name = f"xfc2_{key}_v_q80_tc1_s42"
        mk(base, name, [f"%-{c}" for c in cols])
        sets_log[name] = cols
        q.append(f"placebo14\t{name}\t-\t{MODEL}")

    # h3 — lean-наборы + плацебо своего размера (один плацебо-блок на размер)
    seen_k: set[int] = set()
    seen_sets: set[tuple[str, ...]] = set()
    for tag, cols in candidates.items():
        k = len(cols)
        if k < MIN_LEAN:
            print(f"lean-{tag}: {k} признаков < {MIN_LEAN} — конфиг не создаётся")
            continue
        key_t = tuple(sorted(cols))
        if key_t in seen_sets:
            print(f"lean-{tag}: совпадает с уже созданным набором — пропуск")
            continue
        seen_sets.add(key_t)
        name = f"xfc2_lean{k}{tag}_v_q80_tc1_s42"
        mk(base, name, cols)
        sets_log[name] = [c[2:] for c in cols]
        q.append(f"h3\t{name}\t-\t{MODEL}")
        if k not in seen_k and k != 14:
            seen_k.add(k)
            for key, rc in random_sets(pool, k, N_RANDOM, 17 + k).items():
                rname = f"xfc2_{key}_v_q80_tc1_s42"
                mk(base, rname, [f"%-{c}" for c in rc])
                sets_log[rname] = rc
                q.append(f"placebo{k}\t{rname}\t-\t{MODEL}")

    (CFG_DIR / "run_queue_xfc2.tsv").write_text("\n".join(q) + "\n")
    (CFG_DIR / "_xfc2_sets.json").write_text(json.dumps(sets_log, ensure_ascii=False, indent=1))
    groups = pd.Series([line.split("\t")[0] for line in q]).value_counts().to_dict()
    print(f"конфигов: {len(q)} · группы {groups} · пул {len(pool)} · lean: "
          + ", ".join(f"{t}={len(c)}" for t, c in candidates.items()))


if __name__ == "__main__":
    main()
