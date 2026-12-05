#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h — таблица отбора в ступень B (Т2, бриф Tier2 §4 «отбор в ступень B», пре-регистрация) по CSV таблиц `_m2h_t2_table.py` и auc.csv.

Пара идёт в ступень B, если ХОТЯ БЫ ОДНО:
  (а) любой из 4 конвейеров U2 (`t2u_<пара>_s{1,2}l{1,2}`) выше собственной базы «чемпион» по экв. деньгам И по PF мин при 2026 ≥ 0 — или выполняет ориентиры
      (экв. ≥ 300 И PF ср ≥ 1.5 И 2026 ≥ 0);
  (б) AUC IS вне обучения ≥ 0.55 у любой головы `mae` / `sl` / `r` (фаза 0, `auc.csv`);
  (в) лучший вариант базы / базы с фильтром (фазы 1 / 1b): экв. ≥ 150 И PF ср ≥ 1.2.
Порядок ступени B — по числу сигналов (3 → 2 → 1), затем по экв. лучшего варианта ступени A (любой фазы).
Выход: Markdown (stdout) + `--json` {"order": [...], "signals": {...}}. Только stdlib. Запуск (VPS-2, /root/freqtrade-ai):
  python3 analytics/runs/_m2h_t2_stageA.py --u2 analytics/runs/m2h/t2/u2/t2u_table.csv --json analytics/runs/m2h/t2/stageB.json
"""
from __future__ import annotations

import argparse
import csv
import json

T2 = "analytics/runs/m2h/t2"


def num(x: str) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def rows(path: str) -> list[dict]:
    out = []
    for r in csv.DictReader(open(path)):
        for k in ("eq100_year", "usdt_year", "pf_avg", "pf_min", "s2026", "dd_is", "n_year"):
            r[k] = num(r.get(k))
        out.append(r)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--u2", required=True)
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    fr = json.load(open(f"{T2}/frames.json"))
    p1 = {r["cfg"]: r for r in rows(f"{T2}/p1/t2p1_table.csv")}
    g1b = rows(f"{T2}/g1b/t2g_table.csv")
    g1c = rows(f"{T2}/interim1/t2s_table.csv")
    u2 = rows(a.u2)
    auc = [r for r in csv.DictReader(open(f"{T2}/p0/auc.csv")) if r["year"] == "IS"]
    sig, best_eq = {}, {}
    print("| пара | база «чемпион» экв. / PF мин / 2026 | лучший U2 (экв. / PF ср / PF мин / 2026) | (а) | лучшая голова AUC IS | (б) | лучший база / фильтр (экв. / PF ср) | (в) | сигналов |")
    print("|---|---|---|---|---|---|---|---|---|")
    for p in fr:
        b = p1[fr[p]["ch_cfg"]]
        uu = [r for r in u2 if r["cfg"].startswith(f"t2u_{p.lower()}_")]
        ok_a = [r for r in uu if (r["eq100_year"] > b["eq100_year"] and r["pf_min"] > b["pf_min"] and r["s2026"] >= 0)
                or (r["eq100_year"] >= 300 and r["pf_avg"] >= 1.5 and r["s2026"] >= 0)]
        bu = max(ok_a or uu, key=lambda r: r["eq100_year"]) if uu else None
        ap_ = [r for r in auc if r["pair"] == p and r["head"] in ("mae", "sl", "r")]
        ba = max(ap_, key=lambda r: num(r["AUC_stop"])) if ap_ else None
        ok_b = ba is not None and num(ba["AUC_stop"]) >= 0.55
        cand = [b] + [r for r in g1b if r["pair"] == p and r["role"] != "контроль"]
        good = [r for r in cand if r["eq100_year"] >= 150 and r["pf_avg"] >= 1.2]
        bc = max(good or cand, key=lambda r: r["eq100_year"])
        n = int(bool(ok_a)) + int(ok_b) + int(bool(good))
        allv = cand + [r for r in g1c if r["pair"] == p] + uu
        best_eq[p] = max(r["eq100_year"] for r in allv)
        sig[p] = {"a": bool(ok_a), "b": ok_b, "c": bool(good), "n": n, "best_eq_stageA": round(best_eq[p], 1),
                  "a_cfgs": [r["cfg"] for r in ok_a]}
        fu = f"`{bu['cfg']}` {bu['eq100_year']:+.0f} / {bu['pf_avg']:.2f} / {bu['pf_min']:.2f} / {bu['s2026']:+.0f}" if bu else "—"
        fa = f"{ba['head']}{ba['H']} {num(ba['AUC_stop']):.3f}" if ba else "—"
        print(f"| {p} | {b['eq100_year']:+.0f} / {b['pf_min']:.2f} / {b['s2026']:+.0f} | {fu} | {'✔' if ok_a else '—'} | {fa} | {'✔' if ok_b else '—'} | "
              f"`{bc['cfg']}` {bc['eq100_year']:+.0f} / {bc['pf_avg']:.2f} | {'✔' if good else '—'} | {n} |")
    order = sorted([p for p in sig if sig[p]["n"] > 0], key=lambda p: (-sig[p]["n"], -best_eq[p]))
    print(f"\nПорядок ступени B (сигналов ↓, затем экв. лучшего варианта ступени A ↓): {', '.join(order)}")
    print(f"Без сигнала (остаются с таблицами ступени A, «полный цикл — по решению пользователя»): {', '.join(p for p in sig if sig[p]['n'] == 0) or 'нет'}")
    if a.json:
        json.dump({"order": order, "signals": sig}, open(a.json, "w"), ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
