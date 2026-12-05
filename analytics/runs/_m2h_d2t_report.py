"""
Разбор батча `m2d1` ветки MACross-2H (журнал §6.4): DOT/AVAX × dtrend q / trailc против
контроля m1b (батч m2h2, DETAIL=1h) — по образцу `_d4t_report.py` (Sizing_Intra §15).

По паре: ctrl против dq50/dq67/dq75/tr2/tr3/tr6 — Σ IS (2022–2025), PF по годам, худший
maxDD, N, отсечённые входы; критерии: К1 (Σ IS ≥ ctrl), К2 (PF-лет не хуже в большинстве
ИЛИ DD ≤ ctrl), К3-плацебо (500 случайных отсевов того же числа сделок из ctrl > p95 —
только для гейтов, где N уменьшился); V1-профиль = PF ≥ 1.15 в ≥ 3 из 4 IS-лет.

ЗАПУСК (VPS-2, docker): python3 analytics/runs/_m2h_d2t_report.py --dir /work/backtest_results/m2h/m2h
"""
from __future__ import annotations

import argparse
import json
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

PAIRS: list[str] = ["dot", "avax"]
VARS: list[str] = ["ctrl", "dq50", "dq67", "dq75", "tr2", "tr3", "tr6"]
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
# Шаблоны имён zip: ctrl и вариант; {pair}/{var}/{year} подставляются
CTRL_TPL: str = "m1b_{pair}_{year}.zip"
VAR_TPL: str = "m2_{pair}_{var}_{year}.zip"


def read(z: Path) -> dict:
    """Итоги одного годового zip: N, PnL, PF, maxDD %, список PnL сделок."""
    with zipfile.ZipFile(z) as zf:
        js = [x for x in zf.namelist()
              if x.endswith(".json") and "_config" not in x and "meta" not in x]
        s = list(json.loads(zf.read(js[0]))["strategy"].values())[0]
    return {"N": s["total_trades"], "pnl": s["profit_total_abs"],
            "pf": s.get("profit_factor") or 0.0,
            "dd": (s.get("max_relative_drawdown") or 0.0) * 100,
            "trades": [t["profit_abs"] for t in s["trades"]]}


def main() -> None:
    ap = argparse.ArgumentParser(description="Разбор dtrend/trailc против контроля (плацебо)")
    ap.add_argument("--dir", default="/work/backtest_results/m2h/m2h")
    ap.add_argument("--pairs", default=",".join(PAIRS), help="через запятую, lower-case")
    ap.add_argument("--vars", dest="var_list", default=",".join(VARS[1:]))
    ap.add_argument("--ctrl-tpl", dest="ctrl_tpl", default=CTRL_TPL)
    ap.add_argument("--var-tpl", dest="var_tpl", default=VAR_TPL)
    args = ap.parse_args()
    d = Path(args.dir)
    rng = np.random.default_rng(7)
    pairs = args.pairs.split(",")
    var_names = args.var_list.split(",")

    for pair in pairs:
        data: dict[str, dict[int, dict]] = defaultdict(dict)
        for y in YEARS:
            z = d / args.ctrl_tpl.format(pair=pair, year=y)
            if z.exists():
                data["ctrl"][y] = read(z)
            for v in var_names:
                z = d / args.var_tpl.format(pair=pair, var=v, year=y)
                if z.exists():
                    data[v][y] = read(z)
        ctrl = data["ctrl"]
        if not ctrl:
            print(f"\n===== {pair.upper()}: НЕТ КОНТРОЛЯ =====")
            continue
        cis = sum(ctrl[y]["pnl"] for y in IS_YEARS if y in ctrl)
        cdd = max(ctrl[y]["dd"] for y in IS_YEARS if y in ctrl)
        cpf = [ctrl[y]["pf"] for y in IS_YEARS if y in ctrl]
        cn = sum(ctrl[y]["N"] for y in IS_YEARS if y in ctrl)
        c_v1 = sum(1 for x in cpf if x >= 1.15) >= 3
        ctrades = [p for y in IS_YEARS if y in ctrl for p in ctrl[y]["trades"]]
        c_all = {y: f"{ctrl[y]['pnl']:+.0f}/{ctrl[y]['pf']:.2f}" for y in YEARS if y in ctrl}
        print(f"\n===== {pair.upper()} · ctrl Σ IS {cis:+8.1f} · PF IS "
              f"{'/'.join(f'{x:.2f}' for x in cpf)} · DD {cdd:.2f} · N {cn} · "
              f"V1: {'да' if c_v1 else 'нет'} · по годам {c_all} =====")
        for v in var_names:
            if not data[v]:
                print(f"  {v}: НЕТ ДАННЫХ")
                continue
            r = data[v]
            sis = sum(r[y]["pnl"] for y in IS_YEARS if y in r)
            dd = max(r[y]["dd"] for y in IS_YEARS if y in r)
            pfs = [r[y]["pf"] for y in IS_YEARS if y in r]
            n = sum(r[y]["N"] for y in IS_YEARS if y in r)
            cut = cn - n
            k1 = sis >= cis
            pf_ok = sum(1 for a, b in zip(pfs, cpf) if a >= b) >= (len(cpf) + 1) // 2
            k2 = pf_ok or dd <= cdd
            k3txt = "—"
            if k1 and k2 and 0 < cut < len(ctrades):
                sims = np.array([np.sum(rng.choice(ctrades, size=len(ctrades) - cut,
                                                   replace=False)) for _ in range(500)])
                pct = float((sims < sis).mean() * 100)
                k3txt = f"плацебо {pct:.1f}" + (" ✓>p95" if pct > 95 else "")
            v1 = sum(1 for x in pfs if x >= 1.15) >= 3
            y26 = f"{r[2026]['pnl']:+.0f}/{r[2026]['pf']:.2f}" if 2026 in r else "—"
            y21 = f"{r[2021]['pnl']:+.0f}/{r[2021]['pf']:.2f}" if 2021 in r else "—"
            print(f"  {v}: Σ IS {sis:+8.1f} (Δ {sis - cis:+7.1f})  PF "
                  f"{'/'.join(f'{x:.2f}' for x in pfs)}  DD {dd:5.2f}  N {n} (−{cut})  "
                  f"К1 {'✓' if k1 else '✗'} К2 {'✓' if k2 else '✗'}  {k3txt}  "
                  f"V1 {'ДА' if v1 else 'нет'}  2021 {y21}  2026 {y26}")


if __name__ == "__main__":
    main()
