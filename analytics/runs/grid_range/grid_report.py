"""
Grid-Range: сводка результатов freqtrade по zip-ам (части по парам складываются) — таблицы «год × сторона», «пара × год», причины выхода,
число ног, просадка по дневной реализованной эквити, капитал. Запуск в контейнере (на хосте нет pandas):

    bash runs/run_py.sh analytics/runs/grid_range/grid_report.py --zips 'backtest_results/grid/base_p*.zip' --title base \
        --out analytics/runs/grid_range/out/base_report.md [--stake 100] [--years 2022 2023 2024 2025]

Метрики: N, WR, Σ USDT, PF (Σ прибыльных / |Σ убыточных|), USDT/год на пару при стейке 100 (Σ года ÷ число пар универсума), maxDD —
по дневной эквити реализованного P&L за всё окно (пик → дно), пик одновременных сделок и маржи (Σ stake открытых сделок с учётом докупок),
необходимый капитал = пик маржи + maxDD, достаточный = пик маржи + 2·maxDD, доход на достаточный капитал = (Σ ÷ лет) ÷ достаточный.
"""
from __future__ import annotations

import argparse
import glob
import io
import json
import os
import zipfile
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd


def load_zip(path: str) -> Tuple[pd.DataFrame, Dict]:
    """Сделки одного результата freqtrade (имена внутри архива — родные, даже если zip переименован)."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        stats = json.loads(zf.read(main))
        strat = next(iter(stats["strategy"]))
        s = stats["strategy"][strat]
    tr = pd.DataFrame(s["trades"])
    if tr.empty:
        return tr, {"strategy": strat, "pairs": s.get("pairlist", [])}
    tr["open_ts"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close_ts"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    tr["year"] = tr["close_ts"].dt.year
    tr["side"] = np.where(tr["is_short"], "short", "long")
    entry_side = {"long": "buy", "short": "sell"}
    def _legs(row) -> Tuple[int, int]:
        es = entry_side[row["side"]]
        orders = [o for o in (row.get("orders") or []) if o.get("order_filled_timestamp") is not None]   # в экспорте filled = None
        n_in = sum(1 for o in orders if o.get("ft_order_side") == es)
        n_out = sum(1 for o in orders if o.get("ft_order_side") != es)
        return n_in, n_out
    legs = tr.apply(_legs, axis=1, result_type="expand")
    tr["n_entries"] = legs[0].astype(int)
    tr["n_exits"] = legs[1].astype(int)
    tr["hours"] = tr["trade_duration"] / 60.0
    # после докупки бэктестер помечает тот же замороженный стоп как trailing (ужесточение при пересчёте позиции) — это стоп
    tr["exit_reason"] = tr["exit_reason"].replace({"trailing_stop_loss": "stop_loss"})
    tr["src"] = os.path.basename(path)
    return tr, {"strategy": strat, "pairs": s.get("pairlist", [])}


def pf(x: pd.Series) -> float:
    """Profit factor: Σ прибыльных / |Σ убыточных| (inf при отсутствии убытков)."""
    g = x[x > 0].sum()
    l = -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def fmt(x: float, nd: int = 2) -> str:
    """Число для markdown (inf → ∞)."""
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    if isinstance(x, float) and np.isinf(x):
        return "∞"
    return f"{x:.{nd}f}"


def block(tr: pd.DataFrame, years: List[int], n_pairs: int, stake: float) -> List[str]:
    """Строки таблицы по годам для подмножества сделок."""
    out = []
    for y in years:
        t = tr[tr["year"] == y]
        if t.empty:
            out.append(f"| {y} | 0 | — | 0 | — | — | — | — |")
            continue
        p = t["profit_abs"]
        out.append(f"| {y} | {len(t)} | {100 * (p > 0).mean():.1f} % | {p.sum():.0f} | {fmt(pf(p))} | {p.sum() / n_pairs:.0f} | "
                   f"{t['n_entries'].mean():.2f} | {t['hours'].median():.0f} |")
    p = tr["profit_abs"]
    pf_years = [pf(tr.loc[tr["year"] == y, "profit_abs"]) for y in years if (tr["year"] == y).any()]
    out.append(f"| **Σ** | {len(tr)} | {100 * (p > 0).mean():.1f} % | {p.sum():.0f} | {fmt(pf(p))} (ср. по годам {fmt(float(np.mean([v for v in pf_years if np.isfinite(v)])) if pf_years else float('nan'))}, "
               f"мин {fmt(min(pf_years) if pf_years else float('nan'))}) | {p.sum() / n_pairs / max(1, len(years)):.0f} | {tr['n_entries'].mean():.2f} | {tr['hours'].median():.0f} |")
    return out


def daily_equity(tr: pd.DataFrame) -> pd.Series:
    """Дневная эквити реализованного P&L (по дате закрытия сделки)."""
    d = tr.groupby(tr["close_ts"].dt.floor("D"))["profit_abs"].sum().sort_index()
    idx = pd.date_range(d.index.min(), d.index.max(), freq="D")
    return d.reindex(idx, fill_value=0.0).cumsum()


def max_dd(eq: pd.Series) -> Tuple[float, int]:
    """Максимальная просадка (абсолют) и наибольшее число дней «под водой»."""
    run_max = eq.cummax().clip(lower=0.0)
    dd = run_max - eq
    under = (dd > 0).astype(int)
    best, cur = 0, 0
    for u in under.values:
        cur = cur + 1 if u else 0
        best = max(best, cur)
    return float(dd.max()), best


def concurrency(tr: pd.DataFrame) -> Tuple[int, float]:
    """Пик одновременных сделок и пик маржи (Σ max_stake_amount открытых сделок) по часовой сетке."""
    if tr.empty:
        return 0, 0.0
    idx = pd.date_range(tr["open_ts"].min().floor("h"), tr["close_ts"].max().ceil("h"), freq="1h")
    cnt = np.zeros(len(idx) + 1)
    mrg = np.zeros(len(idx) + 1)
    idx_ns = np.asarray(idx.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    o_ns = np.asarray(tr["open_ts"].dt.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    c_ns = np.asarray(tr["close_ts"].dt.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    a = np.clip(np.searchsorted(idx_ns, o_ns, side="right") - 1, 0, len(idx) - 1)
    b = np.clip(np.searchsorted(idx_ns, c_ns, side="left"), 0, len(idx))
    stake = tr["max_stake_amount"].fillna(tr["stake_amount"]).values
    np.add.at(cnt, a, 1)
    np.add.at(cnt, b, -1)
    np.add.at(mrg, a, stake)
    np.add.at(mrg, b, -stake)
    return int(np.cumsum(cnt[:-1]).max()), float(np.cumsum(mrg[:-1]).max())


def main() -> None:
    """Собрать отчёт по zip-ам одного узла."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", nargs="+", required=True, help="пути/глобы zip-ов (части по парам)")
    ap.add_argument("--title", default="узел")
    ap.add_argument("--out", required=True)
    ap.add_argument("--stake", type=float, default=100.0)
    ap.add_argument("--years", nargs="*", type=int, default=None)
    ap.add_argument("--n-pairs", type=int, default=None, help="число пар универсума для USDT/год на пару (по умолчанию — из zip-ов)")
    a = ap.parse_args()
    paths = sorted(p for g in a.zips for p in glob.glob(g))
    if not paths:
        raise SystemExit("zip не найдены")
    parts, pairs = [], set()
    for p in paths:
        tr, meta = load_zip(p)
        pairs.update(meta["pairs"])
        if not tr.empty:
            parts.append(tr)
    n_pairs = a.n_pairs or max(1, len(pairs))
    tr = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
    lines = [f"# Grid-Range · {a.title}", "", f"Источники: {', '.join(os.path.basename(p) for p in paths)} · пар {n_pairs} · стейк {a.stake:.0f}", ""]
    if tr.empty:
        lines.append("Сделок нет.")
        open(a.out, "w").write("\n".join(lines))
        print("\n".join(lines))
        return
    years = a.years or sorted(tr["year"].unique().tolist())
    hdr = ["| год | N | WR | Σ USDT | PF | USDT/год на пару | ног/сделку | медиана ч |", "|---|---:|---:|---:|---:|---:|---:|---:|"]
    lines += ["## По годам (обе стороны)", ""] + hdr + block(tr, years, n_pairs, a.stake) + [""]
    for side in ("long", "short"):
        t = tr[tr["side"] == side]
        if t.empty:
            continue
        lines += [f"## По годам · {side}", ""] + hdr + block(t, years, n_pairs, a.stake) + [""]
    eq = daily_equity(tr)
    dd, under = max_dd(eq)
    peak_n, peak_m = concurrency(tr)
    total = float(tr["profit_abs"].sum())
    k_need, k_suff = peak_m + dd, peak_m + 2 * dd
    lines += ["## Просадка и капитал (реализованный P&L, дневная эквити)", "",
              f"- Σ {total:.0f} USDT за {len(years)} лет; maxDD {dd:.0f} USDT, под водой до {under} дн.",
              f"- пик одновременных сделок {peak_n}, пик маржи {peak_m:.0f} USDT (с докупками)",
              f"- капитал необходимый {k_need:.0f}, достаточный {k_suff:.0f} USDT → доход на достаточный капитал {100 * total / len(years) / k_suff if k_suff > 0 else float('nan'):.1f} %/год", ""]
    # просадка по годам
    lines += ["| год | maxDD года (USDT) | дней под водой |", "|---|---:|---:|"]
    for y in years:
        t = tr[tr["year"] == y]
        if t.empty:
            continue
        d_y, u_y = max_dd(daily_equity(t))
        lines.append(f"| {y} | {d_y:.0f} | {u_y} |")
    lines.append("")
    # причины выхода
    lines += ["## Причины выхода (все годы)", "", "| причина | N | Σ USDT | PF | WR |", "|---|---:|---:|---:|---:|"]
    for r, t in tr.groupby("exit_reason"):
        lines.append(f"| {r} | {len(t)} | {t['profit_abs'].sum():.0f} | {fmt(pf(t['profit_abs']))} | {100 * (t['profit_abs'] > 0).mean():.1f} % |")
    lines.append("")
    # число ног
    lines += ["## Ноги решётки (входов за сделку, с учётом циклов)", "", "| входов | N | Σ USDT | PF | WR | частичных выходов (ср.) |", "|---|---:|---:|---:|---:|---:|"]
    for n, t in tr.groupby("n_entries"):
        lines.append(f"| {n} | {len(t)} | {t['profit_abs'].sum():.0f} | {fmt(pf(t['profit_abs']))} | {100 * (t['profit_abs'] > 0).mean():.1f} % | {t['n_exits'].mean():.2f} |")
    lines.append("")
    # пара × год
    lines += ["## Пара × год (Σ USDT / N / PF)", ""]
    lines.append("| пара | " + " | ".join(str(y) for y in years) + " | Σ | USDT/год |")
    lines.append("|---|" + "---:|" * (len(years) + 2))
    for pair, t in sorted(tr.groupby("pair"), key=lambda kv: -kv[1]["profit_abs"].sum()):
        cells = []
        for y in years:
            ty = t[t["year"] == y]
            cells.append("—" if ty.empty else f"{ty['profit_abs'].sum():.0f} / {len(ty)} / {fmt(pf(ty['profit_abs']))}")
        lines.append(f"| {pair.split('/')[0]} | " + " | ".join(cells) + f" | {t['profit_abs'].sum():.0f} | {t['profit_abs'].sum() / len(years):.0f} |")
    lines.append("")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write("\n".join(lines))
    print("\n".join(lines[: 12 + 2 * (len(years) + 3)]))
    print(f"... отчёт целиком: {a.out}")


if __name__ == "__main__":
    main()
