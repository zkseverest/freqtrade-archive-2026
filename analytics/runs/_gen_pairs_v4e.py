"""
Генератор mp5: ML-версии XLM поверх runner-выходов {trailc 1.0, both 1.0} с полным
свипом порогов (журнал §5.0n; указание пользователя 2026-08-20). Каркас тренинга = mp3b
(оси ETH НЕ включены — mp4 показал их минус на XLM), меняются только выходы сделок.
Выход: configs/pairs/v4e/ (100 конфигов) + run_queue_mp5.tsv (400 прогонов).
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

ROOT = Path("/home/dev/trade/user-data-ai")
BASE_CFG = ROOT / "configs" / "macross2" / "p8_cw_c_l10_q30.json"
OUT = ROOT / "configs" / "pairs" / "v4e"
QUEUE = Path("/home/dev/trade/analytics/runs/run_queue_mp5.tsv")
MODEL = "XGBoostMultiMACross"

XLM: dict = {"kind": "ema", "short": 5, "long": 20, "sl_mult": 1.5, "tp_mult": 3.0,
             "max_bars": 24, "cost_frac": 0.0012, "pred_window": 50, "pred_min_events": 15}
EXITS: dict[str, dict] = {
    "tc1": {"runner_mode": "trailc", "runner_trail_atr": 1.0, "runner_cap_bars": 90},
    "b1":  {"runner_mode": "both",   "runner_trail_atr": 1.0, "runner_cap_bars": 90},
}
LAMBDAS = [0.5, 1.0, 2.0]
Q_SCORE = list(range(25, 90, 5))
Q_VETO = list(range(40, 95, 5))


def mk(base: dict, name: str, mac_extra: dict, freqai_extra: dict) -> None:
    cfg = copy.deepcopy(base)
    cfg["bot_name"] = f"MACross-V4e-{name}"
    cfg["exchange"]["pair_whitelist"] = ["XLM/USDT:USDT"]
    cfg["freqai"]["identifier"] = name
    cfg["macross"] = {**XLM, **mac_extra}
    for k, v in freqai_extra.items():
        cfg["freqai"][k] = v
    (OUT / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))


def main() -> None:
    base = json.loads(BASE_CFG.read_text())
    sl_cols = base["freqai"]["macross_head_cols"]["&-sl"]
    OUT.mkdir(parents=True, exist_ok=True)
    q: list[str] = []
    for ek, ex in EXITS.items():
        for qq in Q_VETO:
            name = f"mp5_xlm520_v_q{qq}_{ek}"
            mk(base, name, {**ex, "gate": "slveto", "pred_quantile": qq / 100},
               {"macross_heads": ["sl"], "macross_head_cols": {"&-sl": sl_cols}})
            q.append(f"v_{ek}\t{name}\t-\t{MODEL}")
    for ek, ex in EXITS.items():
        for lam in LAMBDAS:
            for qq in Q_SCORE:
                name = f"mp5_xlm520_s_l{lam:g}_q{qq}_{ek}".replace(".", "")
                mk(base, name, {**ex, "gate": "score", "score_lam": lam,
                                "pred_quantile": qq / 100}, {})
                q.append(f"s_{ek}\t{name}\t-\t{MODEL}")
    QUEUE.write_text("\n".join(q) + "\n")
    print(f"конфигов: {len(q)} ({QUEUE}, {len(q)*4} прогонов)")


if __name__ == "__main__":
    main()
