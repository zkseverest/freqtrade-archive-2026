"""
Grid TF (фабрика Grid_TF_Compare, t·0, бриф §5·0): механика ТФ стенда.
  1) бары в сутках, часы → бары (барьер hb), окно ранга 365 д в барах, выравнивание баров ТФ (часы начала) — по данным пары;
  2) заглядывание: для выборки баров i (сигнальные узла + случайные) индикаторы и маски сигнала пересчитываются на ПРЕФИКСЕ данных, кончающемся баром i
     (начало — за 420 д до i: окно ранга 365 д целиком), и сравниваются с полным расчётом в баре i — маски «состояние и триггер» и ключевые колонки;
  3) вход сделки: бар входа = сигнальный бар + 1 бар ТФ (сигнал на закрытии i, исполнение с open i + 1), цена входа = open бара ТФ = open первой 1h-свечи.
    python analytics/runs/grid_range/gt_mech_check.py --nodes analytics/runs/grid_range/nodes_t_0m.json --cases 1h:ETH:0 1h:ZEC:1 ... [--n-sig 10 --n-rand 5]
  case = ТФ:пара:номер узла в файле.
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.signals import grid_range as gc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402
from analytics.runs.grid_range import grid_stand as gs  # noqa: E402

COLS = ("atr14", "g_mean", "g_val", "g_vah", "g_bb_lo", "g_bb_up", "vol_rank_365", "g_hi", "g_lo")


def masks(df: pd.DataFrame, tf: str, nd: Dict):
    """Индикаторы и маски (лонг, шорт) «состояние и триггер» ядра для узла."""
    ind = gc.build_indicators(df, tf, nd)
    st = gc.state_mask(ind, nd)
    lm, sm = gc.entry_masks(df, ind, nd)
    return ind, (st & lm).values, (st & sm).values


def check_case(tf: str, pair: str, nd: Dict, n_sig: int, n_rand: int, rng: np.random.Generator) -> List[str]:
    """Строки отчёта по случаю: механика окон, заглядывание, вход."""
    out: List[str] = []
    ctx = gs.build_ctx(pair, tf, [2022, 2023, 2024, 2025])
    df = ctx["tfdf"]                                             # как у стенда: индекс — даты на регулярной сетке ТФ
    bpt, bpd = mc.TF_HOURS[tf], mc.bars_per_day(tf)
    hours = sorted(set(df.index[df["close"].notna()].hour))
    hb_bars = int(nd.get("hb", 96)) // bpt
    out.append(f"ТФ {tf} · {pair}: баров/сутки {bpd} (часов в баре {bpt}); часы начала баров {hours[:6]}{'…' if len(hours) > 6 else ''}; "
               f"барьер {nd.get('hb', 96)} ч = {hb_bars} баров; ранг ATR % 365 д = {365 * bpd} баров (мин. 90 д = {90 * bpd})")
    ind_f, lf, sf = masks(df, tf, nd)
    yrs = df.index.year
    win = np.where((yrs >= 2022) & (yrs <= 2025))[0]
    sig = np.intersect1d(np.where(lf | sf)[0], win)
    pick = list(rng.choice(sig, size=min(n_sig, len(sig)), replace=False)) if len(sig) else []
    pick += list(rng.choice(win, size=n_rand, replace=False))
    L = 420 * bpd
    bad_m = bad_c = 0
    for i in sorted(int(x) for x in pick):
        sub = df.iloc[max(0, i - L): i + 1]
        ind_p, lp, sp = masks(sub, tf, nd)
        k = len(sub) - 1
        if bool(lp[k]) != bool(lf[i]) or bool(sp[k]) != bool(sf[i]):
            bad_m += 1
            out.append(f"   ⚠️ маска различается в баре {df.index[i]}: полный L{int(lf[i])}/S{int(sf[i])}, префикс L{int(lp[k])}/S{int(sp[k])}")
        for c in COLS:
            a, b = float(ind_f[c].iloc[i]), float(ind_p[c].iloc[k])
            if (np.isfinite(a) != np.isfinite(b)) or (np.isfinite(a) and abs(a - b) > 1e-7 * max(1.0, abs(a))):
                bad_c += 1
                out.append(f"   ⚠️ {c} в баре {df.index[i]}: полный {a:.10g}, префикс {b:.10g}")
    out.append(f"   заглядывание: баров проверено {len(pick)} (сигнальных {min(n_sig, len(sig))} из {len(sig)}), расхождений масок {bad_m}, колонок {bad_c} "
               f"→ {'NO_LOOKAHEAD' if bad_m == 0 and bad_c == 0 else 'LOOKAHEAD?'}")
    # вход сделки: стенд на паре, узел; бар входа = сигнальный + 1, цена = open бара ТФ = open первой 1h
    trs = gs.run_node_pair(ctx, gs.norm_node(nd), 0)
    ok_bar = ok_px = ok_sig = 0
    dates = ctx["dates"]
    for tr in trs:
        i = tr["i"]
        ok_bar += int(dates[i + 1] - dates[i] == pd.Timedelta(hours=bpt) and tr["open"] == dates[i + 1])
        ok_px += int(abs(tr["p0"] - ctx["o1"][(i + 1) * bpt]) <= 1e-12 * tr["p0"] and abs(tr["p0"] - ctx["o_tf"][i + 1]) <= 1e-12 * tr["p0"])
        ok_sig += int(bool(lf[i]) if tr["side"] == 1 else bool(sf[i]))
    n = len(trs)
    out.append(f"   вход: сделок {n}; бар входа = сигнал + 1 бар ТФ: {ok_bar}/{n}; цена входа = open ТФ = open 1h: {ok_px}/{n}; сигнал ядра в баре i: {ok_sig}/{n} "
               f"→ {'ENTRY_OK' if ok_bar == ok_px == ok_sig == n else 'ENTRY_DIFF'}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--cases", nargs="+", required=True)
    ap.add_argument("--n-sig", type=int, default=10)
    ap.add_argument("--n-rand", type=int, default=5)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    nodes = json.load(open(a.nodes))
    rng = np.random.default_rng(a.seed)
    for c in a.cases:
        tf, pair, k = c.split(":")
        nd = gs.norm_node(nodes[int(k)])
        print(f"### случай {c}: узел {k} " + json.dumps({kk: nodes[int(k)][kk] for kk in sorted(nodes[int(k)])}, ensure_ascii=False))
        for line in check_case(tf, pair, nd, a.n_sig, a.n_rand, rng):
            print(line)
        sys.stdout.flush()


if __name__ == "__main__":
    main()
