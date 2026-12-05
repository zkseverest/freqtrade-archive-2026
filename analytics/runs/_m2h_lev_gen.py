#!/usr/bin/env python3
"""Ноги итоговых портфелей эшелонов при плече 5 и 10 (решение пользователя 16.10.2026: общие портфели по всем эшелонам, плечо 3 / 5 / 10).

Конфиг ноги → `<tag>L{плечо}_<конфиг>`; плечо — ключ `macross.leverage` (читают только копии движков `strategies_macross2h_lev` / `strategies_macross2h_pf_lev`, 15.10);
у `L3` ключа нет — регрессия «копия = исходный движок» или пересчёт ноги, чьи zip выгружены в S3. Стейк-маржа и кошелёк — без изменений.
Движок ноги: расширенный, если ветка `t2bx_` / `t3bx_` или в `macross` есть exit_cross / regime_dcbb / maturn; иначе основной (как в исходных батчах).
ЗАПУСК (хост VPS-2): python3 analytics/runs/_m2h_lev_gen.py <файл со списком конфигов> <tag> [--l3 cfg1,cfg2] --write
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
EXT_KEYS = ("exit_cross", "regime_dcbb", "maturn")


def main() -> None:
    cfgs = [x.strip() for x in Path(sys.argv[1]).read_text().split() if x.strip()]
    tag = sys.argv[2]
    l3 = sys.argv[sys.argv.index("--l3") + 1].split(",") if "--l3" in sys.argv else []
    do = "--write" in sys.argv
    q = {"main": [], "ext": [], "l3_main": [], "l3_ext": []}
    for cfg in sorted(set(cfgs)):
        c0 = json.loads((CDIR / f"{cfg}.json").read_text())
        ext = cfg.startswith(("t2bx_", "t3bx_")) or any(c0.get("macross", {}).get(k) for k in EXT_KEYS)
        model = "XGBoostMultiMACross" if "freqai" in c0 else "base"
        for lev in ((3, 5, 10) if cfg in l3 else (5, 10)):
            name = f"{tag}L{lev}_{cfg}"
            c = copy.deepcopy(c0)
            if lev != 3:
                c["macross"]["leverage"] = float(lev)
            c["bot_name"] = f"MACross-2H-{name}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            if do:
                (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
            key = ("l3_" if lev == 3 else "") + ("ext" if ext else "main")
            q[key].append(f"{tag.upper()}LEV\tm2h/{name}\t-\t{model}")
    for k, rows in q.items():
        if do:
            (ROOT / f"run_queue_{tag}lev_{k}.tsv").write_text("\n".join(rows) + ("\n" if rows else ""))
        print(tag, k, len(rows), "конфигов, ML", sum(1 for r in rows if r.endswith("XGBoostMultiMACross")))


if __name__ == "__main__":
    main()
