#!/usr/bin/env python3
"""Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_summary_pool.py` (не меняется): сводка всех вариантов ЭШЕЛОНА 4 (префикс t4) и ZEC-линии по zip.
Отличия от t3:
  • маски INC / EXC — фазы `t4*` (исключены регрессии `_t4reg` / `_t4xreg`, AUC `t4a_`, hold-out `t4p5h*_` / `t4p5uh_`, как t3p5h_ в эшелоне 3);
  • годы — ОКНО ПАРЫ И КЛАССА (`_m2h_t4_win.py`, бриф §1.1) вместо общего 2022–2026: в `years` попадают только годы окна (zip вне окна — например,
    неполный ML-год из проверки окон Итерации 0 — игнорируются); конфиг без zip какого-либо IS-года окна в пул не идёт (как в t3 — без любого года < 2026);
    у ZEC (приложение) окно эшелона 3 — 2022–2026, IS 2022–2025;
  • в запись добавлено `win`: {"Y": годы окна с 2026, "IS": IS-годы} — рендеры и ноги считают метрики по нему;
  • поиск имён — по `*_2025.zip` (у SUI с ML нет 2024; 2025 есть во всех окнах), было `*_2024.zip`;
  • класс ML = `freqai.enabled` (как `_m2h_t4_win.is_ml_cfg`; в t3 было `bool(freqai)`) — у конфигов эшелона 4 совпадает.
Просадка DD — по закрытым сделкам годов окна (годовые бэктесты склеены по времени). Нет JSON конфига у t4-имени — запись пропускается (класс не определить),
предупреждение в stderr. Выход — JSON-список в stdout. Запуск на хосте VPS-2, стандартная библиотека:
  python3 analytics/runs/_m2h_t4_summary_pool.py > pool.json
Исходная шапка: Сводка всех вариантов ЭШЕЛОНА 3 (префикс t3; копия _m2h_t2_summary_pool.py 13.10.2026 — меняются только маски INC / EXC) и ZEC-линии по zip сделок
(запуск на хосте VPS-2, стандартная библиотека). Для каждого конфига (имя без года): по годам — Σ USDT, PF, N, Σ стейков; максимальная просадка накопленного
результата по дате закрытия сделок (годовые бэктесты склеены по времени); секции конфига для описания (macross, freqai-ключи).
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import WIN, is_years, years  # noqa: E402

ZDIRS = ["/root/freqtrade-ai/backtest_results/m2h/m2h", "/root/freqtrade-ai/_restore_zec/zips"]
CDIR = "/root/freqtrade-ai/configs/pairs/m2h"
T3_YEARS = (2022, 2023, 2024, 2025, 2026)          # окно ZEC (приложение) — как в эшелоне 3
T3_IS = (2022, 2023, 2024, 2025)
SCAN_YEAR = 2025                                   # год, по zip которого ищутся имена (есть во всех окнах §1.1)

INC = re.compile(r"^(t4p1_|t4g_|t4s_|t4u_|t4ub_|t4bx_|t4ix_|t4ixc_|t4ixm_|t4p3_|t4p3b_|t4p3c_|t4p4_|t4p4x_|t4p4c_|t4p4cx_|t4p5b_|"
                 r""
                 r"zvt_|zvtD_|zd_|zs42_|zs44_|zs46_|zk\d+s\d+_|zsz_|zic_|zex_|zex2_|zcb_|zcs_|zbl_|z1_zec_e520_s3_h36_zvt$)")
EXC = re.compile(r"(_regr|_x6reg|_t2reg|_t2xreg|_t3reg|_t3xreg|_t4reg|_t4xreg|_smk$|^t4a_|^t4p5h[a-z]*_|^t4p5uh_)")


def win(pair: str | None, ml: bool) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """(годы окна с 2026, IS-годы) пары и класса; пары вне эшелона 4 (ZEC) — окно эшелона 3."""
    if pair in WIN:
        return years(pair, ml), is_years(pair, ml)
    return T3_YEARS, T3_IS


def zip_path(cfg: str, y: int) -> str | None:
    for d in ZDIRS:
        p = f"{d}/{cfg}_{y}.zip"
        if os.path.exists(p):
            return p
    return None


def trades(p: str) -> list[tuple[int, float, float]]:
    with zipfile.ZipFile(p) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    out = []
    for s in d["strategy"].values():
        for t in s["trades"]:
            out.append((int(t["close_timestamp"]), float(t["profit_abs"]), float(t.get("stake_amount") or 0.0)))
    return out


def cfg_desc(cfg: str) -> dict:
    """Секции конфига для описания (как в t3) + класс ML по `freqai.enabled`."""
    cp = f"{CDIR}/{cfg}.json"
    if not os.path.exists(cp):
        return {}
    j = json.load(open(cp))
    fa = j.get("freqai") or {}
    mp = fa.get("model_training_parameters") or {}
    return {"pair": j["exchange"]["pair_whitelist"][0].split("/")[0], "macross": j.get("macross") or {},
            "ml": bool(fa.get("enabled")), "heads": fa.get("macross_heads"), "train": fa.get("train_period_days"),
            "bt": fa.get("backtest_period_days"), "seed": mp.get("seed"), "k": mp.get("seed_ensemble_k"),
            "wmul": fa.get("macross_sample_weight_multiplier"), "emb": fa.get("macross_embargo_bars"),
            "natrw": fa.get("macross_natr_weight"),
            "ts": (fa.get("data_split_parameters") or {}).get("test_size"),
            "strategy": j.get("strategy"), "position_stacking": j.get("position_stacking"),
            "mot": j.get("max_open_trades")}


def main() -> None:
    names: set[str] = set()
    for d in ZDIRS:
        for p in glob.glob(f"{d}/*_{SCAN_YEAR}.zip"):
            n = os.path.basename(p)[: -len(f"_{SCAN_YEAR}.zip")]
            if INC.search(n) and not EXC.search(n):
                names.add(n)
    res = []
    for cfg in sorted(names):
        c = cfg_desc(cfg)
        if not c and cfg.startswith("t4"):
            print(f"нет конфига {cfg}.json — класс и окно не определить, пропуск", file=sys.stderr)
            continue
        Y, IS = win(c.get("pair"), bool(c.get("ml")))
        yrs, alltr, ok = {}, [], True
        for y in Y:                                            # t4: только годы окна пары и класса
            p = zip_path(cfg, y)
            if p is None:
                if y in IS:
                    ok = False
                continue
            t = trades(p)
            pr = [x[1] for x in t]
            w, l = sum(x for x in pr if x > 0), -sum(x for x in pr if x < 0)
            yrs[y] = {"S": round(sum(pr), 2), "PF": (round(w / l, 3) if l > 0 else (99.0 if w > 0 else 0.0)), "N": len(pr),
                      "ST": round(sum(x[2] for x in t), 2)}
            alltr += t
        if not ok:
            continue
        alltr.sort()
        cum = peak = dd = 0.0
        for _, pr, _ in alltr:
            cum += pr
            peak = max(peak, cum)
            dd = max(dd, peak - cum)
        res.append({"cfg": cfg, "years": yrs, "DD": round(dd, 1), "cfgd": c, "win": {"Y": list(Y), "IS": list(IS)}})
    json.dump(res, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main()
