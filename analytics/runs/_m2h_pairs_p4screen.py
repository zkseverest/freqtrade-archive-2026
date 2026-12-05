#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs — разбор фазы 4a/4d: каждая точка оси против своего носителя (директор, 29.09.2026).

Имя конфига `pp4a_<пара>_<A|B>_<точка>` / `pp4d_<пара>_<A|B>_d<up>_<down>`; носитель — `p4/plan.json`, его строка — объединённые оценки
фазы 3 (`p3/pp3*_eval.csv`). Ось по точке: w*/v*/n*/d* — S (сайзинг), i* — I (интра), mb*/tt*/tr*/th/be* — X (выходы).
Правило выбора лучшей точки оси (предрегистрация журнал §9 29.09 09:35): максимум дохода на капитал IS при PF мин не ниже носителя;
если таких нет — лучшая по доходу с пометкой «PF мин ниже». Для оси S — проверка N = N носителя по каждому году (сайзинг не меняет сделки).
Для X отдельно — две лучшие глубины тайм-барьера (включая барьер носителя) и лучший выход без барьера (tt / tr / th / be).

Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs):
  python _m2h_pairs_p4screen.py --evals p4/pp4a1_eval.csv[,p4/pp4a2_eval.csv,p4/pp4d_eval.csv] [--combos p4/combos_draft.json]
"""
from __future__ import annotations

import argparse
import json
import re

import pandas as pd

from _m2h_pairs_gen import CDIR, OUT

YEARS = ("2022", "2023", "2024", "2025", "2026")
P3 = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv"]


def axis_of(pt: str) -> str:
    if re.match(r"^(w|v|n|d)\d|^nmedian", pt):
        return "S"
    if pt.startswith("i"):
        return "I"
    return "X"


def patch_of(pt: str) -> dict:
    """Точка → фрагмент конфига для комбо (обратное к именам генератора p4a / p4d)."""
    if m := re.match(r"^w([\d.]+)_([\d.]+)$", pt):
        return {"sizing": {"wtrend": {"up": float(m[1]), "down": float(m[2])}}}
    if m := re.match(r"^d([\d.]+)_([\d.]+)$", pt):
        return {"sizing": {"dtrend": {"up": float(m[1]), "down": float(m[2])}}}
    if m := re.match(r"^v([\d.]+)_([\d.]+)_([\d.]+)$", pt):
        return {"sizing": {"vol": {"lo": float(m[1]), "mid": float(m[2]), "hi": float(m[3])}}}
    if m := re.match(r"^n(median\d+|[\d.]+)$", pt):
        v = m[1]
        return {"sizing": {"natr_target": v if v.startswith("median") else float(v)}}
    if m := re.match(r"^i([\d.]+)m([\d.]+)([rc])$", pt):
        return {"intra": {"enabled": True, "pullback_atr": float(m[1]), "target_atr": float(m[2]),
                          "trigger": "rate" if m[3] == "r" else "closed_bar"}}
    if m := re.match(r"^mb(\d+)$", pt):
        return {"mb": int(m[1])}
    if m := re.match(r"^tt([\d.]+)$", pt):
        return {"X": {"tp_trail_atr": float(m[1])}}
    if m := re.match(r"^tr([\d.]+)$", pt):
        return {"X": {"runner_mode": "trailc", "runner_trail_atr": float(m[1])}}
    if pt == "th":
        return {"X": {"runner_mode": "th"}}
    if m := re.match(r"^be(\d+)p([\d.]+)$", pt):
        return {"X": {"be12_bars": int(m[1]), "be12_min_peak_atr": float(m[2])}}
    return {}


def best(g: pd.DataFrame, pfmin0: float) -> tuple[pd.Series | None, str]:
    if g.empty:
        return None, "нет точек"
    ok = g[g["PF_min"] >= pfmin0]
    if len(ok):
        return ok.sort_values("ret_IS", ascending=False).iloc[0], ""
    return g.sort_values("ret_IS", ascending=False).iloc[0], "PF мин ниже носителя"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", required=True)
    ap.add_argument("--combos", default="")
    a = ap.parse_args()
    plan = json.loads((OUT / "p4" / "plan.json").read_text())
    U = pd.concat([pd.read_csv(OUT / e) for e in P3], ignore_index=True).drop_duplicates("cfg").set_index("cfg")
    E = pd.concat([pd.read_csv(OUT / e) for e in a.evals.split(",") if (OUT / e).exists()], ignore_index=True)
    E = E[E["status"] == "ok"].copy()
    rx = E["cfg"].str.extract(r"^pp4[ad]_([a-z0-9]+)_([AB])_(.+)$")
    E["pair"], E["role"], E["pt"] = rx[0].str.upper(), rx[1], rx[2]
    E["axis"] = E["pt"].map(axis_of)
    combos: dict = {}
    print("пара роль | носитель: доход % / PF мин / N в год / 2026 | ось: точек, выше носителя по доходу, из них PF мин ≥ носителя | лучшая точка: доход / PF мин / N / 2026 / Δ дохода п.п.")
    for (p, role), g in E.groupby(["pair", "role"], sort=True):
        src = plan[p][role]["src"]
        c0 = U.loc[src]
        r0, pf0 = float(c0["ret_IS"]), float(c0["PF_min"])
        print(f"\n{p} {role} `{src}`: {r0:.2f} / {pf0:.2f} / {c0['N_yr']:.0f} / {c0['2026']}")
        pick: dict = {}
        for ax in ("S", "I", "X"):
            ga = g[g["axis"] == ax]
            if ax == "X":
                ga = ga[~ga["pt"].str.startswith("mb")]
            b, note = best(ga, pf0)
            up = int((ga["ret_IS"] > r0).sum())
            up_pf = int(((ga["ret_IS"] > r0) & (ga["PF_min"] >= pf0)).sum())
            line = f"   {ax}{'(выход)' if ax == 'X' else ''}: {len(ga)}, выше {up}, из них PF мин ≥ {up_pf}"
            if b is not None:
                line += (f" | {b['pt']}: {b['ret_IS']:.2f} / {b['PF_min']:.2f} / {b['N_yr']:.0f} / {b['2026']} / {b['ret_IS'] - r0:+.2f}"
                         + (f" [{note}]" if note else ""))
                pick[ax] = (b["pt"], float(b["ret_IS"]) > r0 and not note)
            if ax == "S" and len(ga):
                bad = [r["pt"] for _, r in ga.iterrows() if any(int(r[f"N{y}"]) != int(c0[f"N{y}"]) for y in YEARS)]
                line += f" | N ≠ носителя: {len(bad)}" + (f" ({', '.join(bad[:6])})" if bad else "")
            print(line)
        gm = g[g["pt"].str.startswith("mb")]
        mb0 = int(json.loads((CDIR / f"{src}.json").read_text())["macross"]["max_bars"])   # барьер носителя — тоже кандидат
        rows = [(int(r["pt"][2:]), float(r["ret_IS"]), float(r["PF_min"]), r["2026"]) for _, r in gm.iterrows()]
        rows.append((mb0, r0, pf0, c0["2026"]))
        print("   X(барьер): " + " | ".join(f"mb{m}: {rt:.2f} / {pf:.2f} / {y26}" for m, rt, pf, y26 in sorted(rows)))
        # черновик комбо: S / I — лучшая точка оси, если выше носителя при PF мин ≥ носителя; I2 — лучшая интра другого триггера;
        # барьеры — две лучшие глубины по доходу (барьер носителя берётся из его конфига в генераторе, здесь — только точки оси)
        gi = g[g["axis"] == "I"]
        i2 = None
        if "I" in pick:
            trig = pick["I"][0][-1]
            other = gi[~gi["pt"].str.endswith(trig)]
            if len(other):
                i2 = best(other, pf0)[0]["pt"]
        top_mb = [m for m, rt, pf, _ in sorted(rows, key=lambda x: -x[1])][:2]
        combos.setdefault(p, {})[role] = {
            "S": patch_of(pick["S"][0])["sizing"] if pick.get("S", ("", False))[1] else None,
            "I": patch_of(pick["I"][0])["intra"] if pick.get("I", ("", False))[1] else None,
            "I2": patch_of(i2)["intra"] if i2 else None,
            "mb": top_mb,
            "X": patch_of(pick["X"][0])["X"] if pick.get("X", ("", False))[1] else {},
            "_points": {k: v[0] for k, v in pick.items()}}
    if a.combos:
        (OUT / a.combos).write_text(json.dumps(combos, indent=1, ensure_ascii=False) + "\n")
        print(f"\nчерновик комбо: {OUT / a.combos}")


if __name__ == "__main__":
    main()
