"""
Ветка MACross-2H v2 — ПОРТФЕЛЬНАЯ ОСЬ (бриф v2 §6): корреляции пар и работа «вице-чемпионов»
в наборе. Портфель в freqtrade НЕ гоняется — всё по сделкам стенда финалистов.

Вход: список «пара=конфиг» (чемпионы и/или вице-чемпионы), zip-результаты стенда по годам
2021–2026, стейк 100 × 3 у всех, одна позиция на пару, слоты независимы (как мультипарный бот с
max_open_trades = число пар).

Что считается:
  1. Ряды PnL по дням и неделям на пару (профит сделки относится к дню закрытия).
  2. Корреляции Пирсона (день, неделя) и корреляция просадок (совпадение дней с DD > 5 % пиковой
     кривой пары); средняя попарная корреляция; кластеры (иерархическая, порог 0.5 по расстоянию 1−ρ).
  3. Наборы: все; жадный отбор по минимальной средней корреляции размера K ∈ {3, 5, 8}; для каждого —
     Σ по годам, PF, maxDD (USDT), Кальмар (Σ IS/год ÷ maxDD IS), худший месяц, доля дней с ≥ 3
     открытыми позициями, пик одновременных позиций; вклад пары = ΔmaxDD при её исключении.
  4. Нулевая модель: случайные сдвиги рядов пар друг относительно друга на целое число недель
     (500 розыгрышей) — распределение средней корреляции и maxDD набора; p = доля розыгрышей с
     maxDD ≤ факта (ниже медианы = диверсификация не лучше случайной).

ЗАПУСК (VPS-2, docker)
  python3 analytics/runs/_m2h_portfolio.py --cfg-map "dash=m2rc_..., avax=m2rc_..., ..." --label vice
"""
from __future__ import annotations

import argparse
import itertools
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)
N_DRAWS: int = 500


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if not t.empty:
        t["open"] = pd.to_datetime(t["open_date"], utc=True)
        t["close"] = pd.to_datetime(t["close_date"], utc=True)
    return t


def load_pair(zips: Path, cfg: str) -> pd.DataFrame:
    """Сделки по всем годам."""
    parts = [trades(zips / f"{cfg}_{y}.zip") for y in YEARS if (zips / f"{cfg}_{y}.zip").exists()]
    parts = [p for p in parts if not p.empty]
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def daily_pnl(t: pd.DataFrame, idx: pd.DatetimeIndex) -> pd.Series:
    """PnL по дням закрытия на общем календаре."""
    s = t.groupby(t.close.dt.floor("D")).profit_abs.sum()
    return s.reindex(idx, fill_value=0.0)


def open_count(t: pd.DataFrame, idx: pd.DatetimeIndex) -> pd.Series:
    """Число дней, когда позиция пары открыта (по календарю дней)."""
    c = pd.Series(0, index=idx)
    for o, cl in zip(t.open.dt.floor("D"), t.close.dt.floor("D")):
        c.loc[o:cl] += 1
    return (c > 0).astype(int)


def max_dd(eq: pd.Series) -> float:
    """Максимальная просадка кривой (USDT)."""
    return float((eq.cummax() - eq).max())


def set_metrics(pnl: pd.DataFrame, opens: pd.DataFrame, members: list[str]) -> dict:
    """Метрики набора пар."""
    p = pnl[members].sum(axis=1)
    eq = p.cumsum()
    is_mask = p.index.year.isin(IS_YEARS) if hasattr(p.index, "year") else pd.Series(True, index=p.index)
    p_is = p[is_mask]
    eq_is = p_is.cumsum()
    by_year = {y: round(float(p[p.index.year == y].sum())) for y in YEARS}
    monthly = p.resample("ME").sum() if hasattr(p, "resample") else p
    conc = opens[members].sum(axis=1)
    corr = pnl[members].corr()
    off = corr.where(~np.eye(len(members), dtype=bool)).stack()
    dd_is = max_dd(eq_is)
    return {
        "набор": "+".join(members), "K": len(members),
        "usdt_is": round(float(p_is.sum())), **{f"y{y}": v for y, v in by_year.items()},
        "pf_is": round(pf(p_is.to_numpy(float)), 2),
        "maxDD_is": round(dd_is), "calmar": round(float(p_is.sum()) / 4 / dd_is, 2) if dd_is > 0 else np.nan,
        "worst_month": round(float(monthly.min())),
        "avg_corr_d": round(float(off.mean()), 3) if len(off) else np.nan,
        "days_ge3_open": round(float((conc >= 3).mean()), 2), "peak_open": int(conc.max()),
        "maxDD_all": round(max_dd(eq)),
    }


def greedy_min_corr(corr: pd.DataFrame, k: int) -> list[str]:
    """Жадный набор размера k с минимальной средней попарной корреляцией (старт — наименее коррелированная пара)."""
    pairs = list(corr.index)
    mean_c = corr.where(~np.eye(len(pairs), dtype=bool)).mean(axis=1)
    chosen = [mean_c.idxmin()]
    while len(chosen) < min(k, len(pairs)):
        rest = [p for p in pairs if p not in chosen]
        nxt = min(rest, key=lambda p: corr.loc[p, chosen].mean())
        chosen.append(nxt)
    return chosen


def null_model(pnl: pd.DataFrame, members: list[str], rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Случайные сдвиги рядов пар по неделям: распределение средней корреляции и maxDD IS набора."""
    corrs, dds = [], []
    is_mask = pnl.index.year.isin(IS_YEARS)
    n = len(pnl)
    for _ in range(N_DRAWS):
        shifted = {}
        for m in members:
            sh = int(rng.integers(0, n // 7)) * 7
            shifted[m] = np.roll(pnl[m].to_numpy(float), sh)
        m = pd.DataFrame(shifted, index=pnl.index)
        c = m.corr()
        corrs.append(float(c.where(~np.eye(len(members), dtype=bool)).stack().mean()))
        dds.append(max_dd(m[is_mask].sum(axis=1).cumsum()))
    return np.asarray(corrs), np.asarray(dds)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: портфельная ось по сделкам")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--cfg-map", dest="cfg_map", required=True, help="пара=конфиг через запятую")
    ap.add_argument("--label", default="set")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/portfolio")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    cfgs = dict(item.split("=") for item in args.cfg_map.replace(" ", "").split(","))
    tr = {p.upper(): load_pair(zips, c) for p, c in cfgs.items()}
    tr = {p: t for p, t in tr.items() if not t.empty}
    idx = pd.date_range("2021-01-01", "2026-09-01", freq="D", tz="UTC")
    pnl = pd.DataFrame({p: daily_pnl(t, idx) for p, t in tr.items()})
    opens = pd.DataFrame({p: open_count(t, idx) for p, t in tr.items()})
    weekly = pnl.resample("W").sum()

    corr_d, corr_w = pnl.corr(), weekly.corr()
    # корреляция просадок: совпадение дней, когда пара в DD > 5 % от пика собственной кривой
    in_dd = pd.DataFrame({p: ((pnl[p].cumsum().cummax() - pnl[p].cumsum()) > 0.05 * pnl[p].cumsum().cummax().clip(lower=1)).astype(int)
                          for p in pnl.columns})
    corr_dd = in_dd.corr()
    corr_d.to_csv(out / f"{args.label}_corr_daily.csv")
    corr_w.to_csv(out / f"{args.label}_corr_weekly.csv")
    corr_dd.to_csv(out / f"{args.label}_corr_drawdown.csv")

    pd.set_option("display.width", 300)
    print(f"=== [{args.label}] пар: {len(pnl.columns)} — корреляция дневных PnL ===")
    print(corr_d.round(2).to_string())
    off = corr_d.where(~np.eye(len(pnl.columns), dtype=bool)).stack()
    offw = corr_w.where(~np.eye(len(pnl.columns), dtype=bool)).stack()
    print(f"средняя попарная: день {off.mean():.3f} (мин {off.min():.2f} {off.idxmin()}, макс {off.max():.2f} {off.idxmax()}); "
          f"неделя {offw.mean():.3f}")

    rows = [set_metrics(pnl, opens, list(pnl.columns))]
    rows[0]["набор"] = "ВСЕ"
    for k in (3, 5, 8):
        if k <= len(pnl.columns):
            rows.append(set_metrics(pnl, opens, greedy_min_corr(corr_d, k)))
    # вклад каждой пары в полный набор: ΔmaxDD IS при исключении
    full = rows[0]
    contrib = []
    for p in pnl.columns:
        rest = [q for q in pnl.columns if q != p]
        m = set_metrics(pnl, opens, rest)
        contrib.append({"pair": p, "usdt_is_pair": round(float(pnl[p][pnl.index.year.isin(IS_YEARS)].sum())),
                        "ΔmaxDD_без_пары": round(m["maxDD_is"] - full["maxDD_is"]),
                        "Δcalmar_без_пары": round((m["calmar"] or 0) - (full["calmar"] or 0), 2),
                        "mean_corr": round(float(corr_d[p].drop(p).mean()), 3)})
    r = pd.DataFrame(rows)
    r.to_csv(out / f"{args.label}_sets.csv", index=False)
    c = pd.DataFrame(contrib).sort_values("ΔmaxDD_без_пары")
    c.to_csv(out / f"{args.label}_contrib.csv", index=False)
    print("\n=== наборы (Σ IS, PF, maxDD IS в USDT, Кальмар, худший месяц, средняя корреляция, занятость слотов) ===")
    print(r.to_string(index=False))
    print("\n=== вклад пары в полный набор (ΔmaxDD при исключении: отрицательное = пара увеличивает DD) ===")
    print(c.to_string(index=False))

    corrs, dds = null_model(pnl, list(pnl.columns), rng)
    print(f"\n=== нулевая модель (500 сдвигов по неделям), полный набор: средняя корреляция факт {off.mean():.3f} "
          f"против p50 {np.median(corrs):.3f} / p05 {np.quantile(corrs, 0.05):.3f}; maxDD IS факт {full['maxDD_is']} "
          f"против p50 {np.median(dds):.0f} / p05 {np.quantile(dds, 0.05):.0f}; p(DD ≤ факта) = {(dds <= full['maxDD_is']).mean():.3f} ===")
    print(f"CSV: {out}")


if __name__ == "__main__":
    main()
