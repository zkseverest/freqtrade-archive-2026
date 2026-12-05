#!/usr/bin/env python3
"""
Разбор батча `g1` (журнал EmV Pool §5.2–5.3): плацебо самого гейта и относительный порог.

Вход: zip результатов (локальные копии) — варианты `g1_<tag><вариант>_s42_<год>.zip` и эталоны
(`ref/`: узлы EmV p60 и лайт-референсы пар). Метрики по годам берутся из JSON внутри zip (stdlib).
Выход: таблицы по парам — ΣIS / PF по годам / N; для плацебо — положение узла EmV среди 10 сдвигов и
двух vr-порогов; для rel — гейт §1 (PF ≥ 1.5 в каждом IS-году) и сравнение с p60 и референсом.
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

NAME_RE = re.compile(r"^(?P<node>.+?)_s(?P<seed>\d+)_(?P<year>\d{4})\.zip$")
IS = {"op520": (2024, 2025)}
DEFAULT_IS = (2023, 2024, 2025)
# tag узла → (референс-узел, узел EmV p60) в каталоге ref/
PAIRS = {
    "xlm520": ("xvg0_ref", "xvg10_EmV"), "op520": ("e3a_op520ref", "e3g_op520p60"),
    "atom1050": ("e4a_atom1050ref", "e4g_atom1050p60"), "xrp1050": ("e1r_xrp1050ref", "e1g_xrp1050p60"),
    "avax520": ("e2r_avax520ref", "e2g_avax520p60"), "doge1050": ("e3a_doge1050ref", "e3g_doge1050p60"),
    "band1050": ("e3a_band1050ref", "e3g_band1050p60"), "fil1050": ("e3a_fil1050ref", "e3g_fil1050p60"),
    "xrp520": ("e4a_xrp520ref", "e4g_xrp520p60"), "inch20100": ("e4a_inch20100ref", "e4g_inch20100p60"),
}


def read_zip(path: Path) -> dict:
    """Итоги прогона из zip: N, PnL, PF, DD%."""
    with zipfile.ZipFile(path) as zf:
        js = [m for m in zf.namelist() if m.endswith(".json") and "_config" not in m and "meta" not in m]
        d = json.loads(zf.read(js[0]))
    s = list(d["strategy"].values())[0]
    return {"N": s["total_trades"], "pnl": s["profit_total_abs"], "pf": s.get("profit_factor", 0.0) or 0.0,
            "dd": s.get("max_relative_drawdown", 0.0) * 100}


def collect(dirs: list[Path]) -> dict[str, dict[int, dict]]:
    out: dict[str, dict[int, dict]] = defaultdict(dict)
    for d in dirs:
        for z in d.glob("*.zip"):
            m = NAME_RE.match(z.name)
            if m and m["seed"] == "42":
                out[m["node"]][int(m["year"])] = read_zip(z)
    return out


def row(node: str, res: dict[int, dict], is_years: tuple[int, ...]) -> dict:
    yrs = {y: res.get(y) for y in is_years}
    have = all(v is not None for v in yrs.values())
    sum_is = sum(v["pnl"] for v in yrs.values() if v) if have else float("nan")
    pfs = [v["pf"] for v in yrs.values() if v]
    gate = have and all(p >= 1.5 for p in pfs)
    return {"node": node, "sum": sum_is, "gate": gate, "years": yrs, "N": sum(v["N"] for v in yrs.values() if v)}


def fmt_years(yrs: dict) -> str:
    return " · ".join(f"{y}: {v['pf']:.2f}/{v['pnl']:+.0f}/{v['N']}" if v else f"{y}: —" for y, v in yrs.items())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--g1", default="/home/dev/trade/user-data-ai/backtest_results/emv_gate/g1")
    ap.add_argument("--ref", default="/home/dev/trade/user-data-ai/backtest_results/emv_gate/ref")
    args = ap.parse_args()
    res = collect([Path(args.g1)])
    ref = collect([Path(args.ref)])

    print("=== 5.2 ПЛАЦЕБО ГЕЙТА (сид 42; ячейка = PF/PnL/N по году) ===")
    for tag in ("xlm520", "op520", "atom1050"):
        is_years = IS.get(tag, DEFAULT_IS)
        ref_node, emv_node = PAIRS[tag]
        emv = row(emv_node, ref.get(emv_node, {}), is_years)
        base = row(ref_node, ref.get(ref_node, {}), is_years)
        shifts = [row(n, r, is_years) for n, r in res.items() if n.startswith(f"g1_{tag}shift")]
        shifts.sort(key=lambda r: r["sum"])
        vr = {k: row(f"g1_{tag}{k}", res.get(f"g1_{tag}{k}", {}), is_years) for k in ("vrlow", "vrhigh")}
        print(f"\n--- {tag}: EmV p60 ΣIS {emv['sum']:+.1f} (гейт {'✔' if emv['gate'] else '✘'}; {fmt_years(emv['years'])})"
              f" · референс {base['sum']:+.1f} ({fmt_years(base['years'])})")
        sums = [s["sum"] for s in shifts if s["sum"] == s["sum"]]
        if sums:
            above = sum(1 for s in sums if s < emv["sum"])
            passed = sum(1 for s in shifts if s["gate"])
            print(f"    сдвиги ({len(sums)}): мин {min(sums):+.1f} · медиана {sorted(sums)[len(sums)//2]:+.1f} · макс {max(sums):+.1f}"
                  f" · EmV выше {above}/{len(sums)} · гейт §1 прошли {passed}/{len(shifts)}")
            for s in shifts:
                print(f"      {s['node']:28s} {s['sum']:+8.1f} {'✔' if s['gate'] else '✘'}  {fmt_years(s['years'])}")
        for k, v in vr.items():
            if v["sum"] == v["sum"]:
                print(f"    {k:7s} {v['sum']:+8.1f} {'✔' if v['gate'] else '✘'}  {fmt_years(v['years'])}")

    print("\n=== 5.3 ОТНОСИТЕЛЬНЫЙ ПОРОГ rel10/20/30 (сид 42) ===")
    for tag, (ref_node, emv_node) in PAIRS.items():
        is_years = IS.get(tag, DEFAULT_IS)
        base = row(ref_node, ref.get(ref_node, {}), is_years)
        emv = row(emv_node, ref.get(emv_node, {}), is_years)
        print(f"\n--- {tag}: референс {base['sum']:+.1f} ({fmt_years(base['years'])}) · p60 {emv['sum']:+.1f} "
              f"{'✔' if emv['gate'] else '✘'} ({fmt_years(emv['years'])})")
        for k in ("rel10", "rel20", "rel30"):
            n = f"g1_{tag}{k}"
            if n in res:
                r = row(n, res[n], is_years)
                print(f"    {k:6s} {r['sum']:+8.1f} {'✔' if r['gate'] else '✘'}  N {r['N']:3d}  {fmt_years(r['years'])}")


if __name__ == "__main__":
    main()
