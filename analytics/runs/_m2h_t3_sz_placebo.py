#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — плацебо сайзинга для кандидатов (бриф Tier3 §3 К3, §6 «плацебо по zip»; 14.10.2026; основа — `_m2h_sizing_placebo.py`).

Сайзинг по недельному тренду не меняет состав сделок, только ставку: profit_кандидат(i) = profit_контроль(i) × m(i), где контроль — тот же вариант без сайзинга
(для `t3s_<пара>_sz025` — база «чемпион», для `t3ix_<пара>_k.._m.._sz025` — `t3ix_<пара>_k.._m..`, для `t3bx_<пара>_tcX_sz025` — `t3bx_<пара>_tcX`).
Нулевая модель: тот же вектор множителей года, случайно переставленный между сделками этого года (N перестановок, сид 42) — средняя ставка года сохраняется,
меняется только то, каким сделкам досталась повышенная ставка. Факт Σ IS / PF мин IS против p95 перестановок, p-value.
Сделки кандидата и контроля сопоставляются по времени входа (open_timestamp); если в каком-то году наборы входов различаются — пара помечается «сделки не совпадают».
Только stdlib. ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_sz_placebo.py <кандидат>:<контроль> … [--draws 500]
"""
from __future__ import annotations

import argparse
import json
import random
import zipfile
from pathlib import Path

ZDIR = Path("/root/freqtrade-ai/backtest_results/m2h/m2h")
IS = (2022, 2023, 2024, 2025)


def trades(cfg: str, y: int) -> list[tuple[int, float]] | None:
    """(время входа, profit_abs) сделок прогона `<cfg>_<год>.zip`, по времени входа; нет zip — None."""
    z = ZDIR / f"{cfg}_{y}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    tr = list(d["strategy"].values())[0]["trades"]
    return sorted((int(t["open_timestamp"]), float(t["profit_abs"])) for t in tr)


def pf(x: list[float]) -> float:
    gp, gl = sum(v for v in x if v > 0), -sum(v for v in x if v < 0)
    return gp / gl if gl > 0 else (9.99 if gp > 0 else float("nan"))


def pct(xs: list[float], q: float) -> float:
    s = sorted(xs)
    return s[min(len(s) - 1, int(q * len(s)))]


def one(cand: str, ctrl: str, draws: int, rng: random.Random) -> str:
    fact_s, fact_pf, sums, pfmins, mall = 0.0, [], [0.0] * draws, [9.99] * draws, []
    for y in IS:
        c, b = trades(cand, y), trades(ctrl, y)
        if c is None or b is None:
            return f"| `{cand}` | `{ctrl}` | нет zip {y} | | | | | | |"
        if [t for t, _ in c] != [t for t, _ in b]:
            return f"| `{cand}` | `{ctrl}` | сделки не совпадают ({y}: {len(c)} против {len(b)}) | | | | | | |"
        pb, pc = [p for _, p in b], [p for _, p in c]
        m = [pc[i] / pb[i] if abs(pb[i]) > 1e-9 else float("nan") for i in range(len(pb))]
        ok = sorted(v for v in m if v == v)
        med = ok[len(ok) // 2] if ok else 1.0
        m = [v if v == v else med for v in m]                     # редкие нулевые профиты контроля
        mall += m
        fact_s += sum(pc)
        fact_pf.append(pf(pc))
        for k in range(draws):
            mm = m[:]
            rng.shuffle(mm)
            v = [pb[i] * mm[i] for i in range(len(pb))]
            sums[k] += sum(v)
            pfmins[k] = min(pfmins[k], pf(v))
    p95, p50 = pct(sums, 0.95), pct(sums, 0.50)
    pfm95 = pct(pfmins, 0.95)
    pv = sum(1 for s in sums if s >= fact_s) / draws
    pvf = sum(1 for s in pfmins if s >= min(fact_pf)) / draws
    up = sum(1 for v in mall if v > 1.0) / len(mall)
    return (f"| `{cand}` | `{ctrl}` | {fact_s:+.0f} | {p50:+.0f} / {p95:+.0f} | {pv:.3f} | {min(fact_pf):.2f} | {pfm95:.2f} | {pvf:.3f} | "
            f"{sum(mall) / len(mall):.2f} · {100 * up:.0f} % |")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("pairs", nargs="+", help="кандидат:контроль")
    ap.add_argument("--draws", type=int, default=500)
    a = ap.parse_args()
    rng = random.Random(42)
    print(f"Плацебо сайзинга: перестановка множителей ставки внутри года, {a.draws} перестановок, IS 2022–2025 (Σ USDT факт)\n")
    print("| кандидат | контроль (без сайзинга) | Σ IS факт | плацебо Σ p50 / p95 | p (Σ) | PF мин факт | плацебо PF мин p95 | p (PF мин) | ср. множитель · доля ×2 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for pr in a.pairs:
        cand, ctrl = pr.split(":")
        print(one(cand, ctrl, a.draws, rng))


if __name__ == "__main__":
    main()
