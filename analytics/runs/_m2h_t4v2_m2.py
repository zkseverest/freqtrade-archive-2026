#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 v2 §11.2 — блок M, шаг M2 «оракул MAE» на OP (истинная метка = заглядывание вперёд, ТОЛЬКО диагностика).

Что считается (каркас «чемпион» OP, симулятор `_m2h_t4v2_m1.Mkt` — копия исполнения движка при detail 1h, сверен с zip посделочно):
  • метка креста: истинный MAE на H ∈ {12, 18, 36} (формула лаборатории) и MAE «по исполнению» — из НЕЗАВИСИМОЙ симуляции сделки с этого
    креста (стоп 3 / тейк 6 / барьер 48, 1h; ход против позиции до фактического выхода);
  • порог — как в движке: скользящий перцентиль по 100 ПРОШЛЫМ крестам (`rolling(100, min_periods=15).quantile(q).shift(1)` по ряду
    событий), колонка −MAE (= голова `&-mae`), вход при −MAE > порога; q = 0.25 / 0.40 — вето ≈ 25 % / 40 % крестов с наибольшим MAE;
  • одна позиция по году прогона (вето на кресте → слот свободен → следующий крест может войти), годы 2023–2025 (IS без ML) и 2026 (янв–сент);
  • разложение против базы (тот же симулятор без вето) по правилу п. 5 (`_m2h_t4_gate_decomp.py`): оставлены / отвергнуты / слот / новые;
    «отбор %» — Σ базы по оставленным против 1000 случайных выборок k_оставл. из «оставлены + отвергнуты» (по году, сид 42);
    «К3 %» — Σ оракула против 1000 случайных k_оставл. из всех сделок базы года;
  • дополнительно — плацебо «случайное вето крестов»: 1000 розыгрышей вето того же числа крестов в каждом году с полной пересимуляцией
    одной позиции (новые сделки учтены) → перцентиль Σ оракула;
  • сверка симулятора с zip `t4v2r_op_base` и справочно — `_m2h_one_map.simulate_one` (2h, касание, непрерывно).
USDT = R · 300 · 3 · ATR / close (стейк 100 × плечо 3, как `_m2h_one_map`). Выход: `<out>/m2_*.csv` + печать markdown.

ЗАПУСК (VPS-2, docker): как M1, скрипт `_m2h_t4v2_m2.py`.
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4v2_m1 import (BASE_CFG, HB, IS_BASE, OUT, SL, TP, YEARS, Mkt, Trade, check_sim, pf,  # noqa: E402
                          year_bounds, zip_trades)

LABELS: tuple[str, ...] = ("mae12", "mae18", "mae36", "mae_x")
NAMES: dict[str, str] = {"mae12": "H12", "mae18": "H18", "mae36": "H36", "mae_x": "по исполнению"}
CUTS: tuple[float, ...] = (0.25, 0.40)
WINDOW, MIN_EV = 100, 15


def cross_labels(mk: Mkt) -> pd.DataFrame:
    """Метки всех крестов: истинный MAE H12 / H18 / H36 и MAE по исполнению (независимая симуляция сделки с креста)."""
    rows = []
    for t in mk.ev:
        t = int(t)
        tr = mk.sim_trade(t)
        rows.append({"t": t, "ms": int(mk.t2[t]), "mae12": mk.mae_fixed(t, 12), "mae18": mk.mae_fixed(t, 18),
                     "mae36": mk.mae_fixed(t, 36), "mae_x": tr.mae_x, "R_x": tr.R})
    return pd.DataFrame(rows)


def veto_flags(lab: pd.Series, q: float) -> np.ndarray:
    """Вето оракула как гейт движка: вход при −MAE > скользящего q-перцентиля −MAE 100 прошлых крестов; порог NaN → входа нет."""
    s = -lab.astype(float)
    thr = s.rolling(WINDOW, min_periods=MIN_EV).quantile(q).shift(1)
    ok = (s > thr).to_numpy()
    return ~ok


def decomp(base: list[Trade], gate: list[Trade]) -> dict:
    """Разложение гейта против базы (ключ — вход и сторона): оставлены / отвергнуты / слот / новые + суммы USDT базы."""
    gk = {(g.o, g.d): g for g in gate}
    ck = {(c.o, c.d) for c in base}
    kept, veto, slot = [], [], []
    for c in base:
        if (c.o, c.d) in gk:
            kept.append(c)
        elif any(g.o < c.o < g.c for g in gate):
            slot.append(c)
        else:
            veto.append(c)
    new = [g for g in gate if (g.o, g.d) not in ck]
    return {"kept": kept, "veto": veto, "slot": slot, "new": new}


def main() -> None:
    ap = argparse.ArgumentParser(description="M2: оракул MAE (OP)")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--draws", type=int, default=1000)
    a = ap.parse_args()
    out = Path(a.out)
    mk = Mkt()

    # ── сверка симулятора: zip / симулятор 1h / simulate_one (2h, справочно)
    chk = check_sim(mk)
    from _m2h_one_map import simulate_one          # noqa: E402  (офлайн-симулятор карты one, 2h, непрерывно)
    y1, r1, u1 = simulate_one(mk.ev, mk.cd, mk.o2, mk.c2, mk.h2, mk.l2, mk.a, mk.years, SL, TP, HB)
    t_ev_years = mk.years
    s1 = {y: (int((y1 == y).sum()), float(u1[y1 == y].sum())) for y in YEARS}
    # 2026 у simulate_one — весь год по данным (до 2026-10-16); для сверки — только кресты до 2026-10-01
    rows = []
    for _, r in chk.iterrows():
        y = int(r.year)
        n1, S1 = s1[y]
        rows.append({"год": y, "zip N · Σ": f"{int(r.N_zip)} · {r.S_zip:+.1f}", "фандинг zip": r.fund_zip,
                     "сим 1h N · Σ": f"{int(r.N_sim)} · {r.S_sim:+.1f}",
                     "Δ N · Δ Σ (сим − zip без фандинга), %": f"{100 * (r.N_sim / r.N_zip - 1):+.1f} · "
                                                             f"{100 * (r.S_sim / (r.S_zip - r.fund_zip) - 1):+.1f}",
                     "входы / выходы совпали": f"{int(r.match)} / {int(r.same_exit)}",
                     "simulate_one 2h N · Σ": f"{n1} · {S1:+.1f}"})
    del t_ev_years
    R0 = pd.DataFrame(rows)
    R0.to_csv(out / "m2_simcheck.csv", index=False)
    print("### M2.0 Сверка симулятора с zip `t4v2r_op_base` (2026 = янв–сент; simulate_one 2026 — по всем данным)\n")
    print(R0.to_markdown(index=False))

    L = cross_labels(mk)
    L.to_csv(out / "m2_cross_labels.csv", index=False)
    pos = {int(t): i for i, t in enumerate(L.t)}
    base = {y: mk.year_run(y) for y in YEARS}
    rng = random.Random(42)
    nrng = np.random.default_rng(42)

    summ, yearly = [], []
    for lab in LABELS:
        for q in CUTS:
            vf = veto_flags(L[lab], q)
            vset = {int(t) for t, v in zip(L.t, vf) if v}
            gate = {y: mk.year_run(y, veto=lambda t, vs=vset: t in vs) for y in YEARS}
            for y in YEARS:
                g = gate[y]
                u = np.array([x.usdt for x in g])
                yearly.append({"MAE": NAMES[lab], "cut": int(q * 100), "year": y, "N": len(g), "S": round(float(u.sum()), 1),
                               "PF": round(pf(u), 2), "N_base": len(base[y]),
                               "S_base": round(sum(x.usdt for x in base[y]), 1)})
            for win, yrs in (("IS 2023–25", IS_BASE), ("2026", (2026,))):
                agg = {k: 0 for k in ("kept", "veto", "slot", "new")}
                sums = {k: 0.0 for k in ("kept", "veto", "slot", "new")}
                SB = SG = 0.0
                plc = np.zeros(a.draws)
                k3 = np.zeros(a.draws)
                rnd = np.zeros(a.draws)
                n_ev = n_vet = 0
                ug_all: list[float] = []
                for y in yrs:
                    D = decomp(base[y], gate[y])
                    for k in agg:
                        agg[k] += len(D[k])
                        sums[k] += sum(x.usdt for x in D[k])
                    SB += sum(x.usdt for x in base[y])
                    SG += sum(x.usdt for x in gate[y])
                    ug_all += [x.usdt for x in gate[y]]
                    pool = [x.usdt for x in D["kept"] + D["veto"]]
                    allc = [x.usdt for x in base[y]]
                    kk = len(D["kept"])
                    for i in range(a.draws):
                        plc[i] += sum(rng.sample(pool, kk))
                        k3[i] += sum(rng.sample(allc, kk))
                    # плацебо «случайное вето крестов»: то же число вето среди допустимых крестов года, пересимуляция одной позиции
                    s, e = year_bounds(y)
                    elig = [int(t) for t in mk.ev if mk.t2[t] >= s and mk.t2[t + 1] < e]
                    nv = sum(1 for t in elig if vf[pos[t]])
                    n_ev += len(elig)
                    n_vet += nv
                    for i in range(a.draws):
                        rv = set(nrng.choice(elig, size=nv, replace=False).tolist()) if nv else set()
                        rnd[i] += sum(x.usdt for x in mk.year_run(y, veto=lambda t, rs=rv: t in rs))
                sel = 100.0 * float((plc < sums["kept"]).mean())
                k3p = 100.0 * float((k3 < SG).mean())
                rp = 100.0 * float((rnd < SG).mean())
                summ.append({"MAE": NAMES[lab], "cut": int(q * 100), "окно": win,
                             "вето крестов": f"{n_vet}/{n_ev} ({100 * n_vet / max(n_ev, 1):.0f} %)",
                             "N баз · гейт": f"{agg['kept'] + agg['veto'] + agg['slot']} · {agg['kept'] + agg['new']}",
                             "Σ баз · гейт": f"{SB:+.0f} · {SG:+.0f}", "PF гейт": round(pf(np.array(ug_all)), 2),
                             "оставл/отверг/слот/новые": f"{agg['kept']}/{agg['veto']}/{agg['slot']}/{agg['new']}",
                             "Σ оставл · отверг · слот · новые": f"{sums['kept']:+.0f} · {sums['veto']:+.0f} · {sums['slot']:+.0f} · {sums['new']:+.0f}",
                             "отбор %": round(sel, 1), "К3 % (p95)": f"{k3p:.1f} ({np.quantile(k3, 0.95):+.0f})",
                             "случ. вето крестов: перц. · p50 / p95": f"{rp:.1f} · {np.quantile(rnd, 0.5):+.0f} / {np.quantile(rnd, 0.95):+.0f}"})
            print(f"  готово: {NAMES[lab]} cut {int(q * 100)}", flush=True)
    S = pd.DataFrame(summ)
    Y = pd.DataFrame(yearly)
    S.to_csv(out / "m2_oracle.csv", index=False)
    Y.to_csv(out / "m2_oracle_years.csv", index=False)
    print("\n### M2. Оракул по годам: N · Σ USDT · PF (база: 2023 / 2024 / 2025 / 2026)\n")
    piv = Y.assign(cell=lambda d: d.N.astype(str) + " · " + d.S.map(lambda v: f"{v:+.0f}") + " · " + d.PF.astype(str))
    piv = piv.pivot_table(index=["MAE", "cut"], columns="year", values="cell", aggfunc="first").reset_index()
    bl = Y.drop_duplicates("year").set_index("year")
    print("база: " + " | ".join(f"{y}: {int(bl.loc[y, 'N_base'])} · {bl.loc[y, 'S_base']:+.0f}" for y in YEARS) + "\n")
    print(piv.to_markdown(index=False))
    print("\n### M2. Оракул: разложение и плацебо\n")
    print(S.to_markdown(index=False))


if __name__ == "__main__":
    main()
