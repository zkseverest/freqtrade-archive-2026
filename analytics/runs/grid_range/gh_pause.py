"""
Grid 1h / 4h, часть 1, блок P (бриф §2.7, v1.2): правило-пауза после стопов без ML — симулятор цепочки носителя с паузой новых входов всех пар.

Шаг 1 (по парам, функции стенда `grid_stand_tf`): все сигналы носителя и сделка каждого сигнала (`simulate`; сделка сигнала от цепочки не зависит — кэш стенда);
  регрессия R1: цепочка без паузы = `run_node_pair` стенда (N и Σ по каждой паре).
Шаг 2 (портфель 36 пар): проход по моментам решения d (закрытие бара сигнала) по времени; пара свободна (бар сигнала > бара выхода прошлой сделки) и паузы нет → вход.
  Пауза: за (d − W, d] известно ≥ K стопов — разных пар (pr, опора h·11) или сделок (tr). Момент «известно»: s — close + 1 ч (close = open + dur_h — НАЧАЛО часа выхода,
  выход известен после закрытия этого часа); h — close (как `gh_market` h·11: заглядывание до 1 ч, только для повтора h·11).
  Источник стопов: sh — «тень», сделки носителя без паузы; own — только принятые сделки (зависит от пути; в freqtrade — StoplossGuard).
  Длительность: win — пока в окне ≥ K; fix<L> — L часов от срабатывания (момент, когда известный стоп довёл счёт окна до K).
  dp — только бары do_predict = 1 дампа --pred-dir (повтор h·11: гейт стенда считался на популяции дампа).
Плацебо (P3, --placebo вариант:N): skip — случайный пропуск свободных входов с долей варианта по году; moments — интервалы паузы варианта той же длины
  в случайные моменты того же года. По розыгрышу: PF по годам IS, Σ IS, maxDD IS (дневной P&L по дню выхода, как gt_report).
Выход (out/<tag>/): trades.feather / summary.csv / pairs.csv / nodes.csv — формат стенда (→ gh_report.py), nodes_<tag>_tags.json, pause_stats.csv, placebo_p.csv,
  regression.txt. Варианты — пресеты --variants: none, replica (h·11 + строгий момент), opora, own, grid (K {2,3,4} × W {12,24,48} для sh и own), dur (fix 12 / 24),
  trades (≥ K сделок).
    python analytics/runs/grid_range/gh_pause.py --tf 1h --nodes h_4s1 --node 0 --tag h_14_p1 --variants none,replica,grid,dur,trades \
        --pred-dir analytics/runs/grid_range/pred_h/h_1h_s42 --h11 h_11_1h_k6t --placebo sh:pr:K3:W24:win:s:200 own:pr:K3:W24:win:s:200 --workers 4
"""
from __future__ import annotations

import os

os.environ.setdefault("GRID_M5_COLS", "1")                      # колонки re / legs_h — пик маржи (как run_stand.sh)
if "--slip0" in os.sys.argv:                                     # сверка с freqtrade (P6): стенд без проскальзывания, как h_5r1 (читается стендом при импорте)
    os.environ["GRID_SLIP"] = "0"

import argparse  # noqa: E402
import heapq  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from collections import Counter, deque  # noqa: E402
from multiprocessing import get_context  # noqa: E402
from typing import Dict, List, Optional, Tuple  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, "/home/dev/trade")
try:                                                              # локально — grid_stand_tf.py; на ВПС2 копия TF лежит как grid_stand.py (тот же md5)
    from analytics.runs.grid_range import grid_stand_tf as gs  # noqa: E402
except ImportError:
    from analytics.runs.grid_range import grid_stand as gs  # noqa: E402
if not hasattr(gs, "resample_tf"):
    raise SystemExit("gh_pause: стенд без TF-ядра (нужна копия grid_stand_tf)")

BASE = "/home/dev/trade/analytics/runs/grid_range"
H_NS = 3600 * 10 ** 9
IS_YEARS = [2022, 2023, 2024, 2025]
T0, T1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-01-01", tz="UTC")
COLS = ["node", "pair", "side", "year", "open", "i", "jx", "pnl", "reason", "n_adds", "n_takes", "max_legs",
        "entries", "dur_h", "stake_max", "p0", "stop", "exit_px", "move_pct", "atr_pct", "re", "legs_h"]
SRC_WORD = {"sh": "тень (все сделки носителя)", "own": "свои (принятые сделки)", "rep": "повтор h·11"}
FT_FIX: List[int] = [12, 24]                                     # длительности блока пресета ft (--fix)


# ----------------------------------------------------------------------------------------------
# Шаг 1: сделки всех сигналов пары
# ----------------------------------------------------------------------------------------------
def cand_pair(args: Tuple) -> Dict:
    pair, tf, years, nd, data_dir, pred_dirs, out_dir = args
    gs.PRED_DIRS = list(pred_dirs)
    try:
        ctx = gs.build_ctx(pair, tf, years, data_dir)
    except RuntimeError as e:
        return {"pair": pair, "error": str(e)}
    ctx["out_dir"] = out_dir
    sim_cache: Dict = {}
    base = gs.run_node_pair(ctx, nd, 0, sim_cache=sim_cache)          # цепочка стенда (регрессия R1) + таблица индикаторов в кэше
    skey = gs.sim_key(nd)
    ind = sim_cache["_ind"][skey]
    cache = sim_cache.setdefault(skey, {})
    ind_df = gs.indicators_for(ctx, nd)
    idx, side = gs.signals_for(ctx, nd, ind_df)
    bpt = gs.mc.TF_HOURS[tf]
    n_tf = len(ctx["c_tf"])
    dpred = ctx.get("do_predict")
    rows: List[Dict] = []
    for i, s in zip(idx, side):
        i, s = int(i), int(s)
        if i + 1 >= n_tf:
            continue
        ck = (i, s)
        if ck not in cache:
            cache[ck] = gs.simulate(ctx, nd, ind, i, s)
        tr0 = cache[ck]
        if tr0 is None:
            continue
        tr = dict(tr0)
        tr["pair"] = pair
        tr["year"] = int(ctx["dates"][min(tr["jx"] // bpt, len(ctx["dates"]) - 1)].year)
        tr["open"] = ctx["dates"][i + 1]
        tr["re"] = 0
        tr["dec_ns"] = int((ctx["dates"][i] + pd.Timedelta(hours=bpt)).value)
        tr["exit_bar"] = int(tr["jx"] // bpt)
        tr["dp"] = bool(dpred[i] == 1.0) if dpred is not None else True
        tr.setdefault("legs_h", "")
        rows.append(tr)
    return {"pair": pair, "cand": pd.DataFrame(rows), "base_n": len(base), "base_sum": float(sum(t["pnl"] for t in base)),
            "base_keys": [(int(t["i"]), int(t["side"])) for t in base]}


# ----------------------------------------------------------------------------------------------
# Шаг 2: портфельный проход
# ----------------------------------------------------------------------------------------------
class Cand:
    """Массивы кандидатов в порядке (момент решения, пара, бар)."""

    def __init__(self, C: pd.DataFrame, pairs: List[str], stop_neg: bool = False):
        C = C.sort_values(["dec_ns", "pidx", "i"], kind="stable").reset_index(drop=True)
        self.df = C
        self.n = len(C)
        self.npairs = len(pairs)
        self.dec = C["dec_ns"].to_numpy(np.int64)
        self.pidx = C["pidx"].to_numpy(np.int64)
        self.i = C["i"].to_numpy(np.int64)
        self.exit_bar = C["exit_bar"].to_numpy(np.int64)
        self.close = (C["open"].astype("datetime64[ns, UTC]").astype("int64").to_numpy(np.int64) + C["dur_h"].to_numpy(np.int64) * H_NS)
        self.pnl = C["pnl"].to_numpy(float)
        # стоп для счёта паузы; stop_neg — только убыточные (как StoplossGuard freqtrade: close_profit < required_profit = 0)
        self.stop = ((C["reason"] == "stop") & ((C["pnl"] < 0) if stop_neg else True)).to_numpy(bool)
        self.year = C["year"].to_numpy(np.int64)
        self.dyear = pd.to_datetime(C["dec_ns"], utc=True).dt.year.to_numpy(np.int64)
        self.dp = C["dp"].to_numpy(bool)
        cd = ((self.close - T0.value) // (86400 * 10 ** 9)).astype(np.int64)
        self.close_day = cd


def chain(c: Cand, blocked: Optional[np.ndarray] = None, skip_u: Optional[np.ndarray] = None, skip_p: Optional[np.ndarray] = None,
          dp_only: bool = False) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Цепочка без зависимости от пути: blocked — маска запрета входа (пауза по тени / плацебо моментов); skip_u < skip_p — случайный пропуск свободного входа.
    Возврат: принятые индексы, маска «свободен» (пара свободна в момент сигнала), маска «заблокирован» (свободен, но запрещён)."""
    last = np.full(c.npairs, -1, dtype=np.int64)
    acc = np.zeros(c.n, dtype=bool)
    free = np.zeros(c.n, dtype=bool)
    blk = np.zeros(c.n, dtype=bool)
    pidx, ib, eb = c.pidx, c.i, c.exit_bar
    for t in range(c.n):
        if dp_only and not c.dp[t]:
            continue
        p = pidx[t]
        if ib[t] <= last[p]:
            continue
        free[t] = True
        if (blocked is not None and blocked[t]) or (skip_u is not None and skip_u[t] < skip_p[t]):
            blk[t] = True
            continue
        acc[t] = True
        last[p] = eb[t]
    return np.flatnonzero(acc), free, blk


def known_of(c: Cand, rows: np.ndarray, known: str) -> np.ndarray:
    return c.close[rows] + (H_NS if known == "s" else 0)


def window_count(stop_known: np.ndarray, stop_pair: np.ndarray, d: np.ndarray, W_ns: int, cnt: str, npairs: int) -> np.ndarray:
    """Число известных стопов в (d − W, d]: разных пар (pr) или сделок (tr)."""
    if cnt == "tr":
        k = np.sort(stop_known)
        return np.searchsorted(k, d, side="right") - np.searchsorted(k, d - W_ns, side="right")
    out = np.zeros(len(d), dtype=np.int64)
    for p in np.unique(stop_pair):
        k = np.sort(stop_known[stop_pair == p])
        out += (np.searchsorted(k, d, side="right") - np.searchsorted(k, d - W_ns, side="right")) > 0
    return out


def triggers(stop_known: np.ndarray, stop_pair: np.ndarray, K: int, W_ns: int, cnt: str, npairs: int) -> np.ndarray:
    """Моменты срабатывания: известный стоп, после которого счёт окна ≥ K."""
    k = np.sort(stop_known)
    if not len(k):
        return k
    cnt_at = window_count(stop_known, stop_pair, k, W_ns, cnt, npairs)
    return k[cnt_at >= K]


def blocked_from(trig_or_none, c: Cand, stop_known: np.ndarray, stop_pair: np.ndarray, K: int, W_ns: int, cnt: str, dur: str) -> np.ndarray:
    d = c.dec
    if dur == "win":
        return window_count(stop_known, stop_pair, d, W_ns, cnt, c.npairs) >= K
    L = int(dur[3:]) * H_NS
    trg = triggers(stop_known, stop_pair, K, W_ns, cnt, c.npairs)
    if not len(trg):
        return np.zeros(c.n, dtype=bool)
    j = np.searchsorted(trg, d, side="right") - 1
    ok = j >= 0
    out = np.zeros(c.n, dtype=bool)
    out[ok] = d[ok] < trg[j[ok]] + L
    return out


def chain_own(c: Cand, K: int, W_ns: int, cnt: str, dur: str, known: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray, List[int]]:
    """Цепочка с паузой по стопам ПРИНЯТЫХ сделок (зависит от пути). Возврат: принятые, свободные, заблокированные, моменты срабатываний (fix)."""
    last = np.full(c.npairs, -1, dtype=np.int64)
    acc = np.zeros(c.n, dtype=bool)
    free = np.zeros(c.n, dtype=bool)
    blk = np.zeros(c.n, dtype=bool)
    pend: List[Tuple[int, int]] = []                                  # (момент «известно», пара) стопов принятых сделок
    win: deque = deque()
    per_pair: Counter = Counter()
    L = int(dur[3:]) * H_NS if dur != "win" else 0
    pause_until = -1
    trig: List[int] = []
    shift = H_NS if known == "s" else 0

    def evict(now: int) -> None:
        while win and win[0][0] <= now - W_ns:
            _, p0 = win.popleft()
            per_pair[p0] -= 1
            if per_pair[p0] == 0:
                del per_pair[p0]

    def count() -> int:
        return len(per_pair) if cnt == "pr" else len(win)

    for t in range(c.n):
        d = int(c.dec[t])
        while pend and pend[0][0] <= d:
            k, p0 = heapq.heappop(pend)
            evict(k)
            win.append((k, p0))
            per_pair[p0] += 1
            if L and count() >= K:
                pause_until = max(pause_until, k + L)
                trig.append(k)
        evict(d)
        p = c.pidx[t]
        if c.i[t] <= last[p]:
            continue
        free[t] = True
        paused = (count() >= K) if not L else (d < pause_until)
        if paused:
            blk[t] = True
            continue
        acc[t] = True
        last[p] = c.exit_bar[t]
        if c.stop[t]:
            heapq.heappush(pend, (int(c.close[t]) + shift, int(p)))
    return np.flatnonzero(acc), free, blk, trig


def pause_intervals(stop_known: np.ndarray, stop_pair: np.ndarray, K: int, W_ns: int, cnt: str, dur: str, trig: Optional[np.ndarray] = None) -> np.ndarray:
    """Интервалы паузы [начало, конец) в нс (для плацебо моментов и часов паузы)."""
    if dur != "win":
        L = int(dur[3:]) * H_NS
        tg = np.sort(np.asarray(trig if trig is not None else triggers(stop_known, stop_pair, K, W_ns, cnt, 0), dtype=np.int64))
        iv = np.stack([tg, tg + L], axis=1) if len(tg) else np.zeros((0, 2), dtype=np.int64)
    else:
        if cnt == "tr":
            iv = np.stack([stop_known, stop_known + W_ns], axis=1)
            ev = [(a, 1) for a in iv[:, 0]] + [(b, -1) for b in iv[:, 1]]
        else:
            ev = []
            for p in np.unique(stop_pair):
                k = np.sort(stop_known[stop_pair == p])
                s0, e0 = None, None
                for x in k:                                            # объединение [k, k + W) по паре: пара «в окне»
                    if s0 is None:
                        s0, e0 = x, x + W_ns
                    elif x <= e0:
                        e0 = max(e0, x + W_ns)
                    else:
                        ev += [(s0, 1), (e0, -1)]
                        s0, e0 = x, x + W_ns
                if s0 is not None:
                    ev += [(s0, 1), (e0, -1)]
        ev.sort(key=lambda z: (z[0], z[1]))
        out, cur, st = [], 0, None
        for tt, dv in ev:
            cur += dv
            if cur >= K and st is None:
                st = tt
            elif cur < K and st is not None:
                if tt > st:
                    out.append((st, tt))
                st = None
        iv = np.array(out, dtype=np.int64).reshape(-1, 2)
    if not len(iv):
        return iv
    iv = iv[np.argsort(iv[:, 0])]
    merged = [list(iv[0])]
    for a, b in iv[1:]:
        if a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return np.array(merged, dtype=np.int64)


def in_intervals(iv: np.ndarray, d: np.ndarray) -> np.ndarray:
    if not len(iv):
        return np.zeros(len(d), dtype=bool)
    j = np.searchsorted(iv[:, 0], d, side="right") - 1
    ok = j >= 0
    out = np.zeros(len(d), dtype=bool)
    out[ok] = d[ok] < iv[j[ok], 1]
    return out


def stats_fast(c: Cand, rows: np.ndarray) -> Dict:
    """PF по годам IS, Σ IS, maxDD IS (дневной P&L по дню выхода, календарь 2022–2025)."""
    pnl, yr = c.pnl[rows], c.year[rows]
    out = {}
    for y in IS_YEARS:
        x = pnl[yr == y]
        g, l = x[x > 0].sum(), -x[x < 0].sum()
        out[y] = float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))
    sel = (yr >= 2022) & (yr <= 2025)
    days = (T1 - T0).days
    cd = c.close_day[rows][sel]
    ok = (cd >= 0) & (cd < days)
    daily = np.bincount(cd[ok], weights=pnl[sel][ok], minlength=days)
    cum = np.cumsum(daily)
    dd = float((np.maximum.accumulate(cum).clip(min=0) - cum).max()) if len(cum) else 0.0
    out["sum"] = float(pnl[sel].sum())
    out["dd"] = dd
    out["sdd"] = out["sum"] / dd if dd > 0 else float("inf")
    return out


# ----------------------------------------------------------------------------------------------
# Варианты
# ----------------------------------------------------------------------------------------------
def variant_list(names: List[str], has_dp: bool) -> List[Dict]:
    V: List[Dict] = []

    def add(src: str, cnt: str, K: int, W: int, dur: str, known: str, dp: bool = False) -> None:
        name = f"{src}:{cnt}:K{K}:W{W}:{dur}:{known}" + (":dp" if dp else "")
        if not any(v["name"] == name for v in V):
            V.append({"name": name, "src": src, "cnt": cnt, "K": K, "W": W, "dur": dur, "known": known, "dp": dp})

    for nm in names:
        if nm == "none":
            V.append({"name": "none", "src": "none"})
        elif nm == "replica" and has_dp:
            add("rep", "pr", 3, 24, "win", "h", True)                  # h·11 побайтно
            add("rep", "pr", 3, 24, "win", "s", True)                  # h·11 со строгим моментом стопа
            add("sh", "pr", 3, 24, "win", "h", False)                  # момент h·11, все бары
        elif nm == "opora":
            add("sh", "pr", 3, 24, "win", "s")
        elif nm == "own":
            add("own", "pr", 3, 24, "win", "s")
        elif nm == "grid":
            for src in ("sh", "own"):
                for K in (2, 3, 4):
                    for W in (12, 24, 48):
                        add(src, "pr", K, W, "win", "s")
        elif nm == "dur":
            for src in ("sh", "own"):
                for L in (12, 24):
                    add(src, "pr", 3, 24, f"fix{L}", "s")
        elif nm == "trades":
            for src in ("sh", "own"):
                add(src, "tr", 3, 24, "win", "s")
        elif nm == "ft":                                               # семантика freqtrade StoplossGuard: свои сделки со стопом, блок L ч от срабатывания
            for L in FT_FIX:
                add("own", "tr", 3, 24, f"fix{L}", "s")
    return V


def label_of(v: Dict, carrier: str) -> str:
    if v["src"] == "none":
        return f"{carrier} [none] — без паузы (носитель)"
    cw = "разных пар" if v["cnt"] == "pr" else "сделок"
    dw = "пока в окне" if v["dur"] == "win" else f"блок {v['dur'][3:]} ч"
    kw = "стоп известен после часа выхода" if v["known"] == "s" else "момент стопа как h·11 (начало часа выхода)"
    return (f"{carrier} [pause:{v['name']}] — пауза: {SRC_WORD[v['src']]}, ≥ {v['K']} {cw} со стопом за {v['W']} ч, {dw}; {kw}"
            + ("; популяция do_predict дампа" if v.get("dp") else ""))


def run_variant(c: Cand, v: Dict, shadow_rows: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Принятые, свободные, заблокированные, интервалы паузы."""
    if v["src"] == "none":
        acc, free, blk = chain(c)
        return acc, free, blk, np.zeros((0, 2), dtype=np.int64)
    W_ns = v["W"] * H_NS
    if v["src"] in ("sh", "rep"):
        st = shadow_rows[c.stop[shadow_rows]]
        sk, sp = known_of(c, st, v["known"]), c.pidx[st]
        blocked = blocked_from(None, c, sk, sp, v["K"], W_ns, v["cnt"], v["dur"])
        acc, free, blk = chain(c, blocked=blocked, dp_only=bool(v.get("dp")))
        iv = pause_intervals(sk, sp, v["K"], W_ns, v["cnt"], v["dur"])
        return acc, free, blk, iv
    acc, free, blk, trig = chain_own(c, v["K"], W_ns, v["cnt"], v["dur"], v["known"])
    st = acc[c.stop[acc]]
    iv = pause_intervals(known_of(c, st, v["known"]), c.pidx[st], v["K"], W_ns, v["cnt"], v["dur"], np.array(trig, dtype=np.int64))
    return acc, free, blk, iv


def placebo(c: Cand, v: Dict, acc: np.ndarray, free: np.ndarray, blk: np.ndarray, iv: np.ndarray, draws: int, seed: int) -> List[Dict]:
    """Плацебо skip и moments для варианта: строки (вид, розыгрыш, PF по годам, Σ, DD, Σ/DD)."""
    rows: List[Dict] = []
    share = {}
    for y in sorted(set(c.dyear.tolist())):
        f = free & (c.dyear == y)
        share[y] = float(blk[f].sum() / f.sum()) if f.sum() else 0.0
    p_arr = np.array([share.get(int(y), 0.0) for y in c.dyear])
    dp_only = bool(v.get("dp"))
    for dr in range(draws):
        rng = np.random.default_rng(seed + dr)
        a, _, _ = chain(c, skip_u=rng.random(c.n), skip_p=p_arr, dp_only=dp_only)
        s = stats_fast(c, a)
        rows.append({"kind": "skip", "draw": dr, **{f"PF{y}": s[y] for y in IS_YEARS}, "sum": s["sum"], "dd": s["dd"], "sdd": s["sdd"]})
    # моменты: интервалы паузы → случайный старт в том же году (длина сохраняется)
    if len(iv):
        starts = pd.to_datetime(iv[:, 0], utc=True)
        lens = iv[:, 1] - iv[:, 0]
        ys = starts.year.to_numpy()
        for dr in range(draws):
            rng = np.random.default_rng(seed + 10_000 + dr)
            new = np.empty_like(iv)
            for k in range(len(iv)):
                y0 = pd.Timestamp(f"{ys[k]}-01-01", tz="UTC").value
                y1 = pd.Timestamp(f"{ys[k] + 1}-01-01", tz="UTC").value
                hi = max(y0, y1 - int(lens[k]))
                st = int(rng.integers(y0, hi + 1))
                new[k] = (st, st + lens[k])
            new = new[np.argsort(new[:, 0])]
            mg = [list(new[0])]
            for a0, b0 in new[1:]:
                if a0 <= mg[-1][1]:
                    mg[-1][1] = max(mg[-1][1], b0)
                else:
                    mg.append([a0, b0])
            bl = in_intervals(np.array(mg, dtype=np.int64), c.dec)
            a, _, _ = chain(c, blocked=bl, dp_only=dp_only)
            s = stats_fast(c, a)
            rows.append({"kind": "moments", "draw": dr, **{f"PF{y}": s[y] for y in IS_YEARS}, "sum": s["sum"], "dd": s["dd"], "sdd": s["sdd"]})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tf", default="1h")
    ap.add_argument("--nodes", required=True, help="тег файла узлов носителя (nodes_<тег>.json)")
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--carrier", default="1h:F1а")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--years", default="2022-2026")
    ap.add_argument("--variants", default="none,opora,own")
    ap.add_argument("--pred-dir", default="", help="дамп для повтора h·11 (do_predict) и сочетания с ML (--ml)")
    ap.add_argument("--ml", default="", help="гейт ML носителя (сочетание P5), спецификация стенда")
    ap.add_argument("--h11", default="", help="тег прогона h·11 носителя: регрессия R2 повтора с узлом abs:ref_pstop24:2.5")
    ap.add_argument("--placebo", nargs="*", default=[], help="<имя варианта>:<розыгрышей>")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--data-dir", default=gs.DATA_DIR)
    ap.add_argument("--slip0", action="store_true", help="без проскальзывания (сверка с freqtrade)")
    ap.add_argument("--stop-neg", action="store_true", help="в счёт паузы — только убыточные стопы (как StoplossGuard)")
    ap.add_argument("--fix", default="", help="доп. длительности блока для пресета ft, ч через запятую (например 23,24)")
    a = ap.parse_args()
    t0 = time.time()
    y0, y1 = (int(x) for x in a.years.split("-"))
    years = list(range(y0, y1 + 1))
    nd = gs.norm_node(json.load(open(os.path.join(BASE, f"nodes_{a.nodes}.json")))[a.node])
    if a.ml:
        nd = dict(nd, ml=a.ml)
    out_dir = os.path.join(BASE, "out", a.tag)
    os.makedirs(out_dir, exist_ok=True)
    pred_dirs = [a.pred_dir] if a.pred_dir else []
    gs.PRED_DIRS = list(pred_dirs)
    if a.ml:
        gs.ensure_pf_events([nd], a.tf, years, a.data_dir, gs.OUT_DIR, a.workers)
    jobs = [(p, a.tf, years, nd, a.data_dir, pred_dirs, gs.OUT_DIR) for p in gs.PAIRS_ALL]
    res: List[Dict] = []
    with get_context("fork").Pool(a.workers) as pool:
        for r in pool.imap_unordered(cand_pair, jobs):
            res.append(r)
    pairs = [r["pair"] for r in sorted(res, key=lambda r: gs.PAIRS_ALL.index(r["pair"])) if "cand" in r and len(r["cand"])]
    errs = [f"{r['pair']}: {r['error']}" for r in res if "error" in r]
    parts = []
    for r in res:
        if "cand" in r and len(r["cand"]):
            d = r["cand"].copy()
            d["pidx"] = pairs.index(r["pair"])
            parts.append(d)
    C = pd.concat(parts, ignore_index=True)
    c = Cand(C, pairs, a.stop_neg)
    if a.fix:
        global FT_FIX
        FT_FIX = [int(x) for x in a.fix.split(",")]
    print(f"[{a.tag}] {a.tf} носитель {a.carrier}: пар {len(pairs)}, сигналов-кандидатов {c.n}, шаг 1 {time.time() - t0:.0f} с" + (f"; ошибки: {errs}" if errs else ""), flush=True)
    # регрессия R1: цепочка без паузы = стенд
    acc0, _, _ = chain(c)
    reg: List[str] = []
    ok1 = True
    for r in res:
        if "cand" not in r:
            continue
        m = acc0[c.pidx[acc0] == pairs.index(r["pair"])] if r["pair"] in pairs else np.array([], dtype=np.int64)
        keys = sorted(zip(c.i[m].tolist(), c.df["side"].to_numpy()[m].tolist()))
        same = keys == sorted(r["base_keys"]) and abs(float(c.pnl[m].sum()) - r["base_sum"]) < 1e-6
        ok1 &= same
        if not same:
            reg.append(f"R1 {r['pair']}: стенд N {r['base_n']} Σ {r['base_sum']:.2f} — симулятор N {len(m)} Σ {c.pnl[m].sum():.2f}")
    reg.insert(0, f"R1 цепочка без паузы = стенд: {'REG_OK' if ok1 else 'REG_FAIL'} (сделок {len(acc0)})")
    print(reg[0], flush=True)
    # варианты
    V = variant_list(a.variants.split(","), bool(pred_dirs))
    trades, labels, stats = [], [], []
    shadow = acc0
    sh_set = set(zip(c.pidx[shadow].tolist(), c.i[shadow].tolist()))
    results: Dict[str, Tuple] = {}
    for k, v in enumerate(V):
        acc, free, blk, iv = run_variant(c, v, shadow)
        results[v["name"]] = (acc, free, blk, iv)
        t = c.df.iloc[acc].copy()
        t["node"] = k
        trades.append(t)
        labels.append(label_of(v, a.carrier))
        a_set = set(zip(c.pidx[acc].tolist(), c.i[acc].tolist()))
        rm = np.array([j for j in shadow if (c.pidx[j], c.i[j]) not in a_set], dtype=np.int64)
        nw = np.array([j for j in acc if (c.pidx[j], c.i[j]) not in sh_set], dtype=np.int64)
        for y in years:
            ysel = c.dyear == y
            y_ns0, y_ns1 = pd.Timestamp(f"{y}-01-01", tz="UTC").value, pd.Timestamp(f"{y + 1}-01-01", tz="UTC").value
            ph = 0.0
            if len(iv):
                ph = float(np.clip(np.minimum(iv[:, 1], y_ns1) - np.maximum(iv[:, 0], y_ns0), 0, None).sum()) / H_NS
            stats.append({"node": k, "variant": v["name"], "year": y, "free": int((free & ysel).sum()), "blocked": int((blk & ysel).sum()),
                          "pause_h": round(ph, 1), "pause_n": int(((iv[:, 0] >= y_ns0) & (iv[:, 0] < y_ns1)).sum()) if len(iv) else 0,
                          "removed_n": int((c.dyear[rm] == y).sum()) if len(rm) else 0, "removed_pnl": round(float(c.pnl[rm][c.dyear[rm] == y].sum()), 1) if len(rm) else 0.0,
                          "new_n": int((c.dyear[nw] == y).sum()) if len(nw) else 0, "new_pnl": round(float(c.pnl[nw][c.dyear[nw] == y].sum()), 1) if len(nw) else 0.0})
        s = stats_fast(c, acc)
        print(f"  {k:2d} {v['name']:28s} N {len(acc):5d} PF {' / '.join(f'{s[y]:.2f}' for y in IS_YEARS)} Σ IS {s['sum']:+8.0f} DD {s['dd']:6.0f} "
              f"Σ/DD {s['sdd']:5.2f} блок {int(blk.sum()):5d} пауз {len(iv):4d}", flush=True)
    T = pd.concat(trades, ignore_index=True)
    for col in COLS:
        if col not in T.columns:
            T[col] = np.nan
    T = T[COLS].reset_index(drop=True)
    T.to_feather(os.path.join(out_dir, "trades.feather"))
    nodes = [dict(nd, ml=f"pause:{v['name']}") for v in V]
    gs.summarize(T, nodes, years, out_dir)
    json.dump(labels, open(os.path.join(BASE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(nodes, open(os.path.join(BASE, f"nodes_{a.tag}.json"), "w"), ensure_ascii=False, indent=0, default=str)
    pd.DataFrame(stats).to_csv(os.path.join(out_dir, "pause_stats.csv"), index=False)
    # регрессия R2: повтор h·11 = узел abs:ref_pstop24:2.5 прогона h·11
    if a.h11 and "rep:pr:K3:W24:win:h:dp" in results:
        hn = json.load(open(os.path.join(BASE, f"nodes_{a.h11}.json")))
        kk = [j for j, n in enumerate(hn) if n.get("ml") == "abs:ref_pstop24:2.5"]
        if kk:
            ht = pd.read_feather(os.path.join(BASE, "out", a.h11, "trades.feather"))
            ht = ht[ht["node"] == kk[0]]
            acc = results["rep:pr:K3:W24:win:h:dp"][0]
            mine = sorted(zip(c.df["pair"].to_numpy()[acc].tolist(), c.i[acc].tolist()))
            theirs = sorted(zip(ht["pair"].tolist(), ht["i"].astype(int).tolist()))
            same = mine == theirs
            reg.append(f"R2 повтор h·11 = {a.h11} узел {kk[0]} (abs:ref_pstop24:2.5): {'REG_OK' if same else 'REG_FAIL'} "
                       f"(N {len(mine)} / {len(theirs)}, Σ {c.pnl[acc].sum():.2f} / {ht['pnl'].sum():.2f})")
            print(reg[-1], flush=True)
    # плацебо
    prow: List[Dict] = []
    for spec in a.placebo:
        name, n_dr = spec.rsplit(":", 1)
        if name not in results:
            print(f"  плацебо: нет варианта {name}")
            continue
        acc, free, blk, iv = results[name]
        v = next(x for x in V if x["name"] == name)
        s_real = stats_fast(c, acc)
        pl = pd.DataFrame(placebo(c, v, acc, free, blk, iv, int(n_dr), a.seed))
        for kind, g in pl.groupby("kind"):
            row = {"variant": name, "kind": kind, "draws": len(g)}
            above = below = 0
            for y in IS_YEARS:
                v95, v50 = float(np.nanpercentile(g[f"PF{y}"], 95)), float(np.nanpercentile(g[f"PF{y}"], 50))
                row[f"PF{y}"] = round(s_real[y], 3)
                row[f"p50_{y}"], row[f"p95_{y}"] = round(v50, 3), round(v95, 3)
                above += int(s_real[y] > v95)
                below += int(s_real[y] < v50)
            row.update({"above": above, "below": below, "sdd": round(s_real["sdd"], 3), "sdd_p50": round(float(np.nanpercentile(g["sdd"], 50)), 3),
                        "sdd_p95": round(float(np.nanpercentile(g["sdd"], 95)), 3), "sdd_rank": round(float((g["sdd"] < s_real["sdd"]).mean()), 3),
                        "sum": round(s_real["sum"], 1), "sum_p50": round(float(g["sum"].median()), 1), "dd": round(s_real["dd"], 1),
                        "dd_p50": round(float(g["dd"].median()), 1)})
            prow.append(row)
            print(f"  плацебо {name} {kind} ({len(g)}): лет выше p95 {above}, ниже p50 {below}; Σ/DD {s_real['sdd']:.2f} против p50 {row['sdd_p50']:.2f} / "
                  f"p95 {row['sdd_p95']:.2f} (перцентиль {100 * row['sdd_rank']:.0f})", flush=True)
    if prow:
        pd.DataFrame(prow).to_csv(os.path.join(out_dir, "placebo_p.csv"), index=False)
    open(os.path.join(out_dir, "regression.txt"), "w").write("\n".join(reg) + "\n")
    print(f"[{a.tag}] готово за {time.time() - t0:.0f} с → {out_dir}", flush=True)


if __name__ == "__main__":
    main()
