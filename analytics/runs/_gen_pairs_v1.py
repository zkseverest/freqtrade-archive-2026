"""
Генератор конфигов этапа V1 мульти-парного исследования MACross
(журнал: user-data-ai/strategies/MACross_MultiPair_Research.md, §2 V1).

Матрица: 23 пары × 3 конфигурации креста EMA {5/20, 10/50, 20/100}.
Барьеры дефолтные (SL 1.5 / TP 3.0 ATR, тайм 24 бара) — метка свипуется позже (V2).
База — configs/macross/config_macross_baseline.json (ETH-ветка), меняются только
pair_whitelist и секция macross.

Запуск:  python3 analytics/runs/_gen_pairs_v1.py
Выход:   user-data-ai/configs/pairs/v1/<BASE>_e<S>_<L>.json  (69 файлов)
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT: Path = Path("/home/dev/trade/user-data-ai")
BASE_CFG: Path = ROOT / "configs" / "macross" / "config_macross_baseline.json"
OUT_DIR: Path = ROOT / "configs" / "pairs" / "v1"

PAIRS: list[str] = [
    "SOL", "BTC", "ZEC", "BNB", "LINK", "1INCH", "OP", "NEAR", "FIL", "DOT",
    "XLM", "XMR", "AAVE", "XRP", "SUI", "TAO", "DOGE", "BAND", "HBAR",
    "1000SHIB", "AVAX", "EGLD", "ATOM",
]
CROSSES: list[tuple[int, int]] = [(5, 20), (10, 50), (20, 100)]


def main() -> None:
    """Сгенерировать 69 конфигов V1 (пара × крест) из базового шаблона ETH-ветки."""
    base: dict = json.loads(BASE_CFG.read_text())
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    n: int = 0
    for pair in PAIRS:
        for short_p, long_p in CROSSES:
            cfg: dict = copy.deepcopy(base)
            cfg["bot_name"] = f"MACross-V1-{pair}-e{short_p}_{long_p}"
            cfg["exchange"]["pair_whitelist"] = [f"{pair}/USDT:USDT"]
            # барьеры V1 — дефолт метки T40; крест — ось матрицы
            cfg["macross"] = {
                "short": short_p, "long": long_p, "kind": "ema",
                "sl_mult": 1.5, "tp_mult": 3.0, "max_bars": 24,
            }
            out: Path = OUT_DIR / f"{pair}_e{short_p}_{long_p}.json"
            out.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
            n += 1
    print(f"создано {n} конфигов в {OUT_DIR}")


if __name__ == "__main__":
    main()
