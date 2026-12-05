#!/usr/bin/env python3
"""Эшелон 2, добор «выходы на базе без ML» (решение пользователя 09.10.2026, бриф Tier2 §13 v4).

На каркасе «чемпион» каждой из 12 пар (конфиги `t2p1_*`), базовый движок `MACrossBaseline_2h` расширенного каталога
(`strategies_macross2h_pf`, поддерживает `exit_cross`, `maturn`, `runner_mode`, `exit_be_r`), диапазоны расширены на 2–3 шага:
- трейл по закрытиям `runner_mode trailc`, `runner_trail_atr` X ∈ {2, 2.5, 3, 4, 5, 6} — отдельно (`tcX`) и с сайзингом нед. ×2/×0.25 (`tcX_sz025`);
- безубыток `exit_be_r` R ∈ {0.5, 0.75, 1, 1.5, 2} (`beR`): пик закрытых баров ≥ R·(стоп) → стоп на цену входа;
- выход по обратному кресту средних каркаса `exit_cross {event ema_rev, mode xexit, confirm_bars k}`, k ∈ {0, 1, 2, 3, 5} — с тейком (`xrK`)
  и без тейка (`xrK_nt`: `maturn {mode solo, act 99}`, как в эшелоне 1 X7a).
27 вариантов × 12 пар = 324 конфига; очередь `run_queue_t2bx.tsv` (группа T2BX, модель `base`). Запуск — хост VPS-2, стандартная библиотека:
    python3 analytics/runs/_m2h_t2_bx_gen.py --write
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
QUEUE = ROOT / "run_queue_t2bx.tsv"
BASES = {"ENJ": "t2p1_enj_s10_50_s2.5t5_h48", "AAVE": "t2p1_aave_w10_50_s3t5_h72", "AVAX": "t2p1_avax_e10_40_s2t6_h72",
         "DASH": "t2p1_dash_e8_34_s3t4_h96", "EGLD": "t2p1_egld_w10_50_s2.5t6_h96", "FIL": "t2p1_fil_w10_50_s3t4_h72",
         "ARPA": "t2p1_arpa_e5_20_s1t6_h96", "DOGE": "t2p1_doge_w10_50_s2t8_h48", "ADA": "t2p1_ada_e12_48_s2.5t6_h96",
         "LTC": "t2p1_ltc_w10_50_s3t4_h96", "SOL": "t2p1_sol_e12_48_s3t6_h96", "QTUM": "t2p1_qtum_s5_20_s1.5t3_h48"}
TRAIL = (2.0, 2.5, 3.0, 4.0, 5.0, 6.0)
BE_R = (0.5, 0.75, 1.0, 1.5, 2.0)
CONFIRM = (0, 1, 2, 3, 5)
SZ025 = {"wtrend": {"up": 2.0, "down": 0.25}}          # как `t2s_<пара>_sz025` фазы 1c


def num(x: float) -> str:
    """2.0 → «2», 2.5 → «2.5», 0.75 → «0.75»."""
    return f"{x:g}"


def variants() -> dict[str, dict]:
    """Код варианта → правка секции `macross`."""
    v: dict[str, dict] = {}
    for x in TRAIL:
        v[f"tc{num(x)}"] = {"runner_mode": "trailc", "runner_trail_atr": x}
        v[f"tc{num(x)}_sz025"] = {"runner_mode": "trailc", "runner_trail_atr": x, "sizing": SZ025}
    for r in BE_R:
        v[f"be{num(r)}"] = {"exit_be_r": r}
    for k in CONFIRM:
        xc = {"event": "ema_rev", "mode": "xexit", "confirm_bars": k}
        v[f"xr{k}"] = {"exit_cross": xc}
        v[f"xr{k}_nt"] = {"exit_cross": xc, "maturn": {"mode": "solo", "act": 99}}
    return v


def main() -> None:
    write = "--write" in sys.argv
    q, n = [], 0
    for pair, base in BASES.items():
        c0 = json.loads((CDIR / f"{base}.json").read_text())
        assert "freqai" not in c0, f"{base}: база не должна иметь freqai"
        for code, patch in variants().items():
            name = f"t2bx_{pair.lower()}_{code}"
            c = copy.deepcopy(c0)
            c["macross"].update(copy.deepcopy(patch))
            c["bot_name"] = f"MACross-2H-{name}"
            if write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
            q.append(f"T2BX\tm2h/{name}\t-\tbase")
            n += 1
    if write:
        QUEUE.write_text("\n".join(q) + "\n")
    print(f"t2bx: пар {len(BASES)}, вариантов на пару {len(variants())}, конфигов {n}, прогонов {n * 5}; очередь {QUEUE if write else '(не записана)'}")


if __name__ == "__main__":
    main()
