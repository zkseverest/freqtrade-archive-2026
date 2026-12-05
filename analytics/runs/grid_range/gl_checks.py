"""
Grid-Range M, итерация 0 (бриф `Grid_Range_ML_2026-10.md` §5·0): механические проверки паритета.
  masks — маски сетапов `grid_labels.setup_signals` (по свечам пары) ↔ сигналы стенда `grid_stand.raw_signals` без окна лет (регулярная
          сетка ТФ) на парах --pairs для 6 носителей: множества времён сигналов (лонг и шорт отдельно) должны совпасть;
  rg    — метка `rg_<носитель>` (единицы стейка × 100 = USDT) против P&L сделки стенда на тех же барах БЕЗ цепочки (slip стенда) —
          корреляция и суммы по годам; цель ρ ≥ 0.9 (V0, ZEC 2024–25: метка −327 / стенд с цепочкой −313).

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_checks.py masks --pairs BTC ZEC IOTA
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_checks.py rg --pairs ZEC BTC --carrier g --years 2024-2025
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_stand as gs  # noqa: E402
import gl_nodes  # noqa: E402
from analytics.signals import grid_labels as gl  # noqa: E402
from target_lab.core.data import load_feather  # noqa: E402

USERDATA = "/home/dev/trade/user-data-ai"


def check_masks(pairs: list) -> dict:
    res = {}
    for p in pairs:
        df = load_feather(USERDATA, "binance", f"{p}/USDT:USDT", "2h", "futures")
        ctx = gs.build_ctx(p, "2h", [2022, 2026])
        ctx_l = gl._context(df, "2h")
        for k, base in gl_nodes.CARRIER_NODES.items():
            nd = gs.norm_node(base)
            ind = gs.indicators_for(ctx, nd)
            lm, sm = gs.raw_signals(ctx, nd, ind, None, window=False)
            sl, ss, _ = gl.setup_signals(df, k, _ctx=ctx_l)
            t_stand_l = set(ctx["dates"][lm].asi8.tolist())
            t_stand_s = set(ctx["dates"][sm].asi8.tolist())
            t_lab_l = set(df.index[sl].asi8.tolist())
            t_lab_s = set(df.index[ss].asi8.tolist())
            res[f"{p}:{k}"] = {"stand_l": len(t_stand_l), "lab_l": len(t_lab_l), "stand_s": len(t_stand_s), "lab_s": len(t_lab_s),
                               "diff_l": len(t_stand_l ^ t_lab_l), "diff_s": len(t_stand_s ^ t_lab_s)}
            print(f"{p} {k}: лонг стенд {len(t_stand_l)} / метки {len(t_lab_l)} (разн. {len(t_stand_l ^ t_lab_l)}); "
                  f"шорт {len(t_stand_s)} / {len(t_lab_s)} (разн. {len(t_stand_s ^ t_lab_s)})", flush=True)
    return res


def check_rg(pairs: list, carrier: str, years: list) -> dict:
    out = {}
    for p in pairs:
        df = load_feather(USERDATA, "binance", f"{p}/USDT:USDT", "2h", "futures")
        lab = gl.head_label(df, f"rg_{carrier}", "2h")
        dg = gl.head_label(df, f"dg_{carrier}", "2h")
        ctx = gs.build_ctx(p, "2h", years)
        nd = gs.norm_node(gl_nodes.CARRIER_NODES[carrier])
        ind_df = gs.indicators_for(ctx, nd)
        idx, side = gs.signals_for(ctx, nd, ind_df)
        tr_all = gs.run_node_pair(ctx, nd, 0)                      # с цепочкой — для сверки с суммой V0
        cols = ("atr14", "g_hi", "g_lo", "g_mean", "cs_dn", "cs_up", "g_quiet", "adx14", "g_ema3", "g_vah", "g_val", "g_poc")
        ind = {c: ind_df[c].values for c in cols}
        ind["_df"] = ind_df
        ind["_low"] = ctx["tfdf"]["low"].rolling(2, min_periods=1).min().values.astype(float)
        ind["_high"] = ctx["tfdf"]["high"].rolling(2, min_periods=1).max().values.astype(float)
        ind["_volr"] = ind_df["vol_ratio20"].values.astype(float)
        rows = []
        for i, s in zip(idx, side):
            tr = gs.simulate(ctx, nd, ind, int(i), int(s))
            if tr is None:
                continue
            t = ctx["dates"][int(i)]
            rows.append({"t": t, "year": t.year, "side": int(s), "pnl": tr["pnl"], "lab": float(lab.get(t, np.nan)) * 100.0,
                         "dg": float(dg.get(t, np.nan)), "legs": tr["max_legs"], "reason": tr["reason"]})
        d = pd.DataFrame(rows)
        ok = d["lab"].notna()
        rho = float(np.corrcoef(d.loc[ok, "pnl"], d.loc[ok, "lab"])[0, 1]) if ok.sum() > 2 else float("nan")
        from scipy.stats import spearmanr
        rs = float(spearmanr(d.loc[ok, "pnl"], d.loc[ok, "lab"]).correlation) if ok.sum() > 2 else float("nan")
        by_y = d.groupby("year").agg(N=("pnl", "size"), stand=("pnl", "sum"), label=("lab", "sum")).round(1).to_dict(orient="index")
        out[p] = {"N": int(len(d)), "pearson": round(rho, 3), "spearman": round(rs, 3), "stand_nochain": round(float(d["pnl"].sum()), 1),
                  "label": round(float(d["lab"].sum()), 1), "stand_chain": round(float(sum(x["pnl"] for x in tr_all)), 1),
                  "n_chain": len(tr_all), "sign_agree": round(float((np.sign(d.loc[ok, "pnl"]) == np.sign(d.loc[ok, "lab"])).mean()), 3),
                  "by_year": by_y, "label_nan": int((~ok).sum())}
        print(json.dumps({p: out[p]}, ensure_ascii=False, default=str), flush=True)
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["masks", "rg"])
    ap.add_argument("--pairs", nargs="+", default=["BTC", "ZEC", "IOTA"])
    ap.add_argument("--carrier", default="g")
    ap.add_argument("--years", default="2024-2025")
    a = ap.parse_args()
    if a.cmd == "masks":
        r = check_masks(a.pairs)
        bad = {k: v for k, v in r.items() if v["diff_l"] or v["diff_s"]}
        print(f"ИТОГ masks: проверок {len(r)}, с расхождением {len(bad)}: {bad}")
    else:
        y0, y1 = (int(x) for x in a.years.split("-"))
        check_rg(a.pairs, a.carrier, list(range(y0, y1 + 1)))


if __name__ == "__main__":
    main()
