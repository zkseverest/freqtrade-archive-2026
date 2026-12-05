#!/usr/bin/env python3
"""
Extrema_Swing — P3 «условный лонг от экстремума: фандинг × сессия» (бриф §3 P3; события без денег, 36 пар, 2h).

run      события лонга: dev — первый бар состояния close ≤ EMA50 − 1·ATR14, k2 — сигнал K2 узла 388 (RSI14 вверх через 25);
         зазор 24 бара (`ici_core.select_events`); ход через 12 / 24 / 48 ч в ATR14 от open следующего бара (`ici_core.forward_all`),
         нетто издержек 0.12 %; условия: знак последней известной ставки фандинга (f < 0 / f ≥ 0), сессия входа [3, 11) UTC,
         терциль ранга ATR % 365 д; эпизоды f < 0 (серии подряд идущих баров с f < 0). Плацебо на каждую строку «событие ∧ условие»:
         rnd — случайные бары с тем же условием той же численности по паре-году; reg — случайные бары того же дневного режима
         EMA50/200 (страты −1 / +1 / нет) той же численности; D розыгрышей; суммы по парам → пул по годам.
summary  таблицы markdown: условие × год (N · ход · p95 rnd · p95 reg), эпизоды, гейты (пре-регистрация §6 журнала), пара × год, ETH.

Запуск (ВПС2, контейнер, --memory 2000m --cpus 2):
    python3 analytics/runs/extrema/p3_funding.py run --data <dir> --out runs/extrema/p3
    python3 analytics/runs/extrema/p3_funding.py summary --out runs/extrema/p3
"""
from __future__ import annotations

import argparse
import json
import pickle
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import ici_core as ic  # noqa: E402

TF = "2h"
HORIZONS = (6, 12, 24)                         # бары 2h: 12 / 24 / 48 ч
HLAB = {6: "12 ч", 12: "24 ч", 24: "48 ч"}
YEARS = (2022, 2023, 2024, 2025, 2026)
IS_YEARS = (2022, 2023, 2024, 2025)
CONDS = ("all", "fneg", "fpos", "sess", "nosess", "fneg_sess", "fneg_nosess", "v1", "v2", "v3", "fneg_v3")
MIN_EPISODES = 20
MIN_N_SESS = 20


def _first_year(pair: str) -> int:
    return max(YEARS[0], xc.FIRST_YEAR.get(pair, YEARS[0]))


def _cond_masks(fund: np.ndarray, sess: np.ndarray, vt: np.ndarray) -> Dict[str, np.ndarray]:
    fneg = np.isfinite(fund) & (fund < 0)
    fpos = np.isfinite(fund) & (fund >= 0)
    n = len(fund)
    return {"all": np.ones(n, dtype=bool), "fneg": fneg, "fpos": fpos, "sess": sess, "nosess": ~sess,
            "fneg_sess": fneg & sess, "fneg_nosess": fneg & ~sess,
            "v1": vt == 1, "v2": vt == 2, "v3": vt == 3, "fneg_v3": fneg & (vt == 3)}


def run(a: argparse.Namespace) -> None:
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rng = np.random.default_rng(a.seed)
    rows: List[Dict] = []
    acc: Dict[Tuple, Dict] = {}
    t0 = time.time()
    for pi, pair in enumerate(pairs):
        df = load_pair(data, pair, TF)
        n = len(df)
        ctx = ic.build_context(df, 1, TF)
        fw = ic.forward_all(ctx, HORIZONS)
        net = {h: fw[f"fwd{h}"] - fw["cost"] for h in HORIZONS}
        trig = xc.p3_triggers(df, TF)
        fp = data / f"{pair}_USDT_USDT-1h-funding_rate.feather"
        fund = xc.funding_on_bars(pd.read_feather(fp), df.index) if fp.exists() else np.full(n, np.nan)
        h_entry = (df.index + pd.Timedelta(hours=2)).hour.to_numpy()      # час открытия бара входа t + 1
        sess = (h_entry >= xc.SESSION_H[0]) & (h_entry < xc.SESSION_H[1])
        vr = ctx["vol_rank"]
        vt = np.where(np.isfinite(vr), np.where(vr < 1 / 3, 1, np.where(vr < 2 / 3, 2, 3)), 0)
        reg = ic.project_daily(ic.daily_regime_states(df), df.index)["ema50_200"].to_numpy(float)
        regc = np.where(np.isfinite(reg), reg, 0.0).astype(int)
        years = df.index.year.to_numpy()
        fy = _first_year(pair)
        allowed = fw["valid"] & (years >= fy) & (years <= YEARS[-1]) & np.isfinite(fund)
        ep = xc.run_ids(np.isfinite(fund) & (fund < 0))
        cm = _cond_masks(fund, sess, vt)
        for evn, tr in trig.items():
            ev = ic.select_events(tr, allowed, gap=xc.P3_GAP)
            for t in ev:
                rows.append({"pair": pair, "ev": evn, "bar": int(t), "date": df.index[t].strftime("%Y-%m-%d %H:%M"),
                             "year": int(years[t]), "net6": net[6][t], "net12": net[12][t], "net24": net[24][t],
                             "cost": fw["cost"][t], "fund": fund[t], "fneg": bool(fund[t] < 0), "sess": bool(sess[t]),
                             "vt": int(vt[t]), "vol_rank": vr[t], "reg": regc[t], "ep": int(ep[t])})
            for cond in CONDS:
                evc = ev[cm[cond][ev]]
                if len(evc) == 0:
                    continue
                for y in np.unique(years[evc]):
                    ey = evc[years[evc] == y]
                    ym = allowed & (years == y)
                    # rnd: тот же признак условия, та же численность по паре-году
                    pops = [(np.flatnonzero(ym & cm[cond]), len(ey), "rnd")]
                    # reg: тот же дневной режим (страты), та же численность
                    for r in (-1, 0, 1):
                        k = int((regc[ey] == r).sum())
                        if k:
                            pops.append((np.flatnonzero(ym & (regc == r)), k, "reg"))
                    for pop, k, kind in pops:
                        if len(pop) == 0:
                            continue
                        smp = rng.choice(pop, size=(a.draws, k), replace=True)
                        key = (evn, cond, int(y), kind)
                        if key not in acc:
                            acc[key] = {h: np.zeros(a.draws) for h in HORIZONS}
                            acc[key]["n"] = 0
                        for h in HORIZONS:
                            acc[key][h] += net[h][smp].sum(axis=1)
                        acc[key]["n"] += k
        print(f"[{pi + 1}/{len(pairs)}] {pair}: {n} баров, событий всего {len(rows)}, {time.time() - t0:.0f} с", flush=True)
    pd.DataFrame(rows).to_csv(out / "events.csv", index=False)
    prow = []
    for (evn, cond, y, kind), d in acc.items():
        for h in HORIZONS:
            m = d[h] / d["n"]
            prow.append({"ev": evn, "cond": cond, "year": y, "kind": kind, "h": h, "n": d["n"],
                         "p50": float(np.quantile(m, 0.5)), "p95": float(np.quantile(m, 0.95))})
    pd.DataFrame(prow).to_csv(out / "placebo.csv", index=False)
    with open(out / "draws.pkl", "wb") as f:
        pickle.dump(acc, f)
    print(f"готово: {len(rows)} событий, {time.time() - t0:.0f} с", flush=True)


# ----------------------------------------------------------------------------------------------
def _f(x: float, d: int = 2) -> str:
    return "—" if (x is None or not np.isfinite(x)) else f"{x:+.{d}f}"


def _sel(ev: pd.DataFrame, cond: str) -> pd.DataFrame:
    m = {"all": np.ones(len(ev), dtype=bool), "fneg": ev["fneg"].to_numpy(), "fpos": (~ev["fneg"]).to_numpy(),
         "sess": ev["sess"].to_numpy(), "nosess": (~ev["sess"]).to_numpy(),
         "fneg_sess": (ev["fneg"] & ev["sess"]).to_numpy(), "fneg_nosess": (ev["fneg"] & ~ev["sess"]).to_numpy(),
         "v1": (ev["vt"] == 1).to_numpy(), "v2": (ev["vt"] == 2).to_numpy(), "v3": (ev["vt"] == 3).to_numpy(),
         "fneg_v3": (ev["fneg"] & (ev["vt"] == 3)).to_numpy()}[cond]
    return ev[m]


def _episodes(g: pd.DataFrame, col: str) -> Tuple[int, float]:
    """Число эпизодов f < 0 и средний ход по эпизоду (среднее средних внутри эпизода) — эффективное n."""
    gg = g[g["ep"] >= 0]
    if gg.empty:
        return 0, np.nan
    e = gg.groupby(["pair", "ep"])[col].mean()
    return int(len(e)), float(e.mean())


def summary(a: argparse.Namespace) -> None:
    out = Path(a.out)
    ev = pd.read_csv(out / "events.csv")
    ev["fneg"] = ev["fneg"].astype(bool)
    ev["sess"] = ev["sess"].astype(bool)
    plc = pd.read_csv(out / "placebo.csv").set_index(["ev", "cond", "year", "kind", "h"])

    def p95(evn: str, cond: str, y: int, kind: str, h: int) -> float:
        try:
            return float(plc.loc[(evn, cond, y, kind, h), "p95"])
        except KeyError:
            return np.nan

    md: List[str] = [f"# Extrema_Swing P3 — фандинг × сессия, события лонга 2h ({time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})\n",
                     "Ход — в ATR14 бара события, от open следующего бара до закрытия через 12 / 24 / 48 ч, **нетто** 0.12 %. "
                     "Ячейка: N · средний ход · p95 rnd (случайные бары с тем же условием) · p95 reg (случайные бары того же дневного "
                     "режима EMA50/200). Для строк с f < 0 — эпизоды: число · средний ход по эпизоду.\n"]
    gates = []
    for evn in ("dev", "k2"):
        sub = ev[ev["ev"] == evn]
        for h in HORIZONS:
            col = f"net{h}"
            md.append(f"## {evn} · ход через {HLAB[h]}\n")
            md.append("| условие | " + " | ".join(str(y) for y in YEARS) + " |")
            md.append("|---|" + "---|" * len(YEARS))
            for cond in CONDS:
                cells = []
                for y in YEARS:
                    g = _sel(sub[sub["year"] == y], cond)
                    if g.empty:
                        cells.append("—")
                        continue
                    c = f"{len(g)} · {_f(g[col].mean())} · {_f(p95(evn, cond, y, 'rnd', h))} · {_f(p95(evn, cond, y, 'reg', h))}"
                    if cond.startswith("fneg"):
                        ne, em = _episodes(g, col)
                        c += f" · эп {ne} · {_f(em)}"
                    cells.append(c)
                md.append(f"| {cond} | " + " | ".join(cells) + " |")
            md.append("")
            # гейты (пре-регистрация): F — фандинг, S — сессия
            for gname, a_c, b_c, minf in (("F", "fneg", "fpos", "ep"), ("S", "sess", "nosess", "n")):
                passed, marks = 0, []
                for y in YEARS:
                    gy = sub[sub["year"] == y]
                    ga, gb = _sel(gy, a_c), _sel(gy, b_c)
                    if ga.empty:
                        marks.append(f"{y}: —")
                        continue
                    ma, mb, pr = ga[col].mean(), (gb[col].mean() if len(gb) else np.nan), p95(evn, a_c, y, "rnd", h)
                    cnt = _episodes(ga, col)[0] if minf == "ep" else len(ga)
                    need = MIN_EPISODES if minf == "ep" else MIN_N_SESS
                    ok = bool(ma > 0 and np.isfinite(mb) and ma > mb and np.isfinite(pr) and ma > pr and cnt >= need)
                    if y in IS_YEARS and ok:
                        passed += 1
                    marks.append(f"{y}: {'✓' if ok else '✗'}")
                    gates.append({"ev": evn, "gate": gname, "h": h, "year": y, "m_a": ma, "m_b": mb, "p95_rnd": pr, "cnt": cnt, "ok": ok})
                md.append(f"- гейт {gname} ({a_c} против {b_c}, {HLAB[h]}): {passed}/4 IS — " + "; ".join(marks))
            md.append("")
    gdf = pd.DataFrame(gates)
    verdict = []
    md.append("## Вердикт гейтов P3 (лет из 4 IS; взят при ≥ 3 на 24 ч или 48 ч)\n")
    md.append("| событие | гейт | 12 ч | 24 ч | 48 ч | вердикт |\n|---|---|---|---|---|---|")
    for (evn, gname), g in gdf.groupby(["ev", "gate"]):
        k = {h: int(g[(g["h"] == h) & g["year"].isin(IS_YEARS)]["ok"].sum()) for h in HORIZONS}
        ok = max(k[12], k[24]) >= 3
        verdict.append({"ev": evn, "gate": gname, "years": k, "pass": ok})
        md.append(f"| {evn} | {gname} | {k[6]} | {k[12]} | {k[24]} | {'✅' if ok else '✗'} |")
    md.append("")
    # ETH — сверка с претестом §1.3 (ETH 1h: fwd24 ч при f < 0 / f ≥ 0)
    md.append("## ETH · dev · 24 ч (сверка с ETH-претестом §1.3: N · ход при f < 0 | при f ≥ 0)\n")
    md.append("| год | f < 0 | f ≥ 0 |\n|---|---|---|")
    e = ev[(ev["pair"] == "ETH") & (ev["ev"] == "dev")]
    for y in YEARS:
        g = e[e["year"] == y]
        gn, gp = g[g["fneg"]], g[~g["fneg"]]
        md.append(f"| {y} | {len(gn)} · {_f(gn['net12'].mean())} | {len(gp)} · {_f(gp['net12'].mean())} |")
    md.append("")
    (out / "summary.md").write_text("\n".join(md), encoding="utf-8")
    # пара × год: ход 48 ч при f < 0 и f ≥ 0
    pm: List[str] = ["# Extrema_Swing P3 — пара × год: N · ход 48 ч нетто (ATR) при f < 0 | f ≥ 0\n"]
    for evn in ("dev", "k2"):
        sub = ev[ev["ev"] == evn]
        pm.append(f"## {evn}\n")
        pm.append("| пара | " + " | ".join(str(y) for y in YEARS) + " |")
        pm.append("|---|" + "---|" * len(YEARS))
        for pair in sorted(sub["pair"].unique()):
            cells = []
            for y in YEARS:
                g = sub[(sub["pair"] == pair) & (sub["year"] == y)]
                gn, gp = g[g["fneg"]], g[~g["fneg"]]
                cells.append("—" if g.empty else f"{len(gn)} · {_f(gn['net24'].mean())} | {len(gp)} · {_f(gp['net24'].mean())}")
            pm.append(f"| {pair} | " + " | ".join(cells) + " |")
        pm.append("")
    (out / "pairs_table.md").write_text("\n".join(pm), encoding="utf-8")
    (out / "gate.json").write_text(json.dumps(verdict, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"сводка: {out / 'summary.md'}; гейты: " + ", ".join(f"{v['ev']}/{v['gate']}={'OK' if v['pass'] else 'нет'}" for v in verdict))


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema_Swing P3 — фандинг × сессия")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("--data", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pairs", default="")
    r.add_argument("--draws", type=int, default=200)
    r.add_argument("--seed", type=int, default=42)
    s = sp.add_parser("summary")
    s.add_argument("--out", required=True)
    a = ap.parse_args()
    {"run": run, "summary": summary}[a.cmd](a)


if __name__ == "__main__":
    main()
