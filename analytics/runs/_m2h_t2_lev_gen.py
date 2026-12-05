#!/usr/bin/env python3
"""Эшелон 2 — ноги портфелей П1–П3 (состав 13.10) при плече 5 и 10 (решение пользователя 15.10.2026) + регрессия копий движков при плече 3.

Конфиг ноги копируется в `t2L{плечо}_<конфиг>`; плечо — ключ `macross.leverage` (читают только копии движков `strategies_macross2h_lev` / `strategies_macross2h_pf_lev`);
у `t2L3_*` ключа нет — регрессия «копия = исходный движок». Стейк (маржа) 100 и кошелёк 1000 — без изменений, позиция = 100 × плечо.
Движок ноги: расширенный (`_pf_lev`), если ветка `t2bx_` или в `macross` есть exit_cross / regime_dcbb / maturn, иначе основной (`_lev`) — как в исходных батчах.
ЗАПУСК (хост VPS-2): python3 analytics/runs/_m2h_t2_lev_gen.py <legs.json> --write
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
EXT_KEYS = ("exit_cross", "regime_dcbb", "maturn")
REG = ("t2ix_ltc_k0.35_m1.5_sz025", "t2p4_dash_E_sc24_l2_c25_em50_tt0.25", "t2p4c_dash_E_sc24_l2_c25_em50_C6", "t2bx_dash_tc2_sz025")


def main() -> None:
    legs = json.load(open(sys.argv[1]))
    do = "--write" in sys.argv
    cfgs = sorted({v[0] for p in legs.values() for v in p["legs"].values()})
    q = {"main": [], "ext": [], "reg_main": [], "reg_ext": []}
    for cfg in cfgs:
        c0 = json.loads((CDIR / f"{cfg}.json").read_text())
        ext = cfg.startswith("t2bx_") or any(c0.get("macross", {}).get(k) for k in EXT_KEYS)   # t2bx считался на расширенном движке
        model = "XGBoostMultiMACross" if "freqai" in c0 else "base"
        for lev in ((3, 5, 10) if cfg in REG else (5, 10)):
            name = f"t2L{lev}_{cfg}"
            c = copy.deepcopy(c0)
            if lev != 3:
                c["macross"]["leverage"] = float(lev)
            c["bot_name"] = f"MACross-2H-{name}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            if do:
                (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
            key = ("reg_" if lev == 3 else "") + ("ext" if ext else "main")
            q[key].append(f"T2LEV\tm2h/{name}\t-\t{model}")
    for k, rows in q.items():
        if do:
            (ROOT / f"run_queue_t2lev_{k}.tsv").write_text("\n".join(rows) + "\n")
        print(k, len(rows), "конфигов", "(ML:", sum(1 for r in rows if r.endswith("XGBoostMultiMACross")), ")")


if __name__ == "__main__":
    main()
