#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §15.1 (поправка v4, решение пользователя 20.10.2026) — состав «все модификации OP» для прогонов при плече 5 и 10.

Состав: конфиги OP итогового пула эшелона 4 (`analytics/runs/m2h/t4/final/pool.json`, cfgd.pair = OP; без ML и ML, включая `t4p5b_*`) + freqtrade-варианты v2 / v3 / v3.2
(`t4v2l1_*`, `t4v2m6_*`, `t4v2l2_*`, `t4v3f_*`, `t4v32h_op_*` — только сид 42). Исключены: hold-out `t4p5h*`, непрерывные AUC / R0 `t4a_*`, `t4v2a_*`, `t4v32a_*`, копии сидов 44 / 46
(кроме сидов A C1 опоры `t4v2s_op_C1_s44/_s46` — отдельная строка брифа), SUI.
Движок (основной / расширенный) — по исходнику стратегии внутри zip исходного прогона (`*_MACross*.py` с `maturn` → расширенный `_pf`): так конфиг считается тем же движком,
что в v1 / v2 / v3. Нет zip — правило `_m2h_lev_gen.py` (префикс t2bx_ / t3bx_ или ключи exit_cross / regime_dcbb / maturn), с пометкой.
Ключевые объекты (веха 1): база, вариант без ML с К3, A, A C1, та же конструкция без ML для A C1 (`t4p5b`), сиды 44 / 46 A C1.
Выход: `analytics/runs/m2h/t4v4/list_all.tsv` (cfg, ml, eng, grp, src_zip), `key.txt`, `rest.txt` (списки для `_m2h_lev_gen.py`).
Запуск (хост VPS-2): python3 analytics/runs/_m2h_t4v4_list.py
"""
from __future__ import annotations

import json
import re
import zipfile
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
ZDIR = ROOT / "backtest_results/m2h/m2h"
OUT = ROOT / "analytics/runs/m2h/t4v4"
EXT_KEYS = ("exit_cross", "regime_dcbb", "maturn")
KEY = ["t4p1_op_e10_40_s3t6_h48", "t4ix_op_k0.35_m3_sz05", "t4p3_op_tp24_c25", "t4p4c_op_tp24_c25_em60_C1", "t4p5b_op_tp24_c25_em60_C1",
       "t4v2s_op_C1_s44", "t4v2s_op_C1_s46"]
EXCL = re.compile(r"^(t4p5h|t4a_|t4v2a_|t4v32a_)")
V234 = re.compile(r"^(t4v2l1_|t4v2m6_|t4v2l2_|t4v3f_|t4v32h_op_)")
SEED = re.compile(r"_s4[46]$")


def engine_of(cfg: str, c: dict) -> tuple[str, str]:
    """Движок исходного прогона: по исходнику стратегии в zip (первый найденный год); иначе — правило `_m2h_lev_gen.py`."""
    for y in (2024, 2023, 2025, 2026):
        z = ZDIR / f"{cfg}_{y}.zip"
        if z.exists():
            with zipfile.ZipFile(z) as f:
                py = [n for n in f.namelist() if n.endswith(".py")]
                if py:
                    return ("ext" if "maturn" in f.read(py[0]).decode() else "main"), z.name
    ext = cfg.startswith(("t2bx_", "t3bx_")) or any(c.get("macross", {}).get(k) for k in EXT_KEYS)
    return ("ext" if ext else "main"), "нет zip — правило генератора"


def main() -> None:
    pool = json.loads((ROOT / "analytics/runs/m2h/t4/final/pool.json").read_text())
    names = {r["cfg"] for r in pool if (r.get("cfgd") or {}).get("pair") == "OP"}
    n_pool = len(names)
    names = {n for n in names if not EXCL.match(n) and not SEED.search(n)}
    v234 = {p.stem for p in CDIR.glob("t4*.json") if V234.match(p.stem) and not SEED.search(p.stem)}
    names |= v234 | set(KEY)
    rows, miss = [], []
    for n in sorted(names):
        p = CDIR / f"{n}.json"
        if not p.exists():
            miss.append(n)
            continue
        c = json.loads(p.read_text())
        eng, src = engine_of(n, c)
        rows.append((n, "ml" if "freqai" in c else "base", eng, "key" if n in KEY else "rest", src))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "list_all.tsv").write_text("cfg\tml\teng\tgrp\tsrc\n" + "".join("\t".join(r) + "\n" for r in rows))
    for g in ("key", "rest"):
        (OUT / f"{g}.txt").write_text("".join(r[0] + "\n" for r in rows if r[3] == g))
    print(f"пул OP: {n_pool}; после исключений + v2 / v3 / v3.2 ({len(v234)}) + ключевые: {len(rows)}; нет конфига: {miss}")
    for g in ("key", "rest"):
        for ml in ("base", "ml"):
            for eng in ("main", "ext"):
                k = [r for r in rows if r[3] == g and r[1] == ml and r[2] == eng]
                if k:
                    print(f"  {g} · {ml} · {eng}: {len(k)}")
    nb = sum(1 for r in rows if r[1] == "base")
    nm = len(rows) - nb
    print(f"прогонов при плече 5 и 10: без ML {nb} × 4 года × 2 = {nb * 8}, ML {nm} × 3 × 2 = {nm * 6}, всего {nb * 8 + nm * 6}")
    print("без zip (правило генератора):", [r[0] for r in rows if r[4].startswith("нет zip")])
    lg = [r[0] for r in rows if r[2] == "ext" and not (r[0].startswith(("t2bx_", "t3bx_")))]
    print(f"расширенный по zip, но вне префиксов t2bx_/t3bx_ ({len(lg)}):", lg[:12], "…" if len(lg) > 12 else "")


if __name__ == "__main__":
    main()
