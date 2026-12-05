"""
Генератор конфигов V4-волны 3 (mp3): XLM — пересвип порогов ML с МЕЛКИМ шагом
(журнал MACross_MultiPair_Research.md §5.0k; указание пользователя 2026-08-19).

Обе ML-версии XLM, движок С ФИКСОМ запрета входа на баре выхода (порт §5.0i →
`MACrossFreqAI_4h`), поэтому пересчитываются ВСЕ ячейки (сравнение с mp1/mp2 напрямую
некорректно — другая версия исполнения):
  двухголовая score: λ {0.5, 1, 2} × q {25, 30, ... 85} шаг 5  = 3×13 = 39 конфигов
  лайт slveto:       q {40, 45, ... 90} шаг 5                  = 11 конфигов
Итого 50 конфигов / 200 прогонов. Каркас прежний: крест e5/20, метка sl1.5/tp3×24,
профиль v0, окно 365д, ретрейн 7д, вес ×30, головы tp←context / sl←weights.

Запуск:  python3 analytics/runs/_gen_pairs_v4c.py
Выход:   user-data-ai/configs/pairs/v4c/mp3_xlm520_*.json + очередь run_queue_mp3.tsv
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT: Path = Path("/home/dev/trade/user-data-ai")
BASE_CFG: Path = ROOT / "configs" / "macross2" / "p8_cw_c_l10_q30.json"
OUT_DIR: Path = ROOT / "configs" / "pairs" / "v4c"
QUEUE: Path = Path("/home/dev/trade/analytics/runs/run_queue_mp3.tsv")
MODEL: str = "XGBoostMultiMACross"

XLM: dict = {"kind": "ema", "short": 5, "long": 20,
             "sl_mult": 1.5, "tp_mult": 3.0, "max_bars": 24,
             "cost_frac": 0.0012, "pred_window": 50, "pred_min_events": 15}
LAMBDAS: list[float] = [0.5, 1.0, 2.0]
Q_SCORE: list[int] = list(range(25, 90, 5))      # 25…85 шаг 5
Q_VETO: list[int] = list(range(40, 95, 5))       # 40…90 шаг 5


def base_cfg(base: dict, name: str) -> dict:
    """Общий каркас конфига XLM: пара, identifier, bot_name."""
    cfg: dict = copy.deepcopy(base)
    cfg["bot_name"] = f"MACross-V4c-{name}"
    cfg["exchange"]["pair_whitelist"] = ["XLM/USDT:USDT"]
    cfg["freqai"]["identifier"] = name
    return cfg


def main() -> None:
    base: dict = json.loads(BASE_CFG.read_text())
    sl_cols: list[str] = base["freqai"]["macross_head_cols"]["&-sl"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue: list[str] = []
    # двухголовая score, тонкая сетка
    for lam in LAMBDAS:
        for q in Q_SCORE:
            name = f"mp3_xlm520_s_l{lam:g}_q{q}".replace(".", "")
            cfg = base_cfg(base, name)
            cfg["macross"] = {**XLM, "gate": "score", "score_lam": lam, "pred_quantile": q / 100}
            (OUT_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
            queue.append(f"xlm_s\t{name}\t-\t{MODEL}")
    # лайт slveto, тонкая сетка
    for q in Q_VETO:
        name = f"mp3_xlm520_v_q{q}"
        cfg = base_cfg(base, name)
        cfg["macross"] = {**XLM, "gate": "slveto", "pred_quantile": q / 100}
        cfg["freqai"]["macross_heads"] = ["sl"]
        cfg["freqai"]["macross_head_cols"] = {"&-sl": sl_cols}
        (OUT_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
        queue.append(f"xlm_v\t{name}\t-\t{MODEL}")
    QUEUE.write_text("\n".join(queue) + "\n")
    print(f"конфигов: {len(queue)} → {OUT_DIR}\nочередь: {QUEUE} ({len(queue) * 4} прогонов)")


if __name__ == "__main__":
    main()
