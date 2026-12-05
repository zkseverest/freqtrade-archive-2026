#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_interim.py` (не меняется): отличия — фазы `t4*`, реестр `analytics/runs/m2h/t4/frames.json`
(пары OP, SUI), колонка «окно IS» (берётся из CSV `_m2h_t4_table.py`, поле `win`: без ML OP 2023–2025, SUI 2024–2025 — бриф §1.1); все строки
промежуточного отчёта — без ML, поэтому окно у варианта и у его базы «чемпион» одно и то же (сравнение К2 — внутри класса «без ML», на окне без ML пары).
Исходная шапка: Эшелон 3 MACross-2h — отбор для промежуточного отчёта 1 (копия `_m2h_t2_interim.py` 13.10.2026; реестр `analytics/runs/m2h/t3/frames.json`) по CSV `_m2h_t3_table.py`.

Вход: CSV фаз 1 (только строки каркаса «чемпион» из frames.json), 1b, 1c (несколько CSV: t4s, t4ix, t4bx, t4ixc — фаза по префиксу конфига).
Выход (stdout, Markdown), только варианты без ML:
  1) варианты, выполняющие ориентиры: экв. при стейке 100 ≥ 300 USDT/год И PF ср IS ≥ 1.5 И 2026 Σ ≥ 0; колонки «IS-годы ≥ 0» (PF мин ≥ 1) и
     «К2» (выше собственной базы пары по экв. И по PF мин — бриф §1);
  2) ближайшие — выполнены 2 из 3 условий (что не хватает — словами), до `--near` на пару по экв.;
  3) лучший вариант пары по экв. среди всех без ML (фазы 1 / 1b / 1c) против базы.
Экв. при стейке 100 — из CSV `_m2h_t4_table.py` (100·Σ USDT IS / Σ стейков IS × сделок/год IS, по IS-годам окна пары без ML).
Только stdlib. ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_interim.py --p1 … --g1b … --g1c a.csv b.csv … [--near 3]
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


# фаза по префиксу конфига (для CSV фазы 1c, где смешаны t4s / t4ix / t4bx / t4ixc)
PHASE = {"t4p1": "1", "t4g": "1b", "t4s": "1c", "t4ix": "1c докупка", "t4bx": "1c выходы", "t4ixc": "1c связки"}


def load(path: str, phase: str) -> list[dict]:
    rows = []
    for r in csv.DictReader(open(path)):
        r["phase"] = phase or PHASE.get(r["cfg"].split("_")[0], "1c")
        for k in ("eq100_year", "usdt_year", "pf_avg", "pf_min", "n_year", "dd_is", "s2026"):
            r[k] = num(r[k])
        r["win"] = r.get("win") or "?"                                  # t4: окно IS строки (CSV `_m2h_t4_table.py`)
        rows.append(r)
    return rows


def checks(r: dict) -> tuple[bool, bool, bool]:
    return r["eq100_year"] >= 300, r["pf_avg"] >= 1.5, r["s2026"] >= 0


def line(r: dict, base: dict | None) -> str:
    isy = "✔" if r["pf_min"] >= 1.0 else "—"
    k2 = "✔" if base and r["eq100_year"] > base["eq100_year"] and r["pf_min"] > base["pf_min"] else "—"
    return (f"| {r['pair']} | {r['phase']} | `{r['cfg']}` | {r['layers']} | {r['win']} | {r['usdt_year']:+.0f} | {r['eq100_year']:+.0f} | {r['pf_avg']:.2f} | "
            f"{r['pf_min']:.2f} | {r['n_year']:.1f} | {r['dd_is']:.0f} | {r['s2026']:+.0f} | {isy} | {k2} |")


HDR = ("| пара | фаза | конфиг | паспорт (ML: нет) | окно IS | USDT/год факт | экв. стейк 100 | PF ср IS | PF мин IS | сделок/год | DD USDT | 2026 Σ | IS-годы ≥ 0 | "
       "К2 (выше базы по экв. и PF мин) |",
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--p1", required=True)
    ap.add_argument("--g1b", required=True)
    ap.add_argument("--g1c", nargs="*", default=[])
    ap.add_argument("--frames", default="analytics/runs/m2h/t4/frames.json")
    ap.add_argument("--near", type=int, default=3)
    a = ap.parse_args()
    fr = json.load(open(a.frames))
    champ = {v["ch_cfg"] for v in fr.values()}
    rows = [r for r in load(a.p1, "1") if r["cfg"] in champ] + load(a.g1b, "1b")
    for g in a.g1c:
        rows += load(g, "")
    seen, uniq = set(), []
    for r in rows:
        if r["cfg"] in seen or not r["ml"].startswith("нет"):          # промежуточный отчёт — только без ML (бриф §2, §4)
            continue
        seen.add(r["cfg"])
        uniq.append(r)
    base = {r["pair"]: r for r in uniq if r["cfg"] in champ}
    pairs = [p for p in fr if any(r["pair"] == p for r in uniq)]
    print("Окна IS без ML (бриф §1.1): OP 2023–2025, SUI 2024–2025; 2026 = январь–август, вне отбора. Экв. = 100·Σ USDT IS / Σ стейков IS × сделок/год IS.\n")
    print("#### Варианты без ML, выполняющие ориентиры (экв. ≥ 300 USDT/год И PF ср ≥ 1.5 И 2026 ≥ 0)\n")
    ok = [r for r in uniq if all(checks(r))]
    print("\n".join(HDR))
    for p in pairs:
        for r in sorted([r for r in ok if r["pair"] == p], key=lambda r: -r["eq100_year"]):
            print(line(r, base.get(p)))
    if not ok:
        print("| — | | нет | | | | | | | | | | | |")
    print("\n#### Ближайшие к ориентирам (2 из 3 условий; не хватает — в последней колонке)\n")
    print(HDR[0] + " не хватает |")
    print(HDR[1] + "---|")
    names = ("экв. ≥ 300", "PF ср ≥ 1.5", "2026 ≥ 0")
    for p in pairs:
        near = [r for r in uniq if r["pair"] == p and sum(checks(r)) == 2]
        for r in sorted(near, key=lambda r: -r["eq100_year"])[: a.near]:
            miss = [n for n, c in zip(names, checks(r)) if not c][0]
            print(line(r, base.get(p))[:-1] + f" | {miss} |")
    print("\n#### Лучший вариант пары по экв. среди всех без ML (фазы 1 / 1b / 1c) против базы «чемпион»\n")
    print("| пара | окно IS | база: экв. / PF ср / PF мин / 2026 | лучший по экв. | фаза | экв. | PF ср | PF мин | 2026 Σ | вариантов без ML |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for p in pairs:
        cand = [r for r in uniq if r["pair"] == p]
        b, best = base.get(p), max(cand, key=lambda r: r["eq100_year"])
        bs = f"{b['eq100_year']:+.0f} / {b['pf_avg']:.2f} / {b['pf_min']:.2f} / {b['s2026']:+.0f}" if b else "—"
        print(f"| {p} | {best['win']} | {bs} | `{best['cfg']}` | {best['phase']} | {best['eq100_year']:+.0f} | {best['pf_avg']:.2f} | {best['pf_min']:.2f} | "
              f"{best['s2026']:+.0f} | {len(cand)} |")


if __name__ == "__main__":
    main()
