"""
Генератор конфигов V4-волны 2а («лайт»): ОДНА стоп-голова + вето-гейт `slveto`
(журнал MACross_MultiPair_Research.md §5.0f; запрос пользователя 2026-08-19).

Замысел: голый крест у пула силён (§5.0e), полный двухголовый гейт режет прибыльный
объём. Лайт-версия сохраняет объём базы и лишь ветирует сигналы с высокой предсказанной
вероятностью стопа: вход, если P(sl) НИЖЕ своего скользящего перцентиля q
(q90 = мягкое вето ~10% худших, q40 = жёсткое ~60%).

Сетка: 9 пар (кресты и метки V2 — как в волне 1) × q {40, 50, 60, 70, 80, 90} =
54 конфига / 216 прогонов. Профиль v0, окно 365д, ретрейн 7д, вес ×30 — каркас волны 1
без изменений (сравнимость). Голова: sl ← weights(14), тейк-голова НЕ обучается.

Запуск:  python3 analytics/runs/_gen_pairs_v4b.py
Выход:   user-data-ai/configs/pairs/v4b/mp2_<грп>_v_q<q>.json + очередь run_queue_mp2.tsv
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT: Path = Path("/home/dev/trade/user-data-ai")
BASE_CFG: Path = ROOT / "configs" / "macross2" / "p8_cw_c_l10_q30.json"
OUT_DIR: Path = ROOT / "configs" / "pairs" / "v4b"
LABELS: Path = Path("/home/dev/trade/analytics/runs/macross_pairs_v3/labels.json")
QUEUE: Path = Path("/home/dev/trade/analytics/runs/run_queue_mp2.tsv")

QUANTILES: list[int] = [40, 50, 60, 70, 80, 90]
MODEL: str = "XGBoostMultiMACross"
PRIORITY: list[str] = ["OP-e5_20", "XLM-e5_20", "XRP-e10_50", "AVAX-e5_20", "ATOM-e10_50",
                       "BAND-e10_50", "DOGE-e10_50", "FIL-e10_50", "TAO-e5_20"]


def main() -> None:
    base: dict = json.loads(BASE_CFG.read_text())
    labels: dict = json.loads(LABELS.read_text())
    sl_cols: list[str] = base["freqai"]["macross_head_cols"]["&-sl"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    queue_lines: list[str] = []
    for key in PRIORITY:
        spec = labels[key]
        grp = key.replace("-e", "").replace("_", "").lower()
        for q in QUANTILES:
            name = f"mp2_{grp}_v_q{q}"
            cfg: dict = copy.deepcopy(base)
            cfg["bot_name"] = f"MACross-V4b-{name}"
            cfg["exchange"]["pair_whitelist"] = [f"{spec['pair']}/USDT:USDT"]
            cfg["macross"] = {
                "kind": "ema", "short": int(spec["short"]), "long": int(spec["long"]),
                "sl_mult": float(spec["sl"]), "tp_mult": float(spec["tp"]),
                "max_bars": int(spec["h"]), "cost_frac": 0.0012,
                "pred_window": 50, "pred_min_events": 15,
                "gate": "slveto", "pred_quantile": q / 100,
            }
            cfg["freqai"]["identifier"] = name
            cfg["freqai"]["macross_heads"] = ["sl"]
            cfg["freqai"]["macross_head_cols"] = {"&-sl": sl_cols}
            (OUT_DIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
            queue_lines.append(f"{grp}\t{name}\t-\t{MODEL}")
    QUEUE.write_text("\n".join(queue_lines) + "\n")
    print(f"конфигов: {len(queue_lines)} → {OUT_DIR}\nочередь: {QUEUE} "
          f"({len(queue_lines) * 4} прогонов)")


if __name__ == "__main__":
    main()
