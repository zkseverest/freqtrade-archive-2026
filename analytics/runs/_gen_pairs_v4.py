"""
Генератор конфигов этапа V4 мульти-парного исследования MACross — money-стадия,
двухголовый ансамбль с ролевым назначением (журнал MACross_MultiPair_Research.md §2 V4).

Для каждой (пара × крест × метка V2) — обязательные сетки §2 V4:
  score-гейт: λ {0.5, 1, 2} × порог {q30…q80}  = 18 ячеек
  and2-гейт:  t {30, 40, 50} × l {50, 70}       = 6 ячеек
Итого 24 конфига на пару-крест. Профиль модели: **v0** (волна 1; пересвип default —
волна 2, обязателен до вердикта V6 — ось каркаса §2 V4). Головы: tp←context(15),
sl←weights(14) — СТРУКТУРНЫЕ наборы ETH-ветки как стартовые составы
(решение зафиксировано в журнале, основание §2 V3 п.2).

База — configs/macross2/p8_cw_c_l10_q30.json (лидер ETH): меняются pair_whitelist,
секция macross (крест/барьеры/гейт), identifier. Каркас (окно 365д, retrain 7д,
вес ×30, головы, head_cols) — без изменений.

Вход:  analytics/runs/macross_pairs_v3/labels.json (метки V2)
Выход: user-data-ai/configs/pairs/v4/mp_<key>_<gate>.json + очередь run_queue_mp1.tsv
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT: Path = Path("/home/dev/trade/user-data-ai")
BASE_CFG: Path = ROOT / "configs" / "macross2" / "p8_cw_c_l10_q30.json"
OUT_DIR: Path = ROOT / "configs" / "pairs" / "v4"
LABELS: Path = Path("/home/dev/trade/analytics/runs/macross_pairs_v3/labels.json")
QUEUE: Path = Path("/home/dev/trade/analytics/runs/run_queue_mp1.tsv")

LAMBDAS: list[float] = [0.5, 1.0, 2.0]
QUANTILES: list[int] = [30, 40, 50, 60, 70, 80]
AND2_T: list[int] = [30, 40, 50]
AND2_L: list[int] = [50, 70]
MODEL: str = "XGBoostMultiMACross"

# порядок групп в очереди = приоритет (сильнейшие по V2-стабильности — первыми;
# XRP-e5_20 исключён: крест XRP зафиксирован e10/50 по V2; ATOM/TAO — в хвост:
# ATOM без ячейки 3/3, TAO — 2 года данных)
PRIORITY: list[str] = ["AVAX-e5_20", "OP-e5_20", "XLM-e5_20", "XRP-e10_50", "FIL-e10_50",
                       "DOGE-e10_50", "BAND-e10_50", "ATOM-e10_50", "TAO-e5_20"]


def make_cfg(base: dict, spec: dict, key: str, name: str, gate: dict) -> dict:
    """Один money-конфиг: пара, крест, метка, гейт; каркас ETH-лидера нетронут."""
    cfg: dict = copy.deepcopy(base)
    cfg["bot_name"] = f"MACross-V4-{name}"
    cfg["exchange"]["pair_whitelist"] = [f"{spec['pair']}/USDT:USDT"]
    cfg["macross"] = {
        "kind": "ema", "short": int(spec["short"]), "long": int(spec["long"]),
        "sl_mult": float(spec["sl"]), "tp_mult": float(spec["tp"]),
        "max_bars": int(spec["h"]), "cost_frac": 0.0012,
        "pred_window": 50, "pred_min_events": 15, **gate,
    }
    cfg["freqai"]["identifier"] = name
    return cfg


def main() -> None:
    base: dict = json.loads(BASE_CFG.read_text())
    labels: dict = json.loads(LABELS.read_text())
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue_lines: list[str] = []
    n = 0
    for key in PRIORITY:
        spec = labels[key]
        grp = key.replace("-e", "").replace("_", "").lower()
        for lam in LAMBDAS:
            for q in QUANTILES:
                name = f"mp_{grp}_s_l{lam:g}_q{q}".replace(".", "")
                cfg = make_cfg(base, spec, key, name,
                               {"gate": "score", "score_lam": lam, "pred_quantile": q / 100})
                (OUT_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
                queue_lines.append(f"{grp}\t{name}\t-\t{MODEL}")
                n += 1
        for t in AND2_T:
            for l2 in AND2_L:
                name = f"mp_{grp}_a_t{t}_l{l2}"
                cfg = make_cfg(base, spec, key, name,
                               {"gate": "and2", "pred_quantile": t / 100, "pred_quantile_2": l2 / 100})
                (OUT_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
                queue_lines.append(f"{grp}\t{name}\t-\t{MODEL}")
                n += 1
    QUEUE.write_text("\n".join(queue_lines) + "\n")
    print(f"конфигов: {n} → {OUT_DIR}\nочередь: {QUEUE} ({len(queue_lines)} строк, "
          f"{len(queue_lines) * 4} прогонов)")


if __name__ == "__main__":
    main()
