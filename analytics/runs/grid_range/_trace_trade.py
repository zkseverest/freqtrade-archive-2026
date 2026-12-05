"""Отладка сверки стенд ↔ freqtrade: трасса одной сделки стенда и ордера той же сделки из zip freqtrade.
    bash runs/run_py.sh analytics/runs/grid_range/_trace_trade.py --pair ZEC --open 2024-07-19T22:00 --zip backtest_results/grid/smoke3.zip [--node '{}']
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile

import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import grid_stand as gs  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", required=True)
    ap.add_argument("--open", required=True)
    ap.add_argument("--zip", required=True)
    ap.add_argument("--node", default="{}")
    ap.add_argument("--years", default="2024-2024")
    a = ap.parse_args()
    y0, y1 = a.years.split("-")
    nd = gs.norm_node(json.loads(a.node))
    ctx = gs.build_ctx(a.pair, "2h", list(range(int(y0), int(y1) + 1)))
    ind_df = gs.indicators_for(ctx, nd)
    cols = ("atr14", "g_hi", "g_lo", "g_mean", "cs_dn", "cs_up", "g_quiet", "adx14", "g_ema3")
    ind = {c: ind_df[c].values for c in cols}
    ind["_df"] = ind_df
    t_open = pd.Timestamp(a.open, tz="UTC")
    i = int(ctx["dates"].get_loc(t_open)) - 1
    bpt = mc.TF_HOURS["2h"]
    print(f"сигнальный бар {ctx['dates'][i]} i={i}; ATR {ind['atr14'][i]:.4f} hi {ind['g_hi'][i]:.4f} lo {ind['g_lo'][i]:.4f} mean {ind['g_mean'][i]:.4f}")
    for side in (1, -1):
        tr = []
        res = gs.simulate(ctx, nd, ind, i, side, trace=tr)
        if res is None:
            continue
        print(f"--- стенд side {side}: pnl {res['pnl']:.3f} reason {res['reason']} entries {res['entries']} takes {res['n_takes']} stop {res['stop']:.4f}")
        for ev in tr:
            kind, j, px, extra = ev
            print(f"   {kind:5s} {ctx['o1'][j] if False else ''}{pd.Timestamp(ctx['dates'][0]) + pd.Timedelta(hours=j)} px {px:.4f} ({extra if isinstance(extra, str) else round(float(extra), 4)})")
    with zipfile.ZipFile(a.zip) as zf:
        main_ = next(n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        s = json.loads(zf.read(main_))["strategy"]
        s = s[next(iter(s))]
    for t in s["trades"]:
        if t["pair"].startswith(a.pair + "/") and pd.Timestamp(t["open_timestamp"], unit="ms", tz="UTC") == t_open:
            print(f"--- freqtrade: {'short' if t['is_short'] else 'long'} pnl {t['profit_abs']:.3f} reason {t['exit_reason']} stop {t.get('stop_loss_abs')}")
            for o in t["orders"]:
                print(f"   {o['ft_order_side']:4s} {pd.Timestamp(o['order_filled_timestamp'], unit='ms', tz='UTC')} px {o['safe_price']} amt {o['amount']} tag {o.get('ft_order_tag')}")


if __name__ == "__main__":
    main()
