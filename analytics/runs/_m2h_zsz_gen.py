#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 2 плана пользователя (21.09.2026): САЙЗИНГ, свип от HTF для двух отобранных конфигов.

Носители (§29.12): A `zd_r24c25_m12c40` (схема Ишимоку), B `zvt_mae12_c40` (MAE соло).
База (`--base k1|k3|k5`) — вариант ансамбля сидов, выбранный по итогам этапа 1; сид берётся из `--seed`.

Сайзинг = секция `macross.sizing` (движок `vol_state.stake_multiplier`, множитель ставки по состоянию
ПОСЛЕДНЕГО ЗАКРЫТОГО бара перед входом; итог ограничен floor/cap). Набор сделок НЕ меняется — только их размер,
поэтому сравнение идёт по деньгам при равном числе сделок (проверка N = N контроля входит в приёмку).

Оси свипа:
  w<up>_<down>   — `wtrend`: знак EMA5−EMA20 по закрытым НЕДЕЛЬНЫМ свечам (сдвиг на неделю, без заглядывания)
  v<lo><mid><hi> — `vol`: терцили `vol_rank` (требует `macross.vol_state.enabled`)
  n<target>      — `natr_target`: ставка ∝ 1/NATR последнего бара («median365» — медиана NATR за 365 дней)

ЗАПУСК (VPS-2, docker): python _m2h_zsz_gen.py --base k3 --seed 42 [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zsz"
CFGS = {"A": "zd_r24c25_m12c40", "B": "zvt_mae12_c40"}
WTREND = [(2.0, 0.5), (1.75, 0.5), (1.5, 0.75), (1.5, 0.5), (2.0, 1.0)]
VOL = [(0.5, 1.0, 2.0), (2.0, 1.0, 0.5), (0.5, 1.0, 1.5), (1.5, 1.0, 0.5)]
NATR = ["median365", 0.02]


def src_name(cfg: str, base: str, seed: int) -> str:
    """Имя конфига-носителя: k1 — исходный (сид 42) либо `zs<seed>_`; k3/k5 — `zk<K>s<seed>_`."""
    if base == "k1":
        return cfg if seed == 42 else f"zs{seed}_{cfg}"
    return f"zk{base[1:]}s{seed}_{cfg}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="k3", choices=["k1", "k3", "k5"])
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue, made = [], []

    for tag, cfg in CFGS.items():
        src_file = CDIR / f"{src_name(cfg, a.base, a.seed)}.json"
        src = json.loads(src_file.read_text())

        def put(suffix: str, sizing: dict, vol_state: bool = False) -> None:
            c = copy.deepcopy(src)
            c["macross"]["sizing"] = sizing
            if vol_state:
                c["macross"].setdefault("vol_state", {})["enabled"] = True
                c["macross"]["vol_state"].setdefault("log_entries", False)
            name = f"zsz_{tag}_{suffix}"
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZSZ\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            made.append((name, cfg, suffix))

        # контроль: тот же носитель без сайзинга (нужен для сверки числа сделок и базы сравнения)
        c0 = copy.deepcopy(src)
        c0["macross"].pop("sizing", None)
        n0 = f"zsz_{tag}_none"
        c0["freqai"]["identifier"] = n0
        c0["bot_name"] = f"MACross-2H-{n0}"
        if a.write:
            (CDIR / f"{n0}.json").write_text(json.dumps(c0, indent=2, ensure_ascii=False) + "\n")
        queue.append(f"ZSZ\tm2h/{n0}\t-\tXGBoostMultiMACross\n")
        made.append((n0, cfg, "контроль без сайзинга"))

        for up, dn in WTREND:
            put(f"w{up:g}_{dn:g}", {"wtrend": {"up": up, "down": dn}})
        for lo, mid, hi in VOL:
            put(f"v{lo:g}_{mid:g}_{hi:g}", {"vol": {"lo": lo, "mid": mid, "hi": hi}}, vol_state=True)
        for nt in NATR:
            put(f"n{nt}", {"natr_target": nt})

    if a.write:
        (OUT / "run_queue_zsz.tsv").write_text("".join(queue))
    print(f"этап 2 (сайзинг): {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов; "
          f"носитель {a.base}, сид {a.seed}")
    for n, cfg, s in made:
        print(f"  {n:26s} ← {cfg} · {s}")


if __name__ == "__main__":
    main()
