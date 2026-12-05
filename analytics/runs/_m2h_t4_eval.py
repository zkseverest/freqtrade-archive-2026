#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — оценка батча эшелона 4, таблица «пара × вариант × год». КОПИЯ логики `_m2h_pairs_eval.py`
(исходник не меняется) с окнами лет по паре и классу (бриф §1.1, `_m2h_t4_win.py`):
  • метрики варианта — по IS-годам ЕГО класса: без ML — OP 2023–2025 / SUI 2024–2025; с ML — OP 2024–2025 / SUI 2025 (колонка `win`);
  • сравнение с контролем (x_base, dPFmin, плацебо, base_*) — на окне ВАРИАНТА (у ML против базы без ML — только общее окно ML, бриф §1.1);
    рядом — числа контроля по его собственному полному окну (`ctl_full_*`);
  • экв. при стейке 100 = 100·Σ USDT / Σ стейков × сделок/год (`eq` = ret_IS × N_yr; бриф §1), факт USDT/год (`fact`), средний стейк (`stake_avg`);
  • DD_st — макс. просадка закрытых сделок IS в средних стейках, `DD_usdt` — в USDT.
Плацебо (`placebo_pct`) — штатное (случайный отсев той же доли из сделок контроля по годам; смещено новыми сделками — справочно, К3 только
`_m2h_t4_gate_decomp.py`). Ранг внутри пары — среднее min-max-нормировок Σ IS, PF мин, PF ср, плацебо.
Запуск (docker VPS-2): python _m2h_t4_eval.py --controls .../controls_t4p3.csv --out .../t4p3_eval.csv
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import ALL_YEARS, OOS, cfg_years  # noqa: E402

CDIR = Path("/freqtrade/configs/pairs/m2h")


def load(zdir: Path, cfg: str, year: int) -> pd.DataFrame | None:
    z = zdir / f"{cfg}_{year}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["close_timestamp"], float(t["profit_abs"]), float(t.get("stake_amount", np.nan)), bool(t["is_short"]))
            for s in d["strategy"].values() for t in s["trades"]]
    return (pd.DataFrame(rows, columns=["ts", "p", "stake", "short"])
            .astype({"p": float, "stake": float, "short": bool}).sort_values("ts").reset_index(drop=True))


def pf(p: np.ndarray) -> float:
    w, l = p[p > 0].sum(), -p[p < 0].sum()
    return float(w / l) if l > 0 else (float("inf") if w > 0 else 0.0)


def dd(df: pd.DataFrame) -> tuple[float, float]:
    eq = np.r_[0.0, np.cumsum(df["p"].to_numpy(float))]
    d = float((np.maximum.accumulate(eq) - eq).max())
    return d, (d / float(np.nanmean(df["stake"])) if len(df) else float("nan"))


def summary(zdir: Path, cfg: str, isy: tuple[int, ...]) -> tuple[dict, dict]:
    """Метрики `cfg` по годам ALL_YEARS (что есть) и по IS-окну `isy`."""
    ys = {y: load(zdir, cfg, y) for y in ALL_YEARS}
    r: dict = {}
    for y, t in ys.items():
        if t is None:
            r[f"{y}"] = "—"
            continue
        p = t["p"].to_numpy(float)
        r[f"S{y}"], r[f"PF{y}"], r[f"N{y}"] = round(p.sum(), 1), round(pf(p), 2), len(p)
        r[f"ret{y}"] = round(100 * p.sum() / np.nansum(t["stake"]), 2) if len(p) else 0.0
        r[f"{y}"] = f"{p.sum():+.0f}/{pf(p):.2f}/{len(p)}"
    if all(ys[y] is not None for y in isy):
        t = pd.concat([ys[y] for y in isy]).sort_values("ts")
        p = t["p"].to_numpy(float)
        pfs = [r[f"PF{y}"] for y in isy]
        ret = 100 * p.sum() / np.nansum(t["stake"]) if len(p) else 0.0
        n_yr = len(p) / len(isy)
        d_usdt, d_st = dd(t)
        r.update({"win": f"{isy[0]}–{isy[-1]}" if len(isy) > 1 else f"{isy[0]}", "S_IS": round(p.sum(), 1), "PF_min": min(pfs),
                  "PF_avg": round(float(np.mean([min(x, 10.0) for x in pfs])), 3), "PF_IS": round(pf(p), 3), "N_yr": round(n_yr, 1),
                  "ret_IS": round(ret, 3), "eq": round(ret * n_yr, 1), "fact": round(p.sum() / len(isy), 1),
                  "stake_avg": round(float(np.nanmean(t["stake"])), 1) if len(p) else np.nan,
                  "DD_st": round(d_st, 2), "DD_usdt": round(d_usdt, 1),
                  "long_IS": round(float(t.loc[~t["short"], "p"].sum()), 1), "short_IS": round(float(t.loc[t["short"], "p"].sum()), 1)})
    return r, ys


def norm(s: pd.Series) -> pd.Series:
    lo, hi = s.min(), s.max()
    return (s - lo) / (hi - lo) if hi > lo else pd.Series(0.5, index=s.index)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--controls", required=True)
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--configs", default=str(CDIR))
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    zdir, cdir = Path(a.zips), Path(a.configs)
    C = pd.read_csv(a.controls)
    if "block" not in C.columns:
        C["block"] = "all"
    rng = np.random.default_rng(a.seed)
    cache: dict[tuple, tuple[dict, dict]] = {}

    def get(cfg: str, isy: tuple[int, ...]) -> tuple[dict, dict]:
        if (cfg, isy) not in cache:
            cache[(cfg, isy)] = summary(zdir, cfg, isy)
        return cache[(cfg, isy)]

    rows = []
    for _, c in C.iterrows():
        _, isy = cfg_years(c["cfg"], cdir)
        r, ys = get(c["cfg"], isy)
        if "S_IS" not in r:
            rows.append({"pair": c["pair"], "cfg": c["cfg"], "block": c["block"], "control": c["control"], "status": "нет всех IS-лет"})
            continue
        row = {"pair": c["pair"], "cfg": c["cfg"], "block": c["block"], "control": c["control"], "status": "ok", **r}
        b, bys = get(c["control"], isy)                       # контроль на окне варианта (общее окно ML у ML ↔ без ML)
        try:
            _, isy_c = cfg_years(c["control"], cdir)
        except ValueError:                                    # контроль вне именования t4 (чемпион v2b) — класс без ML
            isy_c = isy
        bf, _ = get(c["control"], isy_c)                      # контроль на собственном окне (справочно)
        for k in ("eq", "PF_min", "PF_avg", "N_yr", "S_IS"):
            row[f"ctl_full_{k}"] = bf.get(k)
        row["ctl_full_win"] = bf.get("win")
        if "S_IS" in b:
            row["x_base"] = round(r["ret_IS"] / b["ret_IS"], 2) if b["ret_IS"] > 0 else np.nan
            row["base_ret_IS"], row["base_PF_min"], row["base_PF_avg"], row["base_eq"] = b["ret_IS"], b["PF_min"], b["PF_avg"], b["eq"]
            row["base_DD_usdt"], row["base_S2026"] = b["DD_usdt"], b.get(f"S{OOS}")
            row["dPFmin"] = round(r["PF_min"] - b["PF_min"], 2)
            draws = np.zeros(a.draws)
            ok = True
            for y in isy:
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
    for _, g in R[okm].groupby("pair"):
        pl = g["placebo_pct"].fillna(0.0) if "placebo_pct" in g else pd.Series(0.0, index=g.index)
        R.loc[g.index, "rank"] = ((norm(g["S_IS"]) + norm(g["PF_min"]) + norm(g["PF_avg"]) + norm(pl)) / 4).round(3)
    R.to_csv(a.out, index=False)
    cols = ["cfg", "block", "win", "fact", "eq", "stake_avg", "PF_min", "PF_avg", "N_yr", "DD_usdt", "base_eq", "base_PF_min", "placebo_pct", "rank",
            "2023", "2024", "2025", "2026"]
    pd.set_option("display.width", 340)
    pd.set_option("display.max_columns", 40)
    for pair, g in R[okm].groupby("pair"):
        ctl = g["control"].iloc[0]
        b = get(ctl, cfg_years(g["cfg"].iloc[0], cdir)[1])[0]
        print(f"\n=== {pair}: {len(g)} конфигов; контроль {ctl} на окне {b.get('win')}: экв. {b.get('eq')}, PF ср {b.get('PF_avg')}, PF мин {b.get('PF_min')}, "
              f"N/год {b.get('N_yr')}, DD {b.get('DD_usdt')}, 2026 {b.get('2026')} ===")
        print(g.sort_values("rank", ascending=False)[[x for x in cols if x in g.columns]].head(a.top).to_string(index=False))
    bad = R[~okm]
    if len(bad):
        print(f"\n⚠️ без всех IS-лет: {len(bad)} — {list(bad['cfg'])[:10]}")
    print(f"\nCSV: {a.out}")


if __name__ == "__main__":
    main()
