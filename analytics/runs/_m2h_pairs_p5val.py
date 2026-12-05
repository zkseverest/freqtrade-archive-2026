#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs, фаза 5 (журнал §4) — проверки кандидата по zip сделок (директор, 30.09.2026; основа — `_m2h_zcb_validate.py` ZEC).

Для каждого конфига `--cfgs` (имя без года; сиды 44 / 46 — отдельными именами `<cfg>_s44`):
  1) лонг / шорт по годам — Σ USDT / N (не держится ли результат на одной стороне);
  2) концентрация IS: доля Σ IS от 10 % лучших сделок, доля двух лучших лет, максимальная сделка, средняя длительность;
  3) причины выхода IS (N / Σ);
К4 (портфель):
  4) пересечение входов между кандидатами одной пары (по времени входа) — доля общих;
  5) одновременность с ZEC-ботами 36–40 (`--zec`, zip `zcb_*`): доля сделок кандидата, открытых внутри открытой сделки ZEC-референса;
  6) корреляция дневного результата (Σ profit_abs по дате закрытия, дни без сделок = 0) — IS 2022–2025 и 2026 отдельно:
     кандидаты между собой и с ZEC-референсами (Пирсон по календарю дней).
ЗАПУСК (VPS-2, docker): python _m2h_pairs_p5val.py --cfgs a,b,c [--zec zcb_B_k1,zcb_A_k4,zcb_A_k2,zcb_B_k2,zcb_B_k4]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
IS = (2022, 2023, 2024, 2025)
YEARS = IS + (2026,)
ZEC_BOTS = "zcb_B_k1,zcb_A_k4,zcb_A_k2,zcb_B_k2,zcb_B_k4"     # референсы dry-ботов ZEC 36–40 (журнал родителя §29.17–§29.18)


def trades(cfg: str, year: int) -> pd.DataFrame:
    """Сделки одного прогона (zip `<cfg>_<год>.zip`); нет zip — пустая таблица."""
    z = ZDIR / f"{cfg}_{year}.zip"
    if not z.exists():
        return pd.DataFrame()
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["open_timestamp"], t["close_timestamp"], t["profit_abs"], bool(t["is_short"]), t.get("exit_reason", ""))
            for s in d["strategy"].values() for t in s["trades"]]
    return pd.DataFrame(rows, columns=["open", "close", "p", "short", "exit"]).assign(y=year)


def all_trades(cfg: str, years: tuple = YEARS) -> pd.DataFrame:
    parts = [trades(cfg, y) for y in years]
    parts = [x for x in parts if not x.empty]
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["open", "close", "p", "short", "exit", "y"])


def daily(t: pd.DataFrame, start: str, end: str) -> pd.Series:
    """Дневной результат по дате закрытия на календаре [start, end); дни без сделок = 0."""
    idx = pd.date_range(start, end, freq="D", inclusive="left", tz="UTC")
    if t.empty:
        return pd.Series(0.0, index=idx)
    d = pd.to_datetime(t["close"], unit="ms", utc=True).dt.floor("D")
    return t.groupby(d)["p"].sum().reindex(idx, fill_value=0.0)


def inside(a: pd.DataFrame, b: pd.DataFrame) -> float:
    """Доля сделок `a`, открытых внутри открытой сделки `b` (одновременные позиции)."""
    if a.empty or b.empty:
        return float("nan")
    bo, bc = b["open"].to_numpy(), b["close"].to_numpy()
    hit = [bool(((bo <= o) & (o < bc)).any()) for o in a["open"].to_numpy()]
    return 100.0 * float(np.mean(hit))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cfgs", required=True, help="конфиги через запятую (без года)")
    ap.add_argument("--zec", default=ZEC_BOTS, help="ZEC-референсы через запятую")
    a = ap.parse_args()
    cfgs = [c for c in a.cfgs.split(",") if c]
    zec = [c for c in a.zec.split(",") if c]
    T = {c: all_trades(c) for c in cfgs + zec}

    print("=== 1. Лонг / шорт по годам (Σ USDT / N) ===")
    for c in cfgs:
        parts = []
        for y in YEARS:
            t = T[c][T[c]["y"] == y]
            lo, sh = t[~t["short"]], t[t["short"]]
            parts.append(f"{y}: L {lo['p'].sum():+.0f}/{len(lo)} S {sh['p'].sum():+.0f}/{len(sh)}")
        print(f"  {c}: " + " | ".join(parts))

    print("\n=== 2. Концентрация IS: топ-10 % сделок, два лучших года, макс. сделка, ср. длительность ===")
    for c in cfgs:
        t = T[c][T[c]["y"].isin(IS)]
        if t.empty:
            print(f"  {c}: нет сделок"); continue
        p = np.sort(t["p"].to_numpy())[::-1]
        k = max(1, int(round(0.1 * len(p))))
        tot, top = p.sum(), p[:k].sum()
        by = t.groupby("y")["p"].sum().sort_values(ascending=False)
        b2 = by.iloc[:2].sum()
        dur = ((t["close"] - t["open"]) / 3_600_000).mean()
        print(f"  {c}: Σ IS {tot:+.0f}, N {len(p)}, топ-10 % ({k} шт) {top:+.0f} ({100 * top / tot:.0f} %), "
              f"два лучших года {'+'.join(str(x) for x in by.index[:2])} {b2:+.0f} ({100 * b2 / tot:.0f} %), "
              f"макс. {p[0]:+.0f} ({100 * p[0] / tot:.0f} %), ср. длительность {dur:.0f} ч")

    print("\n=== 3. Причины выхода IS (N / Σ) ===")
    for c in cfgs:
        t = T[c][T[c]["y"].isin(IS)]
        g = t.groupby("exit")["p"].agg(["count", "sum"])
        print(f"  {c}: " + " | ".join(f"{i}: {int(r['count'])} / {r['sum']:+.0f}" for i, r in g.iterrows()))

    print("\n=== 4. Пересечение входов между кандидатами (IS+2026): общих / доля от строки / доля от столбца ===")
    for i, c1 in enumerate(cfgs):
        for c2 in cfgs[i + 1:]:
            e1, e2 = set(T[c1]["open"]), set(T[c2]["open"])
            if not e1 or not e2:
                continue
            n = len(e1 & e2)
            if n:
                print(f"  {c1} × {c2}: общих {n} ({100 * n / len(e1):.0f} % / {100 * n / len(e2):.0f} %)")

    print("\n=== 5. Одновременность с ZEC-референсами: % сделок кандидата, открытых внутри открытой сделки ZEC (IS+2026) ===")
    for c in cfgs:
        print(f"  {c}: " + " | ".join(f"{z} {inside(T[c], T[z]):.0f} %" for z in zec))

    for lab, (s, e) in (("IS 2022–2025", ("2022-01-01", "2026-01-01")), ("2026", ("2026-01-01", "2026-09-01"))):
        D = pd.DataFrame({c: daily(T[c], s, e) for c in cfgs + zec})
        C = D.corr().round(2)
        print(f"\n=== 6. Корреляция дневного результата, {lab} (Пирсон) ===")
        for c in cfgs:
            row = [f"{z} {C.loc[c, z]:+.2f}" for z in zec] + [f"{o} {C.loc[c, o]:+.2f}" for o in cfgs if o != c]
            print(f"  {c}: " + " | ".join(row))


if __name__ == "__main__":
    main()
