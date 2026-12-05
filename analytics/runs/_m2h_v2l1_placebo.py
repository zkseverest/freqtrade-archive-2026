#!/usr/bin/env python3
"""MACross-2H, фабрика v2, этап 2: критерий К3 (плацебо) для линеек-фильтров батча v2l1.

Бриф §5: К3 (гейты/фильтры) — Σ IS линейки > p95 плацебо из 500 случайных отсевов той же доли
сделок базы-чемпиона пары (доля = оставленные сделки базы, kept, по каждому IS-году своя;
правило памяти «хуже случайного = дефект»: факт ниже p50 плацебо помечается отдельно).
Семейства с фильтром: L2a dtrend, L2b EmV, L2c направление старшего ТФ, L2d long/short, L2e время.
Сайзинг, трейл, ATR-период, интра, выход на обратном кресте — не фильтры, К3 не применяется.

Разложение сделок базы против линейки (как в §21.3): kept / veto (отвергнуты фильтром) /
slot (заблокированы позицией линейки) / new (сделки линейки, которых нет в базе — освобождённый слот).

Запуск на VPS-2 (docker python):
  python3 analytics/runs/_m2h_v2l1_placebo.py [--batch v2l1] [--seed 42]
Выход: analytics/runs/m2h/v2_lines/<batch>_placebo.csv (+ печать сводки)
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
FILTER_FAMILIES: tuple[str, ...] = ("L2a", "L2b", "L2c", "L2d", "L2e", "ZF", "ZC")   # ZF/ZC — блок ZEC (фильтры M1b, комбо)
N_DRAWS: int = 500


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade (json внутри)."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open"] = pd.to_datetime(t["open_date"])
    t["close"] = pd.to_datetime(t["close_date"])
    return t


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def load_years(zips: Path, cfg: str) -> dict[int, pd.DataFrame]:
    """Сделки по IS-годам; отсутствующий год — пустой df."""
    out = {}
    for y in IS_YEARS:
        z = zips / f"{cfg}_{y}.zip"
        out[y] = trades(z) if z.exists() else pd.DataFrame()
    return out


def split_missing(c: pd.DataFrame, m: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """(отвергнуты фильтром, заблокированы слотом, оставлены) — сделки базы относительно линейки."""
    if c.empty:
        return c, c, c
    in_m = c.open.isin(set(m.open)) if not m.empty else pd.Series(False, index=c.index)
    miss, kept = c[~in_m], c[in_m]
    if m.empty:
        return miss, miss.iloc[0:0], kept
    blocked = miss.open.apply(lambda t0: bool(((m.open < t0) & (m.close > t0)).any()))
    return miss[~blocked], miss[blocked], kept


def placebo(ctrl: dict[int, pd.DataFrame], keep_frac: dict[int, float], rng: np.random.Generator
            ) -> tuple[np.ndarray, np.ndarray]:
    """500 случайных отсевов: по каждому году оставляем долю keep_frac[y] сделок базы."""
    sums, pfmins = [], []
    vals = {y: ctrl[y].profit_abs.to_numpy(float) for y in IS_YEARS if not ctrl[y].empty}
    for _ in range(N_DRAWS):
        s, pfs = 0.0, []
        for y, v in vals.items():
            k = int(round(len(v) * keep_frac[y]))
            idx = rng.choice(len(v), size=k, replace=False) if k < len(v) else np.arange(len(v))
            s += float(v[idx].sum())
            pfs.append(pf(v[idx]))
        sums.append(s)
        pfmins.append(min(pfs) if pfs else float("nan"))
    return np.asarray(sums), np.asarray(pfmins)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: плацебо К3 для линеек-фильтров")
    ap.add_argument("--batch", default="v2l1")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--lines-dir", default="/freqtrade/analytics/runs/m2h/v2_lines")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    ldir, zips = Path(args.lines_dir), Path(args.zips)
    rng = np.random.default_rng(args.seed)

    ev = pd.read_csv(ldir / f"{args.batch}_eval.csv")
    champ = dict(zip(*pd.read_csv(ldir / "v2_champions.csv")[["pair", "champion"]].T.values))
    rows = []
    for pair, g in ev[ev.family.isin(FILTER_FAMILIES)].groupby("pair", sort=False):
        ctrl = load_years(zips, champ[pair])
        c_sum = sum(float(ctrl[y].profit_abs.sum()) for y in IS_YEARS if not ctrl[y].empty)
        for _, r in g.iterrows():
            ln = load_years(zips, r.cfg)
            parts = [split_missing(ctrl[y], ln[y]) for y in IS_YEARS]
            veto, slot, kept = (pd.concat(x) for x in zip(*parts))
            new = pd.concat([ln[y][~ln[y].open.isin(set(ctrl[y].open))] if not ln[y].empty and not ctrl[y].empty
                             else ln[y] for y in IS_YEARS])
            keep = {}
            for y, (v, s, k) in zip(IS_YEARS, parts):
                n = len(ctrl[y])
                keep[y] = (len(k) / n) if n else 1.0
            l_sum = sum(float(ln[y].profit_abs.sum()) for y in IS_YEARS if not ln[y].empty)
            sums, pfmins = placebo(ctrl, keep, rng)
            p_val = float((sums >= l_sum).mean())
            p95, p50 = float(np.percentile(sums, 95)), float(np.percentile(sums, 50))
            pf95 = float(np.nanpercentile(pfmins, 95))
            rows.append({
                "pair": pair, "code": r.code, "family": r.family, "cfg": r.cfg,
                "base_usdt": round(c_sum, 1), "line_usdt": round(l_sum, 1),
                "n_base": sum(len(ctrl[y]) for y in IS_YEARS), "n_line": sum(len(ln[y]) for y in IS_YEARS),
                "n_kept": len(kept), "n_veto": len(veto), "n_slot": len(slot), "n_new": len(new),
                "keep_share": round(np.mean(list(keep.values())), 2),
                "usdt_kept": round(float(kept.profit_abs.sum()), 1) if len(kept) else 0.0,
                "usdt_veto": round(float(veto.profit_abs.sum()), 1) if len(veto) else 0.0,
                "usdt_slot": round(float(slot.profit_abs.sum()), 1) if len(slot) else 0.0,
                "usdt_new": round(float(new.profit_abs.sum()), 1) if len(new) else 0.0,
                "plc_p50": round(p50, 1), "plc_p95": round(p95, 1), "p_val": round(p_val, 3),
                "plc_pfmin_p95": round(pf95, 2), "pf_min": r.pf_min,
                "K3": bool(l_sum > p95), "below_p50": bool(l_sum < p50),
                "gate": bool(r.gate), "K1": bool(r.K1), "K2": bool(r.K2),
            })
    df = pd.DataFrame(rows)
    df.to_csv(ldir / f"{args.batch}_placebo.csv", index=False)
    pd.set_option("display.width", 320)
    pd.set_option("display.max_columns", 40)
    print(f"=== {args.batch}: плацебо К3 для {len(df)} линеек-фильтров ({df.pair.nunique()} пар), {N_DRAWS} розыгрышей ===")
    print(f"К3 (Σ > p95): {int(df.K3.sum())}; ниже p50 плацебо: {int(df.below_p50.sum())}; "
          f"гейт+К1+К3: {int((df.gate & df.K1 & df.K3).sum())}; все четыре: {int((df.gate & df.K1 & df.K2 & df.K3).sum())}")
    print("\n--- по кодам ---")
    fam = df.groupby(["family", "code"]).agg(pairs=("pair", "size"), K3=("K3", "sum"), below_p50=("below_p50", "sum"),
                                              med_keep=("keep_share", "median"), med_p=("p_val", "median"),
                                              K3_pairs=("pair", lambda s: " ".join(s[df.loc[s.index, "K3"]]))).reset_index()
    print(fam.to_string(index=False))
    show = ["pair", "code", "base_usdt", "line_usdt", "n_base", "n_line", "n_kept", "n_veto", "n_slot", "n_new",
            "keep_share", "usdt_veto", "usdt_new", "plc_p50", "plc_p95", "p_val", "pf_min", "plc_pfmin_p95", "K3", "below_p50", "gate", "K1", "K2"]
    print("\n--- линейки-фильтры с гейтом И К1 ---")
    print(df[df.gate & df.K1][show].sort_values(["pair", "line_usdt"], ascending=[True, False]).to_string(index=False))
    print("\n--- линейки-фильтры, взявшие К3 (любой статус гейта) ---")
    print(df[df.K3][show].sort_values(["pair", "line_usdt"], ascending=[True, False]).to_string(index=False))


if __name__ == "__main__":
    main()
