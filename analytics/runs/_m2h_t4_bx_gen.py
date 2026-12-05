#!/usr/bin/env python3
"""Эшелон 4 (бриф MACross2h_Pairs_Tier4, 19.10.2026) — КОПИЯ `_m2h_t3_bx_gen.py` (не меняется): реестр `t4/frames.json`, префикс `t4bx`;
годы прогонов задаёт раннер `_m2h_t4_batch.sh` по паре (без ML: OP 2023–2026, SUI 2024–2026). Исходная шапка эшелона 3:
Эшелон 3, фаза 1c — «выходы на базе без ML» (бриф MACross2h_Pairs_Tier4 §4, 13.10.2026). Копия `_m2h_t2_bx_gen.py` (не меняется):
пары и каркасы — из реестра эшелона 3 `analytics/runs/m2h/t4/frames.json` (`ch_cfg` = конфиг `t4p1_*` каркаса «чемпион»), префикс `t4bx`;
отличие от эшелона 2 — трейл по закрытиям ещё и с сайзингом ×2/×0.5 (`tcX_sz05`, бриф Tier4 §4 «отдельно, с ×2/×0.25 и с ×2/×0.5»).

На каркасе «чемпион» каждой из 11 пар, базовый движок `MACrossBaseline_2h` расширенного каталога
(`strategies_macross2h_pf`, поддерживает `exit_cross`, `maturn`, `runner_mode`, `exit_be_r`):
- трейл по закрытиям `runner_mode trailc`, `runner_trail_atr` X ∈ {2, 2.5, 3, 4, 5, 6} — отдельно (`tcX`), с сайзингом нед. ×2/×0.25 (`tcX_sz025`)
  и ×2/×0.5 (`tcX_sz05`);
- безубыток `exit_be_r` R ∈ {0.5, 0.75, 1, 1.5, 2} (`beR`): пик закрытых баров ≥ R·(стоп) → стоп на цену входа;
- выход по обратному кресту средних каркаса `exit_cross {event ema_rev, mode xexit, confirm_bars k}`, k ∈ {0, 1, 2, 3, 5} — с тейком (`xrK`)
  и без тейка (`xrK_nt`: `maturn {mode solo, act 99}`).
33 варианта × 11 пар = 363 конфига; очередь `run_queue_t4bx.tsv` (группа T3BX, модель `base`). Запуск — хост VPS-2, стандартная библиотека:
    python3 analytics/runs/_m2h_t4_bx_gen.py --write
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
QUEUE = ROOT / "run_queue_t4bx.tsv"
FRAMES = ROOT / "analytics/runs/m2h/t4/frames.json"
TRAIL = (2.0, 2.5, 3.0, 4.0, 5.0, 6.0)
BE_R = (0.5, 0.75, 1.0, 1.5, 2.0)
CONFIRM = (0, 1, 2, 3, 5)
SIZ = {"sz025": {"wtrend": {"up": 2.0, "down": 0.25}}, "sz05": {"wtrend": {"up": 2.0, "down": 0.5}}}   # как `t4s_<пара>_sz025 / _sz05`


def bases() -> dict[str, str]:
    """Пара → конфиг каркаса «чемпион» (`t4p1_*`) из реестра эшелона 3."""
    fr = json.loads(FRAMES.read_text())
    return {p: v["ch_cfg"] for p, v in fr.items() if v.get("ch_cfg")}


def num(x: float) -> str:
    """2.0 → «2», 2.5 → «2.5», 0.75 → «0.75»."""
    return f"{x:g}"


def variants() -> dict[str, dict]:
    """Код варианта → правка секции `macross`."""
    v: dict[str, dict] = {}
    for x in TRAIL:
        v[f"tc{num(x)}"] = {"runner_mode": "trailc", "runner_trail_atr": x}
        for sz, s in SIZ.items():
            v[f"tc{num(x)}_{sz}"] = {"runner_mode": "trailc", "runner_trail_atr": x, "sizing": copy.deepcopy(s)}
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
    bs = bases()
    for pair, base in bs.items():
        c0 = json.loads((CDIR / f"{base}.json").read_text())
        assert "freqai" not in c0, f"{base}: база не должна иметь freqai"
        for code, patch in variants().items():
            name = f"t4bx_{pair.lower()}_{code}"
            c = copy.deepcopy(c0)
            c["macross"].update(copy.deepcopy(patch))
            if "sizing" in patch:
                c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)
            c["bot_name"] = f"MACross-2H-{name}"
            if write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
            q.append(f"T3BX\tm2h/{name}\t-\tbase")
            n += 1
    if write:
        QUEUE.write_text("\n".join(q) + "\n")
    print(f"t4bx: пар {len(bs)}, вариантов на пару {len(variants())}, конфигов {n}, прогонов {n * 5}; очередь {QUEUE if write else '(не записана)'}")


if __name__ == "__main__":
    main()
