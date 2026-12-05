#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h — отбор для промежуточного отчёта 1 (бриф Tier2 §11.2, 08.10.2026) по CSV таблиц `_m2h_t2_table.py`.

Вход: CSV фаз 1 (только строки каркаса «чемпион» из frames.json), 1b, 1c. Выход (stdout, Markdown):
  1) варианты, выполняющие ориентиры: экв. при стейке 100 ≥ 300 USDT/год И PF ср IS ≥ 1.5 И 2026 Σ ≥ 0;
  2) ближайшие — выполнены 2 из 3 условий (что не хватает — словами), до `--near` на пару по экв.;
  3) сигнал (в) отбора в ступень B: лучший вариант базы или базы с фильтром (фазы 1 / 1b) — экв. ≥ 150 И PF ср ≥ 1.2.
Только stdlib. ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t2_interim.py --p1 … --g1b … --g1c … [--near 3]
"""
from __future__ import annotations

import argparse
import csv
import json


def num(x: str) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def load(path: str, phase: str) -> list[dict]:
    rows = []
    for r in csv.DictReader(open(path)):
        r["phase"] = phase
        for k in ("eq100_year", "usdt_year", "pf_avg", "pf_min", "n_year", "dd_is", "s2026"):
            r[k] = num(r[k])
        rows.append(r)
    return rows


def checks(r: dict) -> tuple[bool, bool, bool]:
    return r["eq100_year"] >= 300, r["pf_avg"] >= 1.5, r["s2026"] >= 0


def line(r: dict) -> str:
    return (f"| {r['pair']} | {r['phase']} | `{r['cfg']}` | {r['layers']} | {r['usdt_year']:+.0f} | {r['eq100_year']:+.0f} | {r['pf_avg']:.2f} | "
            f"{r['pf_min']:.2f} | {r['n_year']:.1f} | {r['dd_is']:.0f} | {r['s2026']:+.0f} |")


HDR = ("| пара | фаза | конфиг | паспорт (ML: нет) | USDT/год факт | экв. стейк 100 | PF ср | PF мин | сделок/год | DD USDT | 2026 Σ |",
       "|---|---|---|---|---|---|---|---|---|---|---|")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--p1", required=True)
    ap.add_argument("--g1b", required=True)
    ap.add_argument("--g1c", default="")
    ap.add_argument("--frames", default="analytics/runs/m2h/t2/frames.json")
    ap.add_argument("--near", type=int, default=3)
    a = ap.parse_args()
    fr = json.load(open(a.frames))
    champ = {v["ch_cfg"] for v in fr.values()}
    rows = [r for r in load(a.p1, "1") if r["cfg"] in champ] + load(a.g1b, "1b") + (load(a.g1c, "1c") if a.g1c else [])
    seen, uniq = set(), []
    for r in rows:
        if r["cfg"] in seen:
            continue
        seen.add(r["cfg"])
        uniq.append(r)
    pairs = sorted({r["pair"] for r in uniq})
    print("#### Варианты без ML, выполняющие ориентиры (экв. ≥ 300 USDT/год И PF ср ≥ 1.5 И 2026 ≥ 0)\n")
    ok = [r for r in uniq if all(checks(r))]
    print("\n".join(HDR))
    for r in sorted(ok, key=lambda r: (r["pair"], -r["eq100_year"])):
        print(line(r))
    if not ok:
        print("| — | | нет | | | | | | | | |")
    print("\n#### Ближайшие к ориентирам (2 из 3 условий; не хватает — в последней колонке)\n")
    print(HDR[0] + " не хватает |")
    print(HDR[1] + "---|")
    names = ("экв. ≥ 300", "PF ср ≥ 1.5", "2026 ≥ 0")
    for p in pairs:
        near = [r for r in uniq if r["pair"] == p and sum(checks(r)) == 2]
        for r in sorted(near, key=lambda r: -r["eq100_year"])[: a.near]:
            miss = [n for n, c in zip(names, checks(r)) if not c][0]
            print(line(r)[:-1] + f" | {miss} |")
    print("\n#### Сигнал (в) отбора в ступень B: лучший вариант базы / базы с фильтром (фазы 1 и 1b) — экв. ≥ 150 И PF ср ≥ 1.2\n")
    print("| пара | лучший по экв. (фазы 1 / 1b) | экв. | PF ср | сигнал (в) | вариантов фаз 1 / 1b с (в) |")
    print("|---|---|---|---|---|---|")
    for p in pairs:
        cand = [r for r in uniq if r["pair"] == p and r["phase"] in ("1", "1b")]
        good = [r for r in cand if r["eq100_year"] >= 150 and r["pf_avg"] >= 1.2]
        best = max(good or cand, key=lambda r: r["eq100_year"])
        print(f"| {p} | `{best['cfg']}` | {best['eq100_year']:+.0f} | {best['pf_avg']:.2f} | {'✔' if good else '—'} | {len(good)} / {len(cand)} |")


if __name__ == "__main__":
    main()
