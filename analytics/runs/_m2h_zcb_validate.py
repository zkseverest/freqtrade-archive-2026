#!/usr/bin/env python3
"""
Трек ZEC 2h: проверки перед рекомендацией комбо в dry-run (23.09.2026).
По zip сделок комбо `zcb_*` (сид 42) и `zcs_*` (сиды 44/46):
  1) пересечение сделок A и B (по времени входа) — насколько бот A дублирует бот B;
  2) лонг / шорт по годам — не держится ли результат на одной стороне;
  3) концентрация: доля Σ IS, приходящаяся на 10 % лучших сделок, и доля 2024+2025 в Σ IS;
  4) число сделок и средняя длительность.
ЗАПУСК (VPS-2, docker): python _m2h_zcb_validate.py
"""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
IS = (2022, 2023, 2024, 2025)
YEARS = IS + (2026,)


def trades(cfg: str, year: int) -> pd.DataFrame:
    z = ZDIR / f"{cfg}_{year}.zip"
    if not z.exists():
        return pd.DataFrame()
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["open_timestamp"], t["close_timestamp"], t["profit_abs"], bool(t["is_short"]),
             t.get("stake_amount", np.nan), t.get("exit_reason", ""), t.get("enter_tag", ""))
            for s in d["strategy"].values() for t in s["trades"]]
    return pd.DataFrame(rows, columns=["open", "close", "p", "short", "stake", "exit", "tag"])


def name(tag: str, key: str, seed: int) -> str:
    return f"zcb_{tag}_{key}" if seed == 42 else f"zcs_{tag}_{key}_s{seed}"


def main() -> None:
    keys = ("k4", "k1", "k5", "k2")
    print("=== 1. Пересечение сделок A и B (одно комбо, один сид): доля входов A, которые есть и у B ===")
    for key in keys:
        for seed in (42, 44, 46):
            a = pd.concat([trades(name("A", key, seed), y) for y in IS])
            b = pd.concat([trades(name("B", key, seed), y) for y in IS])
            if a.empty or b.empty:
                continue
            ea, eb = set(a["open"]), set(b["open"])
            inter = len(ea & eb)
            print(f"  {key} сид {seed}: A {len(ea)} входов, B {len(eb)}, общих {inter} "
                  f"({100 * inter / len(ea):.0f} % от A, {100 * inter / len(eb):.0f} % от B)")

    print("\n=== 2. Лонг / шорт по годам, сид 42 (Σ USDT / N) ===")
    for tag in ("A", "B"):
        for key in keys:
            parts = []
            for y in YEARS:
                t = trades(name(tag, key, 42), y)
                if t.empty:
                    parts.append(f"{y}: —"); continue
                lo, sh = t[~t["short"]], t[t["short"]]
                parts.append(f"{y}: L {lo['p'].sum():+.0f}/{len(lo)} S {sh['p'].sum():+.0f}/{len(sh)}")
            print(f"  {tag} {key}: " + " | ".join(parts))

    print("\n=== 3. Концентрация, сид 42: доля Σ IS от 10 % лучших сделок; доля 2024+2025 в Σ IS; ср. длительность ===")
    for tag in ("A", "B"):
        for key in keys:
            t = pd.concat([trades(name(tag, key, 42), y).assign(y=y) for y in IS])
            p = np.sort(t["p"].to_numpy())[::-1]
            k = max(1, int(round(0.1 * len(p))))
            top = p[:k].sum()
            tot = p.sum()
            s2425 = t[t["y"].isin([2024, 2025])]["p"].sum()
            dur_h = ((t["close"] - t["open"]) / 3_600_000).mean()
            wins = t[t["p"] > 0]["p"]
            print(f"  {tag} {key}: Σ IS {tot:+.0f}, топ-10 % сделок ({k} шт) = {top:+.0f} ({100 * top / tot:.0f} %), "
                  f"2024+2025 = {s2425:+.0f} ({100 * s2425 / tot:.0f} %), сделок {len(p)}, "
                  f"ср. длительность {dur_h:.0f} ч, ср. плюс {wins.mean():.0f}, макс. сделка {p[0]:+.0f}")

    print("\n=== 4. Причины выхода, сид 42, IS (N / Σ) ===")
    for tag in ("A", "B"):
        for key in ("k4", "k2"):
            t = pd.concat([trades(name(tag, key, 42), y) for y in IS])
            g = t.groupby("exit")["p"].agg(["count", "sum"])
            print(f"  {tag} {key}: " + " | ".join(f"{i}: {int(r['count'])} / {r['sum']:+.0f}" for i, r in g.iterrows()))
            g2 = t.groupby("tag")["p"].agg(["count", "sum"])
            print(f"     по тегу входа: " + " | ".join(f"{i}: {int(r['count'])} / {r['sum']:+.0f}" for i, r in g2.iterrows()))


if __name__ == "__main__":
    main()
