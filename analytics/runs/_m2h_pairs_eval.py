#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs (24.09.2026) — оценка батча ML-конфигов по парам (фазы 3–5), таблица «пара × вариант × год».

Вход: `--controls <csv>` (колонки cfg, pair, control[, block]) — у каждого конфига свой контроль (база без ML той же ячейки
или носитель со слоями); zip `backtest_results/m2h/m2h/<cfg>_<год>.zip`. Метрики как `_m2h_zsz_table.py` (ZEC):
  по годам 2022–2026: Σ USDT, PF, N, доход на вложенный капитал % (100·Σ/Σ стейков);
  IS 2022–2025: Σ IS, PF мин / PF ср (среднее годовых) / PF IS совокупный, N в год, доход на капитал IS, просадка закрытых
  сделок IS в средних стейках; отношение дохода на капитал к контролю («×базы»); PF худшего года против контроля;
  плацебо случайного отсева той же доли из сделок контроля (1000 розыгрышей по годам, перцентиль Σ IS; как ZEC);
  ранг ZEC внутри пары (все конфиги батча): среднее min-max-нормировок Σ IS, PF мин, PF ср, плацебо (`_m2h_zec_rank.py`).
Выход: `--out <csv>` + печать топ-`--top` по каждой паре.
Запуск (docker VPS-2): python _m2h_pairs_eval.py --controls .../controls_pp3.csv --out .../pp3_eval.csv
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)


def load(zdir: Path, cfg: str, year: int) -> pd.DataFrame | None:
    z = zdir / f"{cfg}_{year}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["close_timestamp"], float(t["profit_abs"]), float(t.get("stake_amount", np.nan)), bool(t["is_short"]))
            for s in d["strategy"].values() for t in s["trades"]]
    # год без сделок (pp3b HBAR ch argmax 2025) даёт пустую таблицу с object-колонками — без приведения `~short` ломает индексацию
    return (pd.DataFrame(rows, columns=["ts", "p", "stake", "short"])
            .astype({"p": float, "stake": float, "short": bool}).sort_values("ts").reset_index(drop=True))


def pf(p: np.ndarray) -> float:
    w, l = p[p > 0].sum(), -p[p < 0].sum()
    return float(w / l) if l > 0 else (float("inf") if w > 0 else 0.0)


def ddst(df: pd.DataFrame) -> float:
    eq = np.r_[0.0, np.cumsum(df["p"].to_numpy(float))]
    dd = float((np.maximum.accumulate(eq) - eq).max())
    return dd / float(np.nanmean(df["stake"])) if len(df) else float("nan")


def summary(zdir: Path, cfg: str) -> tuple[dict, dict]:
    ys = {y: load(zdir, cfg, y) for y in YEARS}
    r: dict = {}
    for y, t in ys.items():
        if t is None:
            r[f"{y}"] = "—"
            continue
        p = t["p"].to_numpy(float)
        r[f"S{y}"], r[f"PF{y}"], r[f"N{y}"] = round(p.sum(), 1), round(pf(p), 2), len(p)
        r[f"ret{y}"] = round(100 * p.sum() / np.nansum(t["stake"]), 2) if len(p) else 0.0
        r[f"{y}"] = f"{p.sum():+.0f}/{pf(p):.2f}/{len(p)}"
    if all(ys[y] is not None for y in IS):
        t = pd.concat([ys[y] for y in IS]).sort_values("ts")
        p = t["p"].to_numpy(float)
        pfs = [r[f"PF{y}"] for y in IS]
        r.update({"S_IS": round(p.sum(), 1), "PF_min": min(pfs), "PF_avg": round(float(np.mean(pfs)), 3),
                  "PF_IS": round(pf(p), 3), "N_yr": round(len(p) / 4, 1),
                  "ret_IS": round(100 * p.sum() / np.nansum(t["stake"]), 3), "DD_st": round(ddst(t), 2),
                  "long_IS": round(float(t.loc[~t["short"], "p"].sum()), 1), "short_IS": round(float(t.loc[t["short"], "p"].sum()), 1)})
    return r, ys


def norm(s: pd.Series) -> pd.Series:
    lo, hi = s.min(), s.max()
    return (s - lo) / (hi - lo) if hi > lo else pd.Series(0.5, index=s.index)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--controls", required=True)
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    zdir = Path(a.zips)
    C = pd.read_csv(a.controls)
    if "block" not in C.columns:
        C["block"] = "all"
    rng = np.random.default_rng(a.seed)
    cache: dict[str, tuple[dict, dict]] = {}

    def get(cfg: str) -> tuple[dict, dict]:
        if cfg not in cache:
            cache[cfg] = summary(zdir, cfg)
        return cache[cfg]

    rows = []
    for _, c in C.iterrows():
        r, ys = get(c["cfg"])
        if "S_IS" not in r:
            rows.append({"pair": c["pair"], "cfg": c["cfg"], "block": c["block"], "control": c["control"], "status": "нет всех IS-лет"})
            continue
        b, bys = get(c["control"])
        row = {"pair": c["pair"], "cfg": c["cfg"], "block": c["block"], "control": c["control"], "status": "ok", **r}
        if "S_IS" in b:
            row["x_base"] = round(r["ret_IS"] / b["ret_IS"], 2) if b["ret_IS"] > 0 else np.nan
            row["base_ret_IS"], row["base_PF_min"] = b["ret_IS"], b["PF_min"]
            row["dPFmin"] = round(r["PF_min"] - b["PF_min"], 2)
            # плацебо случайного отсева той же доли (по годам; n_ml > n_контроля → год без розыгрыша)
            draws = np.zeros(a.draws)
            ok = True
            for y in IS:
                cp, n = bys[y]["p"].to_numpy(float), len(ys[y])
                if n > len(cp):
                    ok = False
                    break
                for k in range(a.draws):
                    draws[k] += cp[rng.choice(len(cp), size=n, replace=False)].sum()
            row["placebo_pct"] = round(float((draws < r["S_IS"]).mean() * 100), 1) if ok else np.nan
            row["placebo_p95"] = round(float(np.percentile(draws, 95)), 1) if ok else np.nan
        rows.append(row)
    R = pd.DataFrame(rows)
    okm = R["status"] == "ok"
    R["rank"] = np.nan
    # ранг ZEC — по всем конфигам пары в батче (блоки A/B/C и каркасы вместе), как `_m2h_zec_rank.py`
    for _, g in R[okm].groupby("pair"):
        pl = g["placebo_pct"].fillna(0.0)
        R.loc[g.index, "rank"] = ((norm(g["S_IS"]) + norm(g["PF_min"]) + norm(g["PF_avg"]) + norm(pl)) / 4).round(3)
    R.to_csv(a.out, index=False)
    cols = ["cfg", "block", "S_IS", "ret_IS", "x_base", "PF_min", "PF_avg", "N_yr", "DD_st", "placebo_pct", "rank",
            "2022", "2023", "2024", "2025", "2026"]
    pd.set_option("display.width", 320)
    for pair, g in R[okm].groupby("pair"):
        b = get(g["control"].iloc[0])[0]
        print(f"\n=== {pair}: {len(g)} конфигов; контроль {g['control'].iloc[0]}: Σ IS {b.get('S_IS')}, доход {b.get('ret_IS')} %, "
              f"PF мин {b.get('PF_min')}, N/год {b.get('N_yr')}, 2026 {b.get('2026')} ===")
        print(g.sort_values("rank", ascending=False)[[x for x in cols if x in g.columns]].head(a.top).to_string(index=False))
    bad = R[~okm]
    if len(bad):
        print(f"\n⚠️ без всех IS-лет: {len(bad)} — {list(bad['cfg'])[:10]}")
    print(f"\nCSV: {a.out}")


if __name__ == "__main__":
    main()
