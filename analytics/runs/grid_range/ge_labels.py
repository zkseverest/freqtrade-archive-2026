"""
Grid 1h, часть 7, S2 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.1): метки ML по сторонам на ВСЕХ сетапах опоры (сигнальные бары узла без ML по всей истории кадра,
`gc_stand.raw_signals(window=False)` — те же события, что у порога гейта по портфелю). Сделка метки — функция стенда `gc_stand.simulate` (вход open[t + 1], решётка докупок,
стоп 3.5 ATR от первого входа, цель SMA ± 1 ATR, барьер 96 ч): метка стоп / тейк = исполнение (`feedback_label_execution_barriers`). Знак — против позиции (сторона сетапа),
у всех голов «выше = лучше». Горизонты H — по сторонам из S1 (`out/e_1/stopstats.json`: p50 / p80 времени до стопа, барьер), `feedback_label_horizon_from_trade_stats`.
Путь сделки (как метки части 2): свеча выхода по цели / барьеру не входит, свеча стопа — входит.
  st_<H>        1 — нет стопа в первые H ч сделки, 0 — стоп (H: p50 | p80 | hb);
  tts           часы до стопа (без стопа — hb + 1);
  mae<сотые>_<H> 1 — MAE пути за min(H, выход) < h ATR сигнального бара, 0 — ≥ h (h 1.5 / 2.0 / 2.5; H: p50 | p80 | x — до выхода);
  ax350         якорь «MAE до выхода < 3.5 ATR (= стоп)» — паритет со стопом стенда (reason == stop ⇔ ax350 == 0);
  contx         режим держится до выхода: ≥ 80 % закрытий 1h внутри области стоимости узла (VAL..VAH бара) и нет закрытия за областью дальше 1 ATR бара (m15 / часть 2);
  cont_<H>      то же за K = H баров (H: p50 | p80);
  extw12        дно (лонг: min low[t−2..t]) / вершина (шорт) сетапа — экстремум окна [t − 12, t + 12];
  rg            P&L сделки метки / стейк (R при стейке 100 × 3).
Выход — `out/e_lab/<car>/<пара>.feather`: date (сетка 1h пары), setup (+1 / −1 / 0), y_<голова>, служебные reason / dur_h / mae_x; `_meta.json` — доли, паритет, «оба входа».
    CPUS=4 MEM=4g bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_labels.py --nodes analytics/runs/grid_range/nodes_e_0a.json --node 0 --car f1a \
        --hz-name F1а-фин [--pairs …] [--workers 4]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import Pool
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
MAE_H = (1.5, 2.0, 2.5)
ANCHOR = 3.5


def hz_of(stats: Dict, name: str) -> Dict[int, Dict[str, int]]:
    """Горизонты по стороне (+1 / −1): p50 / p80 времени до стопа (ч, округление), барьер."""
    out = {}
    for s, sn in ((1, "лонг"), (-1, "шорт")):
        st = stats[f"{name}|{sn}"]
        out[s] = {"p50": int(round(st["tts_p50"])), "p80": int(round(st["tts_p80"]))}
    return out


def heads(hb: int) -> List[str]:
    hs = ["st_p50", "st_p80", "st_hb", "tts"]
    hs += [f"mae{int(round(100 * h)):03d}_{k}" for h in MAE_H for k in ("p50", "p80", "x")]
    hs += ["ax350", "contx", "cont_p50", "cont_p80", "extw12", "rg"]
    return hs


def labels_pair(args: Tuple) -> Dict:
    pair, node, hz, hb = args
    t0 = time.time()
    ctx = gs.build_ctx(pair, "1h", YEARS)
    nd = gs.norm_node(node)
    ind_df = gs.indicators_for(ctx, nd)
    lm, sm = gs.raw_signals(ctx, nd, ind_df, None, window=False)
    # «оба входа возможны» (бриф S2, голова side): триггер обеих сторон на одном баре в состоянии узла — до взаимного гашения
    lm0, sm0 = gs.gc.entry_masks(ctx["tfdf"], ind_df, nd)
    st_m = gs.gc.state_mask(ind_df, nd).values
    both_pre = int((lm0.values & sm0.values & st_m).sum())
    sc: Dict = {}
    gs.run_node_pair(ctx, nd, 0, sim_cache=sc)                 # таблица ind движка стенда (как цепочка) — в sc["_ind"]
    ind = sc["_ind"][gs.sim_key(nd)]
    h1, l1, c1 = ctx["h1"], ctx["l1"], ctx["c_tf"]
    n = len(ctx["dates"])
    val, vah = ind_df["g_val"].values.astype(float), ind_df["g_vah"].values.astype(float)
    atr = ind_df["atr14"].values.astype(float)
    with np.errstate(invalid="ignore"):
        inside = (c1 >= val) & (c1 <= vah)
        far = (c1 < val - atr) | (c1 > vah + atr)
    okc = np.isfinite(c1) & np.isfinite(val) & np.isfinite(vah)
    hl = heads(hb)
    Y = {h: np.full(n, np.nan, dtype=np.float32) for h in hl}
    setup = np.zeros(n, dtype=np.int8)
    reason = np.full(n, "", dtype=object)
    dur = np.full(n, np.nan, dtype=np.float32)
    maex = np.full(n, np.nan, dtype=np.float32)
    hi_tf, lo_tf = ctx["tfdf"]["high"].values.astype(float), ctx["tfdf"]["low"].values.astype(float)
    par_bad = 0
    for i in np.flatnonzero(lm | sm):
        s = 1 if lm[i] else -1
        setup[i] = s
        tr = gs.simulate(ctx, nd, ind, int(i), s)
        if tr is None:
            continue
        a = float(ind["atr14"][i])
        j0, jx, p0 = int(tr["j0"]), int(tr["jx"]), float(tr["p0"])
        is_stop = tr["reason"] == "stop"
        end = jx + 1 if is_stop else jx                         # свеча стопа входит, свеча выхода по цели / барьеру — нет
        adv = (p0 - l1[j0:max(end, j0 + 1)]) if s == 1 else (h1[j0:max(end, j0 + 1)] - p0)
        adv = np.where(np.isfinite(adv), adv, 0.0)
        cum = np.maximum.accumulate(np.maximum(adv, 0.0)) / a     # MAE пути в ATR сигнального бара (по часам от входа)
        m_x = float(cum[-1]) if len(cum) else 0.0
        reason[i], dur[i], maex[i] = tr["reason"], float(jx - j0), m_x
        H = dict(hz[s], hb=hb)
        for k in ("p50", "p80", "hb"):
            Y[f"st_{k}"][i] = 0.0 if (is_stop and (jx - j0) < H[k]) else 1.0
        Y["tts"][i] = float(jx - j0) if is_stop else float(hb + 1)
        for h in MAE_H:
            for k in ("p50", "p80", "x"):
                mm = m_x if k == "x" else (float(cum[min(H[k], len(cum)) - 1]) if len(cum) else 0.0)
                Y[f"mae{int(round(100 * h)):03d}_{k}"][i] = float(mm < h)
        Y["ax350"][i] = float(m_x < ANCHOR - 1e-9)
        par_bad += int((Y["ax350"][i] == 0.0) != is_stop)
        k_end = (jx if is_stop else jx - 1)                       # последний удержанный бар (1h = ТФ)
        for nm, K in (("contx", max(k_end - int(i), 1)), ("cont_p50", H["p50"]), ("cont_p80", H["p80"])):
            if i + K >= n:
                continue
            sl_ = slice(int(i) + 1, int(i) + 1 + K)
            ok = okc[sl_]
            if ok.sum() < max(1, K // 2):
                continue
            Y[nm][i] = float(inside[sl_][ok].mean() >= 0.8 and not far[sl_][ok].any())
        O = 12
        if i + O < n and i - O >= 0:
            if s == 1:
                pl = float(np.nanmin(lo_tf[i - 2:i + 1]))
                Y["extw12"][i] = float(pl <= np.nanmin(lo_tf[i - O:i - 2]) and pl <= np.nanmin(lo_tf[i + 1:i + 1 + O]))
            else:
                ph = float(np.nanmax(hi_tf[i - 2:i + 1]))
                Y["extw12"][i] = float(ph >= np.nanmax(hi_tf[i - O:i - 2]) and ph >= np.nanmax(hi_tf[i + 1:i + 1 + O]))
        Y["rg"][i] = float(tr["pnl"]) / gs.STAKE
    out = pd.DataFrame({"date": ctx["dates"], "setup": setup})
    for h in hl:
        out[f"y_{h}"] = Y[h]
    out["reason"] = reason.astype(str)
    out["dur_h"] = dur
    out["mae_x"] = maex
    yrs = ctx["dates"].year.values
    stat = {"pair": pair, "setups_L": int((setup == 1).sum()), "setups_S": int((setup == -1).sum()), "both_pre": both_pre,
            "labelled": int(np.isfinite(Y["st_hb"]).sum()), "parity_bad": par_bad,
            "by_year": {int(y): [int(((setup == 1) & (yrs == y)).sum()), int(((setup == -1) & (yrs == y)).sum())] for y in YEARS},
            "secs": round(time.time() - t0, 1)}
    return {"df": out, "stat": stat}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--node", type=int, required=True)
    ap.add_argument("--car", required=True)
    ap.add_argument("--hz-json", default=os.path.join(BASE, "out", "e_1", "stopstats.json"))
    ap.add_argument("--hz-name", required=True)
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    node = json.load(open(a.nodes))[a.node]
    hz = hz_of(json.load(open(a.hz_json)), a.hz_name)
    hb = int(node.get("hb", 96))
    od = os.path.join(BASE, "out", "e_lab", a.car)
    os.makedirs(od, exist_ok=True)
    pairs = a.pairs or list(gs.PAIRS_ALL)
    jobs = [(p, node, hz, hb) for p in pairs]
    stats: List[Dict] = []
    t0 = time.time()
    with Pool(a.workers) as pool:
        for r in pool.imap_unordered(labels_pair, jobs):
            p = r["stat"]["pair"]
            r["df"].to_feather(os.path.join(od, f"{p}.feather"))
            stats.append(r["stat"])
            print(f"{p}: сетапов L {r['stat']['setups_L']} / S {r['stat']['setups_S']}, меток {r['stat']['labelled']}, паритет ✗ {r['stat']['parity_bad']}, "
                  f"оба входа {r['stat']['both_pre']}, {r['stat']['secs']} с", flush=True)
    stats.sort(key=lambda x: x["pair"])
    sL, sS = sum(x["setups_L"] for x in stats), sum(x["setups_S"] for x in stats)
    both = sum(x["both_pre"] for x in stats)
    allp = pd.concat([pd.read_feather(os.path.join(od, f"{x['pair']}.feather")) for x in stats], ignore_index=True)
    allp["year"] = pd.to_datetime(allp["date"], utc=True).dt.year
    lab = allp[allp["setup"] != 0]
    shares = {}
    for h in heads(hb):
        c = f"y_{h}"
        shares[h] = {side: {int(y): (round(float(g[c].mean()), 4) if g[c].notna().any() else None) for y, g in lab[lab["setup"] == sv].groupby("year")}
                     for side, sv in (("L", 1), ("S", -1))}
    meta = {"car": a.car, "node": node, "hz": {str(k): v for k, v in hz.items()}, "hb": hb, "pairs": len(stats), "setups_L": sL, "setups_S": sS,
            "both_pre": both, "both_share": round(both / max(sL + sS, 1), 5), "parity_bad": sum(x["parity_bad"] for x in stats),
            "labelled": sum(x["labelled"] for x in stats), "by_pair": stats, "shares": shares, "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k not in ("by_pair", "shares", "node")}, ensure_ascii=False))
    print("LABELS_OK")


if __name__ == "__main__":
    main()
