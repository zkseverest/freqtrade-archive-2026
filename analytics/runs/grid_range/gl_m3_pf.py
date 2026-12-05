"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.2): портфельная ось стенда — все 36 пар в одном временном порядке.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_pf.py --tag m3_pf --p23 1 2 6 8 9 --p5 1 2 5 8 --draws 200
    GRID_SLIP=0 bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_pf.py --tag m3_pf_s0 --p23 1 6 --draws 0 --export L15 P24a   # сверка с freqtrade

Ступень A (по парам): контекст стенда, сигналы узла (тот же гейт и порог по портфелю, что `grid_stand`), сделка КАЖДОГО сигнала (`grid_stand.simulate`, с трассой ног);
эталон — цепочка стенда `run_node_pair`.
Ступень B (портфель): кандидаты всех пар по времени входа (open бара i+1; при равенстве — порядок универсума); правило пары как в стенде (сигнальный бар > бара ТФ выхода
предыдущей сделки); пропущенный сигнал пару не занимает (перецепление); позиция освобождается на 1h-баре выхода (стоп — со следующего 1h-бара).
  П2 L ∈ {10, 15, 20} — вход пропускается при ≥ L открытых позиций;
  П3 пауза P ∈ {24, 48} ч — событие = стоп пары в момент t (конец его 1h-бара); если в (t − 24 ч, t] стопы у ≥ 2 разных пар → пауза [t, t + P), перекрытия сливаются;
     «e» — запрещены первые входы; «a» — и докупки открытых сделок (тейк не запрещается; сделки пересимулируются с маской 1h-баров, стоп и выход от ног не зависят);
  П5 вето входа по времени входа UTC: sun — воскресенье, h00 — бар 00–02, both — объединение (на уровне сигнала, с перецеплением).
Плацебо (--draws): П2 — случайный пропуск попыток входа с долей, пропущенной лимитом; П3 — то же число пауз тех же длин в случайные моменты тех же лет; П5 — случайное вето той же
доли сигналов. Регрессия: ось выкл = `run_node_pair` побайтно (пара, бар, сторона, выход, pnl, причина) → REG_OK; маска докупок из нулей = `simulate` без маски → SIM_REG_OK.
Метрики (IS 2022–2025 по году закрытия; DD — дневной P&L по дню закрытия): Σ IS, PF по годам, мин. PF, N/год, maxDD, Σ / DD, 2026, пик позиций, пик маржи (ноги × 100 по часам),
K = пик маржи + 2 × maxDD, доход %/год на K, перцентиль Σ / DD среди плацебо. «Улучшает» = доход на K > опорного, Σ / DD ≥ опорного и Σ / DD > p95 плацебо.
Выход: out/m3/<tag>/pf_axis.md / .csv, p5.md / .csv, trades_<вариант>.feather (--export).
"""
from __future__ import annotations

import argparse
import heapq
import os
import sys
import time
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_stand as gs  # noqa: E402
from gl_m2_nodes import TOP15  # noqa: E402
from gl_nodes import CARRIER_NODES  # noqa: E402

PRED = "/home/dev/trade/analytics/runs/grid_range/pred/m2_top15"
EPOCH = pd.Timestamp("2020-01-01", tz="UTC")
YEARS = [2022, 2023, 2024, 2025, 2026]
IS_YEARS = (2022, 2023, 2024, 2025)
H_IS1 = int((pd.Timestamp("2026-01-01", tz="UTC") - EPOCH) / pd.Timedelta(hours=1))
H_END = int((pd.Timestamp("2026-10-01", tz="UTC") - EPOCH) / pd.Timedelta(hours=1))
PAUSE_WIN, PAUSE_NEED = 24, 2
P2_VARIANTS = [("L10", 10), ("L15", 15), ("L20", 20)]
P3_VARIANTS = [("P24e", 24, False), ("P48e", 48, False), ("P24a", 24, True), ("P48a", 48, True)]
P5_VARIANTS = ["sun", "h00", "both"]


def node_of(num: int) -> Dict:
    t = next(x for x in TOP15 if x[0] == num)
    return gs.norm_node({**CARRIER_NODES[t[1]], "ml": t[2]})


def words_of(num: int) -> str:
    t = next(x for x in TOP15 if x[0] == num)
    return f"{t[3]} [{t[1]} · {t[2]}]"


# ----------------------------------------------------------------------------------------------
# Ступень A: кандидаты по парам
# ----------------------------------------------------------------------------------------------
def collect(nums: List[int]) -> Tuple[Dict[int, Dict], Dict[int, Dict], Dict[int, List[Dict]]]:
    """Кандидаты узлов (все сигналы всех пар с их сделкой), лёгкие контексты пар (для пересимуляции) и эталонные сделки стенда."""
    gs.PRED_DIRS = [PRED]
    nodes = {n: node_of(n) for n in nums}
    rec: Dict[int, List[Tuple]] = {n: [] for n in nums}
    base: Dict[int, List[Dict]] = {n: [] for n in nums}
    light: Dict[int, Dict] = {}
    t0 = time.time()
    for pk, pair in enumerate(gs.PAIRS_ALL):
        try:
            ctx = gs.build_ctx(pair, "2h", YEARS)
        except RuntimeError as e:
            print(f"  ⛔ {e}")
            continue
        ctx["out_dir"] = gs.OUT_DIR
        bpt = gs.mc.TF_HOURS[ctx["tf"]]
        h0 = int((ctx["dates"][0] - EPOCH) / pd.Timedelta(hours=1))
        sim_cache: Dict = {}
        ind_keep = None
        n_sig = 0
        for n in nums:
            nd = nodes[n]
            for tr in gs.run_node_pair(ctx, nd, n, sim_cache=sim_cache):
                base[n].append({"pair": pk, "i": tr["i"], "side": tr["side"], "jx": tr["jx"] + h0, "pnl": tr["pnl"], "reason": tr["reason"]})
            ind_df = gs.indicators_for(ctx, nd)
            idx, side = gs.signals_for(ctx, nd, ind_df)
            ind = sim_cache["_ind"][gs.sim_key(nd)]
            if ind_keep is None:
                ind_keep = {k: v for k, v in ind.items() if k != "_df"}
                ind_keep["_df"] = None
            n_sig += len(idx)
            dates = ctx["dates"]
            for t in range(len(idx)):
                i, s = int(idx[t]), int(side[t])
                trc: List = []
                tr = gs.simulate(ctx, nd, ind, i, s, trace=trc)
                ent = dates[i + 1] if i + 1 < len(dates) else dates[i]
                if tr is None:
                    rec[n].append((pk, i, s, h0 + (i + 1) * bpt, -1, -1, 0.0, False, (), ent.dayofweek, ent.hour, False))
                    continue
                adds = tuple(h0 + e[1] for e in trc if e[0] == "add")
                rec[n].append((pk, i, s, h0 + tr["j0"], h0 + tr["jx"], tr["jx"] // bpt, tr["pnl"], tr["reason"] == "stop", adds,
                               ent.dayofweek, ent.hour, True))
        light[pk] = {"pair": pair, "tf": ctx["tf"], "h0": h0, "o_tf": ctx["o_tf"], "c_tf": ctx["c_tf"], "o1": ctx["o1"], "h1": ctx["h1"], "l1": ctx["l1"],
                     "cumf": ctx["cumf"], "dates": ctx["dates"], "ind": ind_keep}
        print(f"  {pair}: сигналов {n_sig} ({time.time() - t0:.0f} с)", flush=True)
        del ctx, sim_cache
    cands: Dict[int, Dict] = {}
    for n in nums:
        r = rec[n]
        order = sorted(range(len(r)), key=lambda k: (r[k][3], r[k][0]))
        r = [r[k] for k in order]
        cols = list(zip(*r)) if r else [[]] * 12
        c = {"P": np.array(cols[0], dtype=np.int32), "I": np.array(cols[1], dtype=np.int64), "S": np.array(cols[2], dtype=np.int8),
             "T0": np.array(cols[3], dtype=np.int64), "TX": np.array(cols[4], dtype=np.int64), "JXTF": np.array(cols[5], dtype=np.int64),
             "PNL": np.array(cols[6], dtype=float), "STOP": np.array(cols[7], dtype=bool), "ADDS": list(cols[8]), "DOW": np.array(cols[9], dtype=np.int8),
             "HOUR": np.array(cols[10], dtype=np.int8), "OK": np.array(cols[11], dtype=bool)}
        c["FREE"] = c["TX"] + c["STOP"].astype(np.int64)
        cands[n] = c
        print(f"№ {n}: кандидатов {len(r)}, со сделкой {int(c['OK'].sum())}; эталон стенда {len(base[n])} сделок", flush=True)
    return cands, light, base


# ----------------------------------------------------------------------------------------------
# Ступень B: портфельная цепочка
# ----------------------------------------------------------------------------------------------
def pause_on(ev: List[Tuple[int, int]], t: int, p_len: int) -> bool:
    """Пауза в момент t: есть стоп-событие te ≤ t, te > t − P, и в (te − 24 ч, te] стопы у ≥ 2 разных пар (события по возрастанию te)."""
    k = len(ev) - 1
    while k >= 0 and ev[k][0] > t:
        k -= 1
    while k >= 0 and ev[k][0] > t - p_len:
        te = ev[k][0]
        pairs = set()
        m = k
        while m >= 0 and ev[m][0] > te - PAUSE_WIN:
            pairs.add(ev[m][1])
            m -= 1
        if len(pairs) >= PAUSE_NEED:
            return True
        k -= 1
    return False


def in_windows(w_starts: np.ndarray, w_ends: np.ndarray, t: int) -> bool:
    k = int(np.searchsorted(w_starts, t, side="right")) - 1
    return k >= 0 and t < w_ends[k]


def merge_windows(ws: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    out: List[List[int]] = []
    for a, b in sorted(ws):
        if out and a <= out[-1][1]:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def chain(c: Dict, limit: int = 0, pause_h: int = 0, veto: Optional[np.ndarray] = None, skip_p: float = 0.0,
          rng: Optional[np.random.Generator] = None, windows: Optional[List[Tuple[int, int]]] = None) -> Dict:
    """Портфельная цепочка: принятые кандидаты, попыток / пропусков, стоп-события (te, пара)."""
    n_pairs = int(c["P"].max()) + 1 if len(c["P"]) else 0
    last_exit = np.full(max(n_pairs, 1), -1, dtype=np.int64)
    heap: List[Tuple[int, int]] = []
    ev: List[Tuple[int, int]] = []
    acc: List[int] = []
    attempts = skipped = 0
    P, I, T0, JXTF, OK, FREE, STOP = c["P"], c["I"], c["T0"], c["JXTF"], c["OK"], c["FREE"], c["STOP"]
    if windows:
        ws = np.array([w[0] for w in windows], dtype=np.int64)
        we = np.array([w[1] for w in windows], dtype=np.int64)
    rnd = rng.random(len(P)) if (skip_p > 0 and rng is not None) else None
    for k in range(len(P)):
        t = int(T0[k])
        while heap and heap[0][0] <= t:
            ft, kk = heapq.heappop(heap)
            if STOP[kk]:
                ev.append((ft, int(P[kk])))
        p = P[k]
        if I[k] <= last_exit[p] or not OK[k]:
            continue
        if veto is not None and veto[k]:
            continue
        attempts += 1
        if (limit and len(heap) >= limit) or (pause_h and pause_on(ev, t, pause_h)) or (windows and in_windows(ws, we, t)) \
                or (rnd is not None and rnd[k] < skip_p):
            skipped += 1
            continue
        acc.append(k)
        last_exit[p] = JXTF[k]
        heapq.heappush(heap, (int(FREE[k]), k))
    while heap:
        ft, kk = heapq.heappop(heap)
        if STOP[kk]:
            ev.append((ft, int(P[kk])))
    return {"acc": np.array(acc, dtype=np.int64), "attempts": attempts, "skipped": skipped, "ev": ev}


def pause_windows(ev: List[Tuple[int, int]], p_len: int) -> List[Tuple[int, int]]:
    """Окна паузы по стоп-событиям: [te, te + P) для событий, у которых в (te − 24 ч, te] стопы у ≥ 2 пар; слияние."""
    ws = []
    for k, (te, _) in enumerate(ev):
        pairs = set()
        m = k
        while m >= 0 and ev[m][0] > te - PAUSE_WIN:
            pairs.add(ev[m][1])
            m -= 1
        m = k + 1                                                     # события в тот же момент te
        while m < len(ev) and ev[m][0] == te:
            pairs.add(ev[m][1])
            m += 1
        if len(pairs) >= PAUSE_NEED:
            ws.append((te, te + p_len))
    return merge_windows(ws)


def resim_adds(c: Dict, acc: np.ndarray, windows: List[Tuple[int, int]], nd: Dict, light: Dict[int, Dict]) -> Dict[int, Tuple[float, Tuple]]:
    """Пересимуляция принятых сделок, у которых есть докупки внутри окон паузы: докупки запрещены на 1h-барах окон пары."""
    out: Dict[int, Tuple[float, Tuple]] = {}
    if not windows:
        return out
    ws = np.array([w[0] for w in windows], dtype=np.int64)
    we = np.array([w[1] for w in windows], dtype=np.int64)
    masks: Dict[int, np.ndarray] = {}
    for k in acc:
        adds = c["ADDS"][k]
        if not adds or not any(in_windows(ws, we, a) for a in adds):
            continue
        p = int(c["P"][k])
        L = light[p]
        if p not in masks:
            m = np.zeros(len(L["o1"]), dtype=bool)
            for a, b in windows:
                lo, hi = max(a - L["h0"], 0), min(b - L["h0"], len(m))
                if hi > lo:
                    m[lo:hi] = True
            masks[p] = m
        trc: List = []
        tr = gs.simulate(L, nd, L["ind"], int(c["I"][k]), int(c["S"][k]), trace=trc, add_block=masks[p])
        out[int(k)] = (float(tr["pnl"]), tuple(L["h0"] + e[1] for e in trc if e[0] == "add"))
    return out


def metrics(c: Dict, acc: np.ndarray, over: Optional[Dict[int, Tuple[float, Tuple]]] = None) -> Dict:
    """Метрики набора принятых сделок (с заменой P&L / ног пересимулированных)."""
    over = over or {}
    pnl = c["PNL"][acc].copy()
    adds = [c["ADDS"][k] for k in acc]
    for j, k in enumerate(acc):
        if int(k) in over:
            pnl[j], adds[j] = over[int(k)]
    tx = c["TX"][acc]
    close_dt = EPOCH + pd.to_timedelta(tx, unit="h")
    yr = close_dt.year.values
    r: Dict = {}
    pfs = []
    for y in IS_YEARS:
        x = pnl[yr == y]
        g, l_ = x[x > 0].sum(), -x[x < 0].sum()
        r[f"PF{y}"] = float(g / l_) if l_ > 0 else float("inf")
        r[f"S{y}"] = float(x.sum())
        pfs.append(r[f"PF{y}"])
    isel = np.isin(yr, IS_YEARS)
    r["S_IS"] = float(pnl[isel].sum())
    r["N_yr"] = float(isel.sum()) / len(IS_YEARS)
    r["PFmin"] = float(min(pfs))
    day = (tx // 24).astype(np.int64)
    d0, d1 = int((pd.Timestamp("2022-01-01", tz="UTC") - EPOCH).days), H_IS1 // 24
    dly = np.bincount(day[isel] - d0, weights=pnl[isel], minlength=d1 - d0)[: d1 - d0] if isel.any() else np.zeros(1)
    cum = np.cumsum(dly)
    r["DD"] = float((np.maximum.accumulate(np.maximum(cum, 0.0)) - cum).max()) if len(cum) else 0.0
    r["SDD"] = r["S_IS"] / r["DD"] if r["DD"] > 0 else float("inf")
    r["S2026"] = float(pnl[yr == 2026].sum())
    r["N2026"] = int((yr == 2026).sum())
    # пик позиций и маржи IS: ноги × 100 (размер ноги стенда — STAKE, сайзинг off, равные ноги)
    t0, fr = c["T0"][acc], c["FREE"][acc]
    nl = np.array([1 + len(a) for a in adds], dtype=np.int64)
    ev_t = np.concatenate([t0, fr, np.array([h for a in adds for h in a], dtype=np.int64), fr])
    ev_p = np.concatenate([np.ones(len(acc)), -np.ones(len(acc)), np.zeros(sum(len(a) for a in adds)), np.zeros(len(acc))])
    ev_m = np.concatenate([np.full(len(acc), gs.STAKE), np.zeros(len(acc)), np.full(sum(len(a) for a in adds), gs.STAKE), -gs.STAKE * nl])
    o = np.lexsort((ev_p + (ev_m < 0) * -2, ev_t))                     # в один момент: сначала освобождения
    pos, mrg = np.cumsum(ev_p[o]), np.cumsum(ev_m[o])
    sel = ev_t[o] < H_IS1
    r["pos_pk"] = int(pos[sel].max()) if sel.any() else 0
    r["mrg_pk"] = float(mrg[sel].max()) if sel.any() else 0.0
    r["K"] = r["mrg_pk"] + 2.0 * r["DD"]
    r["roc"] = 100.0 * r["S_IS"] / len(IS_YEARS) / r["K"] if r["K"] > 0 else float("nan")
    r["N"] = len(acc)
    return r


def random_windows(windows: List[Tuple[int, int]], rng: np.random.Generator) -> List[Tuple[int, int]]:
    """Плацебо П3: то же число окон тех же длин; начало — случайный момент того же года (2026 — до конца данных)."""
    out = []
    for a, b in windows:
        y = (EPOCH + pd.Timedelta(hours=int(a))).year
        lo = int((pd.Timestamp(f"{y}-01-01", tz="UTC") - EPOCH) / pd.Timedelta(hours=1))
        hi = min(int((pd.Timestamp(f"{y + 1}-01-01", tz="UTC") - EPOCH) / pd.Timedelta(hours=1)), H_END) - (b - a)
        s = int(rng.integers(lo, max(hi, lo + 1)))
        out.append((s, s + (b - a)))
    return merge_windows(out)


# ----------------------------------------------------------------------------------------------
# Сборка
# ----------------------------------------------------------------------------------------------
def regress(c: Dict, base: List[Dict], n: int) -> bool:
    ch = chain(c)
    a = sorted((int(c["P"][k]), int(c["I"][k]), int(c["S"][k]), int(c["TX"][k]), round(float(c["PNL"][k]), 9), bool(c["STOP"][k])) for k in ch["acc"])
    b = sorted((t["pair"], int(t["i"]), int(t["side"]), int(t["jx"]), round(float(t["pnl"]), 9), t["reason"] == "stop") for t in base)
    ok = a == b
    print(f"  регрессия № {n}: портфельная цепочка без осей {len(a)} сделок, стенд {len(b)} → {'REG_OK' if ok else 'REG_FAIL'}", flush=True)
    return ok


def sim_regress(c: Dict, light: Dict[int, Dict], nd: Dict, n: int, k_max: int = 150) -> bool:
    ok = True
    ks = [k for k in range(len(c["P"])) if c["OK"][k] and c["ADDS"][k]][:k_max]
    for k in ks:
        L = light[int(c["P"][k])]
        a = gs.simulate(L, nd, L["ind"], int(c["I"][k]), int(c["S"][k]))
        b = gs.simulate(L, nd, L["ind"], int(c["I"][k]), int(c["S"][k]), add_block=np.zeros(len(L["o1"]), dtype=bool))
        ok &= a == b and abs(a["pnl"] - float(c["PNL"][k])) < 1e-9
    print(f"  маска докупок из нулей № {n}: {len(ks)} сделок → {'SIM_REG_OK' if ok else 'SIM_REG_FAIL'}", flush=True)
    return ok


def fmt(x: float, nd: int = 2) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def decompose(c: Dict, acc0: np.ndarray, acc: np.ndarray, over: Optional[Dict] = None) -> Dict:
    """Разложение варианта против опорного (IS по году закрытия): отсеянные сделки опорного и новые (перецепление) — N, Σ, средняя."""
    over = over or {}
    yr = (EPOCH + pd.to_timedelta(c["TX"], unit="h")).year.values
    s0, s1 = set(int(k) for k in acc0), set(int(k) for k in acc)
    def agg(ks: List[int], use_over: bool) -> Tuple[int, float]:
        ks = [k for k in ks if yr[k] in IS_YEARS]
        v = [over[k][0] if (use_over and k in over) else float(c["PNL"][k]) for k in ks]
        return len(v), float(sum(v))
    n_b, s_b = agg(sorted(s0), False)
    n_v, s_v = agg(sorted(s0 - s1), False)
    n_n, s_n = agg(sorted(s1 - s0), True)
    return {"base_mean": s_b / n_b if n_b else float("nan"), "veto_N": n_v, "veto_S": s_v, "veto_mean": s_v / n_v if n_v else float("nan"),
            "new_N": n_n, "new_S": s_n}


def row_md(num: int, var: str, m: Dict, base: Optional[Dict], pl: Optional[np.ndarray], skip_share: Optional[float],
           dec: Optional[Dict] = None, pl_roc: Optional[np.ndarray] = None) -> Tuple[str, Dict]:
    p95 = float(np.quantile(pl, 0.95)) if pl is not None and len(pl) else float("nan")
    pct = float(100.0 * (pl < m["SDD"]).mean()) if pl is not None and len(pl) else float("nan")
    roc50 = float(np.median(pl_roc)) if pl_roc is not None and len(pl_roc) else float("nan")
    better = None
    if base is not None and pl is not None and len(pl):
        better = bool(m["roc"] > base["roc"] and m["SDD"] >= base["SDD"] and m["SDD"] > p95)
    verdict = "опорный" if base is None else ("✓ улучшает" if better else ("не лучше случайного" if (m["SDD"] <= p95) else "✗"))
    d = (f"{dec['veto_N']} / {dec['veto_S']:+.0f} / {fmt(dec['veto_mean'], 1)} (ср. базы {fmt(dec['base_mean'], 1)}) | {dec['new_N']} / {dec['new_S']:+.0f}"
         if dec else "— | —")
    s = (f"| {num} | {var} | {m['N_yr']:.0f} | {m['S_IS']:+.0f} | {' / '.join(fmt(m[f'PF{y}']) for y in IS_YEARS)} | {fmt(m['PFmin'])} | {m['DD']:.0f} | {fmt(m['SDD'], 1)} | "
         f"{m['pos_pk']} / {m['mrg_pk']:.0f} | {m['K']:.0f} | {fmt(m['roc'], 1)} | {m['S2026']:+.0f} ({m['N2026']}) | "
         f"{'—' if skip_share is None else f'{100 * skip_share:.1f} %'} | {fmt(p95, 1)} | {fmt(pct, 0)} | {fmt(roc50, 1)} | {d} | {verdict} |")
    return s, {"num": num, "var": var, **m, "pl_p95": p95, "pl_pct": pct, "pl_roc50": roc50, "skip_share": skip_share, "better": better, **(dec or {})}


HDR = ["| № | вариант | сд./год | Σ IS | PF 22 / 23 / 24 / 25 | PF мин | maxDD | Σ / DD | пик поз. / маржи | K | доход %/год | 2026 (N) | пропущено попыток | p95 Σ/DD плацебо | "
       "перц. | доход плацебо p50 | отсеяно опорных IS: N / Σ / ср. | новые IS: N / Σ | итог |",
       "|---|---|---:|---:|---|---:|---:|---:|---|---:|---:|---|---:|---:|---:|---:|---|---|---|"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--p23", nargs="*", type=int, default=[])
    ap.add_argument("--p5", nargs="*", type=int, default=[])
    ap.add_argument("--draws", type=int, default=200)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--export", nargs="*", default=[], help="варианты для выгрузки сделок (сверка с freqtrade): base L10 … P48a")
    a = ap.parse_args()
    out = os.path.join(gs.OUT_DIR, "m3", a.tag)
    os.makedirs(out, exist_ok=True)
    nums = sorted(set(a.p23) | set(a.p5))
    print(f"m3 портфельная ось: узлы {nums}, slip {gs.SLIP}, розыгрышей {a.draws}", flush=True)
    t0 = time.time()
    cands, light, base = collect(nums)
    print(f"ступень A за {time.time() - t0:.0f} с", flush=True)
    ok_all = True
    for n in nums:
        ok_all &= regress(cands[n], base[n], n)
        ok_all &= sim_regress(cands[n], light, node_of(n), n)
    print("REG_OK" if ok_all else "REG_FAIL", flush=True)
    rows: List[Dict] = []
    L23 = list(HDR)
    exports: Dict[str, pd.DataFrame] = {}

    def keep(n: int, var: str, c: Dict, acc: np.ndarray, over: Optional[Dict] = None) -> None:
        if var not in a.export:
            return
        over = over or {}
        pnl = np.array([over.get(int(k), (float(c["PNL"][k]), None))[0] for k in acc])
        exports.setdefault(var, [])
        exports[var].append(pd.DataFrame({"node": n, "pair": [gs.PAIRS_ALL[int(p)] for p in c["P"][acc]], "side": c["S"][acc],
                                          "open": EPOCH + pd.to_timedelta(c["T0"][acc], unit="h"), "close_h": EPOCH + pd.to_timedelta(c["TX"][acc], unit="h"),
                                          "pnl": pnl, "stop": c["STOP"][acc]}))

    for n in a.p23:
        c = cands[n]
        nd = node_of(n)
        ch0 = chain(c)
        m0 = metrics(c, ch0["acc"])
        s, r = row_md(n, "опорный (оси выкл)", m0, None, None, None)
        L23.append(s)
        rows.append({**r, "words": words_of(n)})
        keep(n, "base", c, ch0["acc"])
        for var, lim in P2_VARIANTS:
            ch = chain(c, limit=lim)
            m = metrics(c, ch["acc"])
            q = ch["skipped"] / ch["attempts"] if ch["attempts"] else 0.0
            pm = [metrics(c, chain(c, skip_p=q, rng=np.random.default_rng(a.seed + 7919 * d + n))["acc"]) for d in range(a.draws)]
            pl, plr = np.array([x["SDD"] for x in pm]), np.array([x["roc"] for x in pm])
            s, r = row_md(n, f"П2 лимит {lim}", m, m0, pl, q, decompose(c, ch0["acc"], ch["acc"]), plr)
            L23.append(s)
            rows.append({**r, "words": words_of(n)})
            keep(n, var, c, ch["acc"])
            print(f"  № {n} {var}: Σ {m['S_IS']:+.0f} DD {m['DD']:.0f} roc {m['roc']:.1f} пропущено {100 * q:.1f} % ({time.time() - t0:.0f} с)", flush=True)
        for var, ph, adds in P3_VARIANTS:
            ch = chain(c, pause_h=ph)
            wins = pause_windows(ch["ev"], ph)
            over = resim_adds(c, ch["acc"], wins, nd, light) if adds else {}
            m = metrics(c, ch["acc"], over)
            q = ch["skipped"] / ch["attempts"] if ch["attempts"] else 0.0
            pl, plr = [], []
            for d in range(a.draws):
                rw = random_windows(wins, np.random.default_rng(a.seed + 104729 * d + n))
                chp = chain(c, windows=rw)
                mp_ = metrics(c, chp["acc"], resim_adds(c, chp["acc"], rw, nd, light) if adds else None)
                pl.append(mp_["SDD"])
                plr.append(mp_["roc"])
            hours = sum(b - x for x, b in wins)
            s, r = row_md(n, f"П3 пауза {ph} ч, {'входы + докупки' if adds else 'входы'} ({len(wins)} окон, {hours} ч)", m, m0, np.array(pl), q,
                          decompose(c, ch0["acc"], ch["acc"], over), np.array(plr))
            L23.append(s)
            rows.append({**r, "words": words_of(n), "windows": len(wins), "pause_hours": hours, "resim": len(over)})
            keep(n, var, c, ch["acc"], over)
            print(f"  № {n} {var}: окон {len(wins)} ({hours} ч), Σ {m['S_IS']:+.0f} DD {m['DD']:.0f} roc {m['roc']:.1f} пересим. {len(over)} ({time.time() - t0:.0f} с)", flush=True)
    L5 = list(HDR)
    for n in a.p5:
        c = cands[n]
        ch0 = chain(c)
        m0 = metrics(c, ch0["acc"])
        s, r = row_md(n, "опорный", m0, None, None, None)
        L5.append(s)
        rows.append({**r, "words": words_of(n), "axis": "p5"})
        for var in P5_VARIANTS:
            veto = (c["DOW"] == 6) if var == "sun" else ((c["HOUR"] == 0) if var == "h00" else ((c["DOW"] == 6) | (c["HOUR"] == 0)))
            ch = chain(c, veto=veto)
            m = metrics(c, ch["acc"])
            share = float(veto.mean()) if len(veto) else 0.0
            pl, plr = [], []
            for d in range(a.draws):
                rng = np.random.default_rng(a.seed + 15485863 * d + n)
                mp_ = metrics(c, chain(c, veto=rng.random(len(veto)) < share)["acc"])
                pl.append(mp_["SDD"])
                plr.append(mp_["roc"])
            s, r = row_md(n, {"sun": "П5 вето воскресенья", "h00": "П5 вето 00 UTC", "both": "П5 вето воскресенья и 00 UTC"}[var], m, m0, np.array(pl), share,
                          decompose(c, ch0["acc"], ch["acc"]), np.array(plr))
            L5.append(s)
            rows.append({**r, "words": words_of(n), "axis": "p5"})
            print(f"  № {n} {var}: Σ {m['S_IS']:+.0f} DD {m['DD']:.0f} roc {m['roc']:.1f} доля сигналов {100 * share:.1f} % ({time.time() - t0:.0f} с)", flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(out, "pf_axis.csv"), index=False)
    head = [f"# Grid m3 — портфельная ось стенда (тег {a.tag}; slip {gs.SLIP}; 36 пар, 2022–2026; IS 2022–2025; плацебо {a.draws} розыгрышей)", "",
            "«Пропущено попыток» — доля попыток входа, пропущенных правилом (П5 — доля сигналов под вето). Узлы:"]
    head += [f"- № {n}: {words_of(n)}" for n in nums]
    if a.p23:
        open(os.path.join(out, "pf_axis.md"), "w").write("\n".join(head + ["", "## П2 / П3", ""] + L23) + "\n")
    if a.p5:
        open(os.path.join(out, "p5.md"), "w").write("\n".join(head + ["", "## П5", ""] + L5) + "\n")
    for var, parts in exports.items():
        pd.concat(parts, ignore_index=True).to_feather(os.path.join(out, f"trades_{var}.feather"))
    print("\n".join(L23 if a.p23 else []))
    print("\n".join(L5 if a.p5 else []))
    print(f"готово за {time.time() - t0:.0f} с → {out}")


if __name__ == "__main__":
    main()
