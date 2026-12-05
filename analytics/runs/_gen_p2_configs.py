"""
Генератор конфигов P-2 — ансамбли двух голов (журнал Части 2 §2.2, результаты §4.7).

Четыре варианта:
  A — головы tp / sl (бинарные исходы), гейт «tp выше порога И sl ниже порога», 2D-сетка
  B — головы mfe / mae (компоненты двойного барьера), тот же гейт
  C — балл `tp − λ·sl`, один перцентильный порог
  D — три головы tp / sl / to, вход по tp при условии, что tp максимальная

Наборы признаков: общий weights, общий context и два раздельных сочетания
(P←weights / L←context и наоборот). Раздельные подаются в модель ключом
`macross_head_cols`, а в стратегию — объединением `top23`, иначе признаков не будет
в обучающем наборе.

Запуск:  cd /home/dev/trade && python3 analytics/runs/_gen_p2_configs.py
Выходы:  user-data-ai/configs/macross2/p2_*.json · analytics/runs/run_queue_p2.tsv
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

THR_1 = [50, 60, 70]        # порог первой головы (A, B)
THR_2 = [30, 50, 70]        # порог второй головы (A, B)
LAMBDAS = [0.5, 1.0, 2.0]   # коэффициент балла (C)
THR_C = [30, 40, 50, 60, 70, 80]


def feature_sets() -> dict[str, list[str]]:
    """FEATURE_SETS движка без импорта стратегии (вне контейнера нет freqtrade)."""
    src = ENGINE.read_text()
    frag = re.search(r'(G, C = .*?FEATURE_SETS\["win6"\].*?\n\])', src, re.S).group(1)
    ns: dict = {}
    exec(frag.replace('FEATURE_SETS: dict[str, list[str]] =', 'FEATURE_SETS ='), ns)
    return ns["FEATURE_SETS"]


FS = feature_sets()


def head_cols(fset: str) -> list[str]:
    """Имена признаков так, как их видит модель: с префиксом `%-`."""
    return [f"%-{c}" for c in FS[fset]]


def make(name: str, *, heads: list[str], gate: str, fset: str,
         split: tuple[str, str] | None, q1: int, q2: int = 50, lam: float = 1.0) -> dict:
    """Один конфиг P-2 из шаблона серии Ч1."""
    c = json.loads((BASE / "base_q50only_weights_q50.json").read_text())
    c["bot_name"] = f"MACross-{name}"
    m = c["macross"]
    m["pred_quantile"] = q1 / 100.0
    m["gate"] = gate
    if gate == "and2":
        m["pred_quantile_2"] = q2 / 100.0
    if gate == "score":
        m["score_lam"] = lam
    f = c["freqai"]
    f["identifier"] = name
    f["macross_heads"] = heads
    f["macross_feature_set"] = "top23" if split else fset
    f["macross_feature_blocks"] = ["geometry", "context"]
    if split:
        f["macross_head_cols"] = {f"&-{heads[0]}": head_cols(split[0]),
                                  f"&-{heads[1]}": head_cols(split[1])}
    return c


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    queue: list[str] = []
    # четыре варианта подачи признаков: два общих набора и два раздельных
    variants: list[tuple[str, str, tuple[str, str] | None]] = [
        ("wg", "weights", None),
        ("ct", "context", None),
        ("wc", "", ("weights", "context")),
        ("cw", "", ("context", "weights")),
    ]

    for tag, fset, split in variants:
        # A — бинарные исходы tp / sl
        for q1 in THR_1:
            for q2 in THR_2:
                n = f"p2a_{tag}_t{q1}_l{q2}"
                (OUT / f"{n}.json").write_text(json.dumps(make(
                    n, heads=["tp", "sl"], gate="and2", fset=fset, split=split,
                    q1=q1, q2=q2), indent=2))
                queue.append(f"P2A\t{n}\t-")
        # B — величины хода mfe / mae
        for q1 in THR_1:
            for q2 in THR_2:
                n = f"p2b_{tag}_t{q1}_l{q2}"
                (OUT / f"{n}.json").write_text(json.dumps(make(
                    n, heads=["mfe", "mae"], gate="and2", fset=fset, split=split,
                    q1=q1, q2=q2), indent=2))
                queue.append(f"P2B\t{n}\t-")
        # C — мягкий балл tp − λ·sl
        for lam in LAMBDAS:
            for q in THR_C:
                n = f"p2c_{tag}_l{str(lam).replace('.', '')}_q{q}"
                (OUT / f"{n}.json").write_text(json.dumps(make(
                    n, heads=["tp", "sl"], gate="score", fset=fset, split=split,
                    q1=q, lam=lam), indent=2))
                queue.append(f"P2C\t{n}\t-")

    # D — три головы, вход по tp при условии её максимума (раздельных наборов нет)
    for fset in ["weights", "context", "top23"]:
        for q in THR_C:
            n = f"p2d_{fset}_q{q}"
            (OUT / f"{n}.json").write_text(json.dumps(make(
                n, heads=["tp", "sl", "to"], gate="argmax", fset=fset, split=None,
                q1=q), indent=2))
            queue.append(f"P2D\t{n}\t-")

    (RUNS / "run_queue_p2.tsv").write_text("\n".join(queue) + "\n")
    by = {}
    for line in queue:
        by[line.split("\t")[0]] = by.get(line.split("\t")[0], 0) + 1
    print(" · ".join(f"{k}: {v}" for k, v in sorted(by.items())))
    print(f"итого конфигураций {len(queue)} · прогонов {len(queue) * 4}")


if __name__ == "__main__":
    main()
