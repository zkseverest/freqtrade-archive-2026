"""
Grid-Range: сверка стенд ↔ freqtrade по сделкам: совпадение по (пара, сторона, бар входа), Δ P&L на сделку, ΔΣ, причины выхода, ноги.

    bash runs/run_py.sh analytics/runs/grid_range/compare_stand_ft.py --stand analytics/runs/grid_range/out/<tag>/trades.feather [--node 0] \
        --zip backtest_results/grid/smoke3.zip
Допуск принятия стенда (бриф §4, как у MR-Range): N ±3 %, Σ ±5 %.
"""
from __future__ import annotations

import argparse
import json
import zipfile

import numpy as np
import pandas as pd


def load_ft(path: str) -> pd.DataFrame:
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        stats = json.loads(zf.read(main))
        s = stats["strategy"][next(iter(stats["strategy"]))]
    tr = pd.DataFrame(s["trades"])
    tr["open"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["side"] = np.where(tr["is_short"], -1, 1)
    tr["pair"] = tr["pair"].str.split("/").str[0]
    tr["reason"] = tr["exit_reason"].replace({"trailing_stop_loss": "stop", "stop_loss": "stop"})
    entry_side = np.where(tr["is_short"], "sell", "buy")
    tr["n_in"] = [sum(1 for o in os_ if o.get("ft_order_side") == es and o.get("order_filled_timestamp") is not None) for os_, es in zip(tr["orders"], entry_side)]
    return tr[["pair", "side", "open", "profit_abs", "reason", "n_in", "close_timestamp"]].rename(columns={"profit_abs": "pnl_ft"})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stand", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--zip", required=True, nargs="+", help="один или несколько zip (части по парам)")
    a = ap.parse_args()
    st = pd.read_feather(a.stand)
    st = st[st["node"] == a.node].copy()
    st["open"] = pd.to_datetime(st["open"], utc=True)
    ft = pd.concat([load_ft(z) for z in a.zip], ignore_index=True)
    key = ["pair", "side", "open"]
    m = st.merge(ft, on=key, how="outer", indicator=True)
    both = m[m["_merge"] == "both"]
    print(f"стенд N {len(st)} Σ {st['pnl'].sum():.1f} | freqtrade N {len(ft)} Σ {ft['pnl_ft'].sum():.1f} | ΔN {100 * (len(st) / max(1, len(ft)) - 1):+.1f} % "
          f"ΔΣ {100 * (st['pnl'].sum() / ft['pnl_ft'].sum() - 1) if ft['pnl_ft'].sum() != 0 else float('nan'):+.1f} %")
    print(f"совпавших по (пара, сторона, бар входа): {len(both)}; только стенд {int((m['_merge'] == 'left_only').sum())}; только freqtrade {int((m['_merge'] == 'right_only').sum())}")
    if not both.empty:
        d = both["pnl"] - both["pnl_ft"]
        print(f"Δ P&L на совпавшую сделку: средняя {d.mean():+.3f}, |Δ| медиана {d.abs().median():.3f}, макс {d.abs().max():.2f}")
        same_reason = (both["reason_x"] == both["reason_y"]).mean() if "reason_x" in both.columns else float("nan")
        print(f"причина выхода совпала: {100 * same_reason:.1f} %; входов за сделку: стенд {both['entries'].mean():.2f}, freqtrade {both['n_in'].mean():.2f}")
        print("причины стенд:", st["reason"].value_counts().to_dict())
        print("причины freqtrade:", ft["reason"].value_counts().to_dict())
        worst = both.assign(d=d.abs()).sort_values("d", ascending=False).head(6)
        print(worst[["pair", "side", "open", "pnl", "pnl_ft", "reason_x", "reason_y", "entries", "n_in"]].to_string(index=False))
    ok = abs(len(st) / max(1, len(ft)) - 1) <= 0.03 and (ft["pnl_ft"].sum() != 0 and abs(st["pnl"].sum() / ft["pnl_ft"].sum() - 1) <= 0.05)
    print("СТЕНД ПРИНЯТ (N ±3 %, Σ ±5 %)" if ok else "СТЕНД НЕ В ДОПУСКЕ")


if __name__ == "__main__":
    main()
