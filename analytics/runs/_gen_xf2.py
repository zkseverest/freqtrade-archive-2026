"""
Генератор конфигов ветки XLM Feature Cycle 2 (бриф `agent/factory/briefs/XLM_feature_cycle2_2026-08.md`).

Каркас заморожен = кандидат EmV (`xlm_vg/xvg10_EmV_s42.json`: лайт q80×tc1 + гейт детектора p>0.6).
Меняется ТОЛЬКО состав голов (`macross_head_cols`) и, для двухголовой, `gate=score` с λ/q.
Механизм набора (проверен в Ит.0 цикла №1): без `macross_feature_set`, блоки [geometry, ext, context],
список признаков в `macross_head_cols`. Признаки состояния подаются флагами `vol_state.feature` /
`regime.feature` (движок считает `%-vol_rank` / `%-regime_bad_prob`; в голову попадают только явно).

Использование: python3 analytics/runs/_gen_xf2.py <батч> [...]
  xf2a — Ит.0 механика: EmV (точная копия референса, регрессия движка), EmVf (без feature_set + флаги
         признаков состояния, голова прежняя — нейтральность), W14S (= узел B2: weights-14 + vol_rank +
         regime_bad_prob под гейтом). Сид 42, годы задаёт запуск (2022–2026).
  sets <батч> <spec.json> — узлы по JSON {имя: {"heads": {"&-sl": [...]} | {"&-tp": [...], "&-sl": [...]},
         "gate": "score"?, "lam": ?, "q": ?, "gate_p": 0.6|null, "group": "..."}}; сид 42.
  seeds <батч> <исходный батч> <узел,...> — копии узлов на сидах 44/46 (подтверждение).
Выход: user-data-ai/configs/pairs/xlm_fc2/<батч>_<узел>_s<сид>.json + run_queue_<батч>.tsv
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path
from typing import Optional

import os

ROOT = Path("/home/dev/trade")
# EmV pool (2026-08-27): каркас/каталоги переопределяются окружением — XF2_REF (конфиг EmV-узла пары, сид 42),
# XF2_OUT (каталог конфигов), XF2_SEL (каталог результатов _xf2_select.py). По умолчанию — XLM цикл 2.
REF = Path(os.environ.get("XF2_REF", str(ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_vg" / "xvg10_EmV_s42.json")))
OUT_DIR = Path(os.environ.get("XF2_OUT", str(ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc2")))
MODEL = "XGBoostMultiMACross"
SEEDS_CONFIRM = (44, 46)
STATE_COLS = ["%-vol_rank", "%-regime_bad_prob"]
# структурный набор weights-14 (sl-голова референса EmV, = bot28)
WEIGHTS14: list[str] = json.loads(REF.read_text())["freqai"]["macross_head_cols"]["&-sl"]


def _write(cfg: dict, full: str) -> str:
    """Записать конфиг под именем `<full>.json`, вернуть имя (без расширения)."""
    (OUT_DIR / f"{full}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return full


def ml_cfg(batch: str, name: str, seed: int, *, head_cols: Optional[dict] = None,
           gate: Optional[str] = None, lam: Optional[float] = None, q: Optional[float] = None,
           state_feats: bool = True, gate_p: object = "keep", exact: bool = False) -> str:
    """
    Конфиг узла на каркасе EmV. `exact=True` — точная копия референса (только identifier/bot_name/сид).
    Иначе: убирается `macross_feature_set` (движок считает все 130 признаков), флаги признаков
    состояния (`state_feats`), головы и их состав из `head_cols` (порядок ключей = порядок голов:
    для score первая голова − λ × вторая), `gate`/`lam`/`q` для двухголовой, `gate_p` ("keep" = 0.6
    референса, None = без гейта детектора).
    """
    cfg = copy.deepcopy(json.loads(REF.read_text()))
    full = f"{batch}_{name}_s{seed}"
    cfg["bot_name"] = f"MACross-{batch.upper()}-{name}_s{seed}"
    cfg["freqai"]["identifier"] = full
    cfg["freqai"]["model_training_parameters"]["seed"] = seed
    if exact:
        return _write(cfg, full)
    cfg["freqai"].pop("macross_feature_set", None)
    cfg["freqai"]["macross_feature_blocks"] = ["geometry", "ext", "context"]
    if state_feats:
        cfg["macross"]["vol_state"]["feature"] = True
        cfg["macross"]["vol_state"]["feature_fill"] = 0.5
        cfg["macross"]["regime"]["feature"] = True
    if head_cols is not None:
        cfg["freqai"]["macross_heads"] = [k[2:] for k in head_cols]
        cfg["freqai"]["macross_head_cols"] = {k: list(v) for k, v in head_cols.items()}
    if gate is not None:
        cfg["macross"]["gate"] = gate
    if lam is not None:
        cfg["macross"]["score_lam"] = float(lam)
    if q is not None:
        cfg["macross"]["pred_quantile"] = float(q)
    if gate_p != "keep":
        cfg["macross"]["regime"]["gate_p"] = gate_p
    return _write(cfg, full)


def write_queue(fname: str, rows: list[tuple[str, str, str]]) -> None:
    """Очередь оркестратора: группа \\t конфиг \\t env \\t модель."""
    lines = [f"{g}\t{c}\t-\t{m}" for g, c, m in rows]
    (OUT_DIR / fname).write_text("\n".join(lines) + "\n")
    print(f"{fname}: {len(rows)} конфигов")


def gen_xf2a(batch: str = "xf2a") -> None:
    """Ит.0 — механика (бриф §7.1): регрессия, нейтральность флагов, подача признаков состояния (B2)."""
    rows = [
        ("reg", ml_cfg(batch, "EmV", 42, exact=True), MODEL),
        ("reg", ml_cfg(batch, "EmVf", 42), MODEL),
        ("b2", ml_cfg(batch, "W14S", 42, head_cols={"&-sl": WEIGHTS14 + STATE_COLS}), MODEL),
    ]
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_sets(batch: str, spec_path: str) -> None:
    """Узлы из JSON-спецификации (состав голов / score-параметры / гейт), сид 42."""
    spec: dict = json.loads(Path(spec_path).read_text())
    rows: list[tuple[str, str, str]] = []
    for name, s in spec.items():
        full = ml_cfg(batch, name, 42, head_cols=s["heads"], gate=s.get("gate"), lam=s.get("lam"),
                      q=s.get("q"), gate_p=s.get("gate_p", "keep"))
        rows.append((s.get("group", "node"), full, MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


SEL_DIR = Path(os.environ.get("XF2_SEL", str(ROOT / "analytics" / "runs" / "xlm_fc2")))


def core_cols(tag: str, head: str, sample: str, max_core: int) -> list[str]:
    """
    Ядро отбора `_xf2_select.py` в именах движка: первые `max_core` признаков после стабильности/дедупа/VIF
    (ядро + начало усечённого хвоста, порядок ранга сохранён в core.json).
    """
    cj = json.loads((SEL_DIR / f"sel_{tag}_{head}{sample}" / "core.json").read_text())
    ordered = list(cj["core"]) + list(cj.get("truncated", []))
    return [f"%-{c}" for c in ordered[:max_core]]


def gen_b1(batch: str = "xf2b", tag: str = "it1", max_core: int = 14) -> None:
    """B1 (бриф §4.B): sl-голова = S_sl(a) / S_sl(b) под гейтом EmV, сид 42; годы задаёт запуск (2022–2026)."""
    rows: list[tuple[str, str, str]] = []
    sets: dict[str, list[str]] = {}
    for sample in ("a", "b"):
        cols = core_cols(tag, "sl", sample, max_core)
        name = f"Ssl{sample}"
        rows.append(("b1", ml_cfg(batch, name, 42, head_cols={"&-sl": cols}), MODEL))
        sets[name] = cols
    (OUT_DIR / f"_{batch}_sets.json").write_text(json.dumps(sets, ensure_ascii=False, indent=1))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_placebo(batch: str, k: int, n: int, seed: int, tag: str = "it1") -> None:
    """
    B3 (бриф §4.B): n случайных sl-наборов размера k из полного пула 131 (pool.json отбора) под гейтом EmV,
    сид модели 42; только IS-годы при запуске. Сид генератора `seed` (≠ 11/13/17+k циклов №1).
    """
    import numpy as np
    pool: list[str] = json.loads((SEL_DIR / f"sel_{tag}_sla" / "pool.json").read_text())["engine_cols"]
    rng = np.random.default_rng(seed)
    rows: list[tuple[str, str, str]] = []
    sets: dict[str, list[str]] = {}
    for i in range(n):
        cols = sorted(rng.choice(pool, size=k, replace=False).tolist())
        name = f"rnd{k}_{i:02d}"
        rows.append((f"placebo{k}", ml_cfg(batch, name, 42, head_cols={"&-sl": cols}), MODEL))
        sets[name] = cols
    (OUT_DIR / f"_{batch}_sets.json").write_text(json.dumps(sets, ensure_ascii=False, indent=1))
    write_queue(f"run_queue_{batch}.tsv", rows)
    print(f"пул {len(pool)} · сид генератора {seed} · наборов {n} × {k}")


ETH_SCORE_REF = ROOT / "user-data-ai" / "configs" / "pairs" / "v4c" / "mp3_xlm520_s_l05_q30.json"
LAM_GRID = (1.0, 2.0)
Q_GRID = (0.25, 0.40, 0.50)


def gen_b4(batch: str, sample: str, tag: str = "it1") -> None:
    """
    B4 (бриф §4.B): двухголовая score (`pred_score = &-tp − λ·&-sl`, вход при score > перцентиль q по событиям)
    под гейтом EmV: λ ∈ {1, 2} × q ∈ {0.25, 0.40, 0.50} с S_tp(sample)/S_sl(sample) (6 узлов `S_l<λ>_q<q>`) + те же узлы
    с ETH-наборами context (tp, 15) / weights (sl, 14) из образцового score-конфига (контроль, 6 узлов `E_l<λ>_q<q>`).
    Сид 42, годы задаёт запуск (2022–2026).
    """
    eth = json.loads(ETH_SCORE_REF.read_text())["freqai"]["macross_head_cols"]
    own = {"&-tp": core_cols(tag, "tp", sample, 15), "&-sl": core_cols(tag, "sl", sample, 14)}
    rows: list[tuple[str, str, str]] = []
    sets: dict[str, dict] = {}
    for prefix, heads, grp in (("S", own, "score_own"), ("E", {"&-tp": eth["&-tp"], "&-sl": eth["&-sl"]}, "score_eth")):
        for lam in LAM_GRID:
            for q in Q_GRID:
                name = f"{prefix}_l{int(lam)}_q{int(round(q * 100))}"
                rows.append((grp, ml_cfg(batch, name, 42, head_cols=heads, gate="score", lam=lam, q=q), MODEL))
                sets[name] = {"heads": {k: len(v) for k, v in heads.items()}, "lam": lam, "q": q, "sample": sample if prefix == "S" else "eth"}
    (OUT_DIR / f"_{batch}_sets.json").write_text(json.dumps({"own_heads": own, "eth_heads": eth, "nodes": sets},
                                                            ensure_ascii=False, indent=1))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_seeds(batch: str, src_batch: str, nodes: list[str], seeds: tuple[int, ...] = SEEDS_CONFIRM) -> None:
    """Подтверждение узлов на сидах 44/46: копия `<src_batch>_<узел>_s42.json` со сменой сида."""
    rows: list[tuple[str, str, str]] = []
    for node in nodes:
        cfg0 = json.loads((OUT_DIR / f"{src_batch}_{node}_s42.json").read_text())
        for s in seeds:
            cfg = copy.deepcopy(cfg0)
            full = f"{batch}_{node}_s{s}"
            cfg["bot_name"] = f"MACross-{batch.upper()}-{node}_s{s}"
            cfg["freqai"]["identifier"] = full
            cfg["freqai"]["model_training_parameters"]["seed"] = s
            rows.append((node, _write(cfg, full), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def gen_nogate(batch: str, src_batch: str, nodes: list[str]) -> None:
    """C (бриф §4.C): те же узлы БЕЗ гейта детектора (`regime.gate_p` = null), сид 42 — информация о взаимодействии набора с гейтом."""
    rows: list[tuple[str, str, str]] = []
    for node in nodes:
        cfg = json.loads((OUT_DIR / f"{src_batch}_{node}_s42.json").read_text())
        full = f"{batch}_{node}_s42"
        cfg["bot_name"] = f"MACross-{batch.upper()}-{node}_s42"
        cfg["freqai"]["identifier"] = full
        cfg["macross"]["regime"]["gate_p"] = None
        rows.append((node, _write(cfg, full), MODEL))
    write_queue(f"run_queue_{batch}.tsv", rows)


def main() -> None:
    """Точка входа CLI."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    batch = sys.argv[1] if len(sys.argv) > 1 else "xf2a"
    if batch == "xf2a":
        gen_xf2a(batch)
    elif batch == "b1":                           # python3 _gen_xf2.py b1 <батч> [max_core]
        gen_b1(sys.argv[2], max_core=int(sys.argv[3]) if len(sys.argv) > 3 else 14)
    elif batch == "placebo":                      # python3 _gen_xf2.py placebo <батч> <k> <n> <seed>
        gen_placebo(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif batch == "b4":                           # python3 _gen_xf2.py b4 <батч> <a|b>
        gen_b4(sys.argv[2], sys.argv[3])
    elif batch == "sets":
        gen_sets(sys.argv[2], sys.argv[3])
    elif batch == "seeds":
        gen_seeds(sys.argv[2], sys.argv[3], sys.argv[4].split(","))
    elif batch == "nogate":                       # python3 _gen_xf2.py nogate <батч> <исходный батч> <узел,...>
        gen_nogate(sys.argv[2], sys.argv[3], sys.argv[4].split(","))
    else:
        raise SystemExit(f"неизвестный батч: {batch}")


if __name__ == "__main__":
    main()
