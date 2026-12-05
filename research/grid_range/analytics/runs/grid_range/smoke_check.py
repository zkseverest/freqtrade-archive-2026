"""
Grid-Range: проверка механики движка по сделкам дымового прогона (ордера ног, уровни докупок/тейков, уровень стопа против ядра).

    bash runs/run_py.sh analytics/runs/grid_range/smoke_check.py --zip backtest_results/grid/smoke1.zip [--grid '{...}'] [--show 12]

Проверки: (1) стоп сделки (initial/stop_loss_abs из экспорта) = граница канала сигнального бара ∓ sl_off·ATR (пересчёт ядром по данным);
(2) каждая докупка k исполнена по цене не хуже уровня «первый вход ∓ k·step·u» (open 1h ≤ уровня для лонга); (3) каждый частичный выход — по цене не хуже
цены предыдущей ноги (aux_exit prev); (4) сводка причин выхода и числа входов.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import zipfile

import numpy as np
import pandas as pd

from analytics.signals import grid_range as gc

DATA = "/home/dev/trade/user-data-ai/data/binance/futures"


def load(path: str):
    """Сделки и конфиг узла из zip."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        stats = json.loads(zf.read(main))
        strat = next(iter(stats["strategy"]))
        s = stats["strategy"][strat]
        cfg = None
        cfg_name = next((n for n in names if n.endswith("_config.json")), None)
        if cfg_name:
            cfg = json.loads(zf.read(cfg_name))
    return pd.DataFrame(s["trades"]), cfg


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--grid", default=None, help="JSON секции grid (по умолчанию — из конфига в zip)")
    ap.add_argument("--show", type=int, default=12)
    a = ap.parse_args()
    tr, cfg = load(a.zip)
    g = dict(gc.DEFAULTS)
    g.update({"step": 1.0, "sl_off": 0.5, "sl_mode": "edge", "aux_exit": "prev"})
    if cfg and "grid" in cfg:
        g.update(cfg["grid"])
    if a.grid:
        g.update(json.loads(a.grid))
    tf = (cfg or {}).get("timeframe", "2h")
    if tr.empty:
        print("сделок нет")
        return
    tr["open_ts"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close_ts"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    print(f"сделок {len(tr)} · пары {sorted(tr['pair'].unique())} · причины выхода: {tr['exit_reason'].value_counts().to_dict()}")
    ind_cache = {}
    bad_stop, bad_add, bad_take, n_add, n_take = [], [], [], 0, 0
    rows = []
    for _, t in tr.iterrows():
        pair = t["pair"]
        if pair not in ind_cache:
            fn = os.path.join(DATA, pair.replace("/", "_").replace(":", "_") + f"-{tf}-futures.feather")
            df = pd.read_feather(fn)
            ind = gc.build_indicators(df, tf, g)
            dates = pd.to_datetime(df["date"])
            if dates.dt.tz is None:                       # feather хранит наивное UTC
                dates = dates.dt.tz_localize("UTC")
            ind["date"] = dates
            ind_cache[pair] = ind
        ind = ind_cache[pair]
        prev = ind[ind["date"] < t["open_ts"]]
        row = prev.iloc[-1]
        a_, hi, lo = float(row["atr14"]), float(row["g_hi"]), float(row["g_lo"])
        u = a_ if g["unit"] == "atr" else (hi - lo) / 2
        short = bool(t["is_short"])
        d = -1.0 if short else 1.0
        if g["sl_mode"] == "edge":
            exp_stop = hi + g["sl_off"] * a_ if short else lo - g["sl_off"] * a_
        else:
            exp_stop = None
        es = "sell" if short else "buy"
        orders = [o for o in (t.get("orders") or []) if o.get("order_filled_timestamp") is not None]   # в экспорте filled = None
        entries = [o for o in orders if o.get("ft_order_side") == es]
        exits = [o for o in orders if o.get("ft_order_side") != es]
        p0 = float(entries[0]["safe_price"])
        # initial_stop_loss_abs в экспорте = статический предохранитель −0.99 (ставится до custom_stoploss) — сравниваем итоговый stop_loss_abs
        if exp_stop is not None and t.get("stop_loss_abs") is not None and abs(float(t["stop_loss_abs"]) - exp_stop) / a_ > 0.02:
            bad_stop.append((pair, str(t["open_ts"])[:16], round(float(t["stop_loss_abs"]), 6), round(exp_stop, 6), round((float(t["stop_loss_abs"]) - exp_stop) / a_, 3), len(orders)))
        # ноги: стек по хронологии
        stack = []
        for o in orders:
            if o.get("ft_order_side") == es:
                k = len(stack)
                stack.append(o)
                if k >= 1:
                    n_add += 1
                    level = p0 - d * k * float(g["step"]) * u
                    px = float(o["safe_price"])
                    ok = (px >= level) if short else (px <= level)
                    if not ok:
                        bad_add.append((pair, str(t["open_ts"])[:16], k, round(px, 6), round(level, 6)))
            else:
                if len(stack) >= 2:
                    n_take += 1
                    top, prv = stack[-1], stack[-2]
                    px = float(o["safe_price"])
                    tgt = float(prv["safe_price"])
                    ok = (px <= tgt) if short else (px >= tgt)
                    if not ok and o is not exits[-1]:
                        bad_take.append((pair, str(t["open_ts"])[:16], round(px, 6), round(tgt, 6)))
                    stack.pop()
                elif stack:
                    stack.pop()
        rows.append({"pair": pair.split("/")[0], "side": "S" if short else "L", "open": str(t["open_ts"])[:16], "close": str(t["close_ts"])[:16],
                     "n_in": len(entries), "n_out": len(exits), "reason": t["exit_reason"], "pnl": round(float(t["profit_abs"]), 2),
                     "p0": p0, "stop": round(float(t.get("stop_loss_abs") or 0), 4), "exp_stop": round(exp_stop or 0, 4), "lo": round(lo, 4), "hi": round(hi, 4), "atr": round(a_, 4)})
    out = pd.DataFrame(rows)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print(out.head(a.show).to_string(index=False))
    print("…")
    print(out[out["n_in"] > 1].head(a.show).to_string(index=False))
    print(f"\nдокупок {n_add}, тейков ног {n_take}; входов за сделку: {out['n_in'].value_counts().sort_index().to_dict()}")
    print(f"стоп ≠ ожидаемому (>0.02 ATR): {len(bad_stop)} {bad_stop[:8]}")
    print(f"докупка выше уровня: {len(bad_add)} {bad_add[:8]}")
    print(f"тейк ноги ниже цели: {len(bad_take)} {bad_take[:8]}")
    print(f"Σ {out['pnl'].sum():.1f} · по причинам: {out.groupby('reason')['pnl'].agg(['count', 'sum']).round(1).to_dict('index')}")


if __name__ == "__main__":
    main()
