"""
Генератор конфигов этапа V2 мульти-парного исследования MACross — свип метки на голом
кресте (журнал: MACross_MultiPair_Research.md §2 V2, §5.0b).

Для 10 конфигураций (пара × крест), прошедших гейт V1: сетка барьеров
{1.0/2.0, 1.5/3.0, 2.0/6.0} × горизонт {12, 24, 36}. Ячейка 1.5/3.0×24 пропускается —
она уже прогнана в V1 и переиспользуется.

Запуск:  python3 analytics/runs/_gen_pairs_v2.py
Выход:   user-data-ai/configs/pairs/v2/<BASE>_e<S>_<L>_sl<..>tp<..>h<H>.json (80 файлов)
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT: Path = Path("/home/dev/trade/user-data-ai")
BASE_CFG: Path = ROOT / "configs" / "macross" / "config_macross_baseline.json"
OUT_DIR: Path = ROOT / "configs" / "pairs" / "v2"

# (пара, short, long) — прошедшие гейт V1 (§5.0a журнала)
PASSED: list[tuple[str, int, int]] = [
    ("AVAX", 5, 20), ("OP", 5, 20), ("XLM", 5, 20), ("XRP", 5, 20), ("TAO", 5, 20),
    ("XRP", 10, 50), ("ATOM", 10, 50), ("BAND", 10, 50), ("DOGE", 10, 50), ("FIL", 10, 50),
]
BARRIERS: list[tuple[float, float]] = [(1.0, 2.0), (1.5, 3.0), (2.0, 6.0)]
HORIZONS: list[int] = [12, 24, 36]
SKIP: tuple[float, float, int] = (1.5, 3.0, 24)      # ячейка V1, переиспользуется


def main() -> None:
    """Сгенерировать конфиги V2 (метка × прошедшие пары) из базового шаблона."""
    base: dict = json.loads(BASE_CFG.read_text())
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    n: int = 0
    for pair, short_p, long_p in PASSED:
        for sl, tp in BARRIERS:
            for h in HORIZONS:
                if (sl, tp, h) == SKIP:
                    continue
                tag = f"sl{sl:g}tp{tp:g}h{h}".replace(".", "")
                cfg: dict = copy.deepcopy(base)
                cfg["bot_name"] = f"MACross-V2-{pair}-e{short_p}_{long_p}-{tag}"
                cfg["exchange"]["pair_whitelist"] = [f"{pair}/USDT:USDT"]
                cfg["macross"] = {
                    "short": short_p, "long": long_p, "kind": "ema",
                    "sl_mult": sl, "tp_mult": tp, "max_bars": h,
                }
                out: Path = OUT_DIR / f"{pair}_e{short_p}_{long_p}_{tag}.json"
                out.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
                n += 1
    print(f"создано {n} конфигов в {OUT_DIR}")


if __name__ == "__main__":
    main()
