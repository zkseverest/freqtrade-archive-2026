"""
Grid-Range: разбор сделок по состояниям индикаторов на сигнальном баре первого входа (аннотации, не фильтры): ADX14, ранги ER / ширины
Боллинджера / ATR % за 365 д, ширина канала в ATR, возраст коридора, наклон средней, расширение ATR14/ATR100, положение в канале.
Для каждого признака — терцили (по всем сделкам узла) × год: N, Σ, PF. Запуск в контейнере:

    bash runs/run_py.sh analytics/runs/grid_range/state_breakdown.py --zips 'backtest_results/grid/v5_base_p*.zip' --title v5_base \
        --out analytics/runs/grid_range/out/v5_base_states.md [--grid '{...}']
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import zipfile

import numpy as np
import pandas as pd

from analytics.signals import grid_range as gc

DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
FEATURES = {"adx14": "ADX14", "er_rank": "ранг ER(20)", "bbw_rank": "ранг ширины Боллинджера", "vol_rank_365": "ранг ATR % 365 д",
            "g_w": "ширина канала / ATR", "g_age": "возраст коридора (бары)", "g_slope": "наклон средней за 12 баров / ATR",
            "g_vexp": "ATR14 / ATR100", "g_pos": "положение в канале (0 низ … 1 верх)", "g_dev": "отклонение от средней / ATR"}


def load(path: str):
    """Сделки и секция grid из zip."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        stats = json.loads(zf.read(main))
        strat = next(iter(stats["strategy"]))
        s = stats["strategy"][strat]
        cfg_name = next((n for n in names if n.endswith("_config.json")), None)
        cfg = json.loads(zf.read(cfg_name)) if cfg_name else {}
    tr = pd.DataFrame(s["trades"])
    return tr, cfg


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", nargs="+", required=True)
    ap.add_argument("--title", default="узел")
    ap.add_argument("--out", required=True)
    ap.add_argument("--grid", default=None)
    ap.add_argument("--bins", type=int, default=3)
    a = ap.parse_args()
    paths = sorted(p for g in a.zips for p in glob.glob(g))
    parts, cfg = [], {}
    for p in paths:
        tr, c = load(p)
        cfg = cfg or c
        if not tr.empty:
            parts.append(tr)
    tr = pd.concat(parts, ignore_index=True)
    g = dict(gc.DEFAULTS)
    g.update(cfg.get("grid", {}))
    if a.grid:
        g.update(json.loads(a.grid))
    tf = cfg.get("timeframe", "2h")
    tr["open_ts"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close_ts"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    tr["year"] = tr["close_ts"].dt.year
    tr["side"] = np.where(tr["is_short"], "short", "long")
    # аннотации сигнального бара (последний закрытый бар до открытия)
    feats = {k: np.full(len(tr), np.nan) for k in FEATURES}
    for pair, idx in tr.groupby("pair").groups.items():
        fn = os.path.join(DATA, pair.replace("/", "_").replace(":", "_") + f"-{tf}-futures.feather")
        df = pd.read_feather(fn)
        ind = gc.build_indicators(df, tf, g)
        dates = pd.to_datetime(df["date"])
        if dates.dt.tz is None:
            dates = dates.dt.tz_localize("UTC")
        d_ns = dates.values.astype("datetime64[ns]").astype("int64")
        o_ns = tr.loc[idx, "open_ts"].dt.tz_convert(None).values.astype("datetime64[ns]").astype("int64")
        pos = np.searchsorted(d_ns, o_ns, side="left") - 1          # последний бар с date < open
        pos = np.clip(pos, 0, len(df) - 1)
        for k in FEATURES:
            feats[k][np.asarray(list(idx))] = ind[k].values[pos]
    for k in FEATURES:
        tr[k] = feats[k]
    years = sorted(tr["year"].unique().tolist())
    lines = [f"# Grid-Range · состояния на входе · {a.title}", "", f"Сделок {len(tr)}; терцили по всем сделкам узла; ячейка = Σ USDT / N / PF.", ""]
    for k, name in FEATURES.items():
        s = tr[k]
        if s.notna().sum() < 10:
            continue
        try:
            tr["_b"], edges = pd.qcut(s, a.bins, labels=False, duplicates="drop", retbins=True)
        except ValueError:
            continue
        # границы — фактические (при массе одинаковых значений, например наклон = 0, корзин меньше, чем bins)
        lines += [f"## {name} (`{k}`)", "", "| терциль (диапазон) | " + " | ".join(str(y) for y in years) + " | Σ | PF Σ | лонг Σ / PF | шорт Σ / PF |",
                  "|---|" + "---:|" * (len(years) + 4)]
        for b, t in tr.groupby("_b"):
            b = int(b)
            cells = []
            for y in years:
                ty = t[t["year"] == y]
                cells.append("—" if ty.empty else f"{ty['profit_abs'].sum():.0f} / {len(ty)} / {pf(ty['profit_abs']):.2f}")
            tl, ts = t[t["side"] == "long"], t[t["side"] == "short"]
            lines.append(f"| {b + 1} ({edges[b]:.2f}…{edges[b + 1]:.2f}) | " + " | ".join(cells) +
                         f" | {t['profit_abs'].sum():.0f} | {pf(t['profit_abs']):.2f} | {tl['profit_abs'].sum():.0f} / {pf(tl['profit_abs']) if len(tl) else float('nan'):.2f}"
                         f" | {ts['profit_abs'].sum():.0f} / {pf(ts['profit_abs']) if len(ts) else float('nan'):.2f} |")
        lines.append("")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
