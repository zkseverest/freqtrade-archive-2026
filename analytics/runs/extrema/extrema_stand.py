#!/usr/bin/env python3
"""
Extrema_Swing цикл 2 — денежный стенд «вход у подтверждённого экстремума» (бриф `agent/factory/briefs/Extrema_Swing_v2_2026-10.md`
§2–§3; журнал `user-data-ai/strategies/Extrema_Swing_Research.md`). Детекторы, сигналы и признаки фильтров — только
`analytics/signals/extrema_core.py` (`signal_table`, одна точка истины для стенда и будущего движка); метрики узла и классы
гейта — `analytics/runs/ici/ici_stand.node_metrics` (та же формула, что у стенда ICI).

Исполнение (паспорт как у `ici_stand`, журнал ICI §6 11:25; знаковое пространство — шорт = зеркальные ряды):
  * сигнал — бар подтверждения экстремума c (переключение ноги детектора); лонг от минимума, шорт от максимума;
  * вход — open[c + 1]; одна позиция на пару; новый вход — только на баре ПОСЛЕ бара исполнения выхода;
  * стоп / тейк — по high / low баров удержания начиная с бара входа; открытие за уровнем → исполнение по open;
    касание обоих в одном баре → стоп;
  * выходы E: rev — подтверждение следующего (противоположного) экстремума, исполнение open следующего бара;
    take — только стоп / тейк / барьер; trail — стоп переносится под каждый новый подтверждённый экстремум своего вида
    (цена экстремума, как она известна на баре подтверждения, − 0.5 ATR14 этого бара; только в сторону сделки; действует
    со следующего бара после подтверждения); барьер bh часов (H = bh / ч ТФ баров удержания, выход open следующего бара);
  * стопы F: k ATR14[c] от цены входа; struct — экстремум A − 0.5 ATR14[c]; тейк k ATR14[c] от цены входа;
  * портфель G: лимит одновременных позиций по всем парам (первый занял; порядок — время входа, затем пара по алфавиту);
  * деньги: стейк 100 × плечо 3 (номинал 300), комиссия 0.06 % на номинал входа и выхода (как freqtrade futures);
    K2′ — просадка эквити с открытыми позициями (по close) на общей сетке ТФ; плечо 5 — пересчёт `node_metrics`.

Узел — строка `det=zz20hl|tf=2h|sd=L|ex=rev|st=2|tp=0|bh=120|f=off|lim=0`:
  det — детектор (`extrema_core.DETECTORS`); sd — L / S; ex — rev / take / trail; st — none / 1 / 2 / 3 / struct;
  tp — 0 (нет) / k ATR; bh — барьер, часы (0 — нет); f — off или фильтры через «+» (`FILTERS`); lim — 0 (нет) / N.

Команды:
  regress  x0 — приёмка: узлы «rev без стопа / тейка / барьера» на zz20hl и ext6 × лонг / шорт обязаны воспроизвести ноги
           P1 (`runs/extrema/p1/legs.parquet`): те же бары входа / выхода и Σ 300 × net_pct по паре × году бит-в-бит
           (модель издержек P1: 0.12 % цены входа за круг).
  gen      списки узлов ступеней (x1a …) → файл.
  sweep    узлы → nodes_<tag>.json (метрики, пара × год) [+ trades_<tag>.parquet по --save].
  report   компактная таблица узлов (+ пара × год).

Запуск (ВПС2, контейнер, --memory 2000m --cpus 2):
    python3 analytics/runs/extrema/extrema_stand.py regress --data <dir> --legs runs/extrema/p1/legs.parquet --out runs/extrema/stand/x0
    python3 analytics/runs/extrema/extrema_stand.py sweep --data <dir> --out runs/extrema/stand/x1a --tag x1a --nodes @nodes_x1a.txt
"""
from __future__ import annotations

import argparse
import heapq
import json
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.runs.ici.ici_stand import node_metrics, timeline  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402

YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025, 2026)
IS_YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025)
STAKE, LEV, FEE = 100.0, 3.0, 0.0006
NOTIONAL = STAKE * LEV
STRUCT_PAD = 0.5                       # структурный стоп и шаг трейлинга: экстремум − 0.5 ATR14
TF_HOURS: Dict[str, int] = {"1h": 1, "2h": 2, "4h": 4}
CELLS = 4_000_000                      # ячеек матрицы симулятора на чанк (память контейнера 2 ГБ)
BIG = 1 << 40
REASONS = ("stop", "take", "rule", "barrier", "eod", "trail")
NODE_KEYS = ("det", "tf", "sd", "ex", "st", "tp", "bh", "f", "lim")

# фильтры D1–D8 и контрольные строки (бриф §2) — одна точка истины в extrema_core (стенд и движок freqtrade)
FILTERS = xc.FILTERS
filter_mask = xc.filter_mask
D_AXES: Dict[str, Tuple[str, ...]] = {
    "D1": ("str1", "str2", "str3"), "D2": ("vr33", "vr67", "vr90"), "D3": ("hl", "ll"), "D4": ("cr38", "cr51"),
    "D5": ("ra15", "ra25"), "D6": ("lag1", "lag2", "lag4"), "D7": ("ax08", "ax13"), "D8": ("rgw", "rga"),
    "CTL": ("vol15", "fb2", "sess", "fund"),
}


# ----------------------------------------------------------------------------------------------
# Узлы
# ----------------------------------------------------------------------------------------------
def node_id(det: str, tf: str = "2h", sd: str = "L", ex: str = "rev", st: str = "2", tp: str = "0", bh: int = 120,
            f: str = "off", lim: int = 0) -> str:
    """Каноническая строка узла (порядок ключей фиксирован)."""
    return f"det={det}|tf={tf}|sd={sd}|ex={ex}|st={st}|tp={tp}|bh={int(bh)}|f={f}|lim={int(lim)}"


def parse_node(nid: str) -> Dict:
    d = dict(x.split("=", 1) for x in nid.split("|"))
    assert set(d) == set(NODE_KEYS), f"узел: {nid}"
    d["bh"], d["lim"] = int(d["bh"]), int(d["lim"])
    d["sgn"] = 1 if d["sd"] == "L" else -1
    d["id"] = nid
    assert d["det"] in xc.DETECTORS and d["ex"] in ("rev", "take", "trail") and d["tf"] in TF_HOURS, nid
    for fn in ([] if d["f"] == "off" else d["f"].split("+")):
        assert fn in FILTERS, f"фильтр {fn}"
    return d


# ----------------------------------------------------------------------------------------------
# Данные
# ----------------------------------------------------------------------------------------------
def first_year(pair: str) -> int:
    return max(YEARS[0], xc.FIRST_YEAR.get(pair, YEARS[0]))


def read_funding(data_dir: Path, pair: str, index: pd.DatetimeIndex) -> np.ndarray:
    p = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
    if not p.exists():
        return np.full(len(index), np.nan)
    return xc.funding_on_bars(pd.read_feather(p), index)


def build_pair(data_dir: Path, pair: str, tf: str, dets: set, cut_days: int = 0, df: pd.DataFrame | None = None,
               fund: np.ndarray | None = None) -> Dict:
    """Пакет пары × ТФ: ряды баров, таблицы сигналов детекторов, окно сигналов, позиции на сетке эквити.
    df / fund — готовый ряд (контроль (в): перемешанные блоками ряды) и фандинг на его барах."""
    if df is None:
        df = load_pair(data_dir, pair, tf)
        if cut_days > 0:
            df = df[df.index >= df.index[0] + pd.Timedelta(days=cut_days)]
    bf = xc.bar_features(df, tf, read_funding(data_dir, pair, df.index) if fund is None else fund)
    n = len(df)
    years = df.index.year.to_numpy()
    fy = first_year(pair)
    sig = {}
    for det in dets:
        sg = xc.signal_table(df, det, bf)
        c = sg["c"].to_numpy(int)
        yc = years[c]
        sg["inwin"] = (yc >= fy) & (yc <= YEARS[-1]) & (c + 1 <= n - 1) & np.isfinite(sg["atr_c"].to_numpy(float))
        sig[det] = sg
    tl = timeline(tf)
    pos = np.searchsorted(tl.values, df.index.values)
    ok = (pos < len(tl)) & (tl.values[np.minimum(pos, len(tl) - 1)] == df.index.values)
    return {"pair": pair, "tf": tf, "n": n, "index": df.index, "t_ns": df.index.values.astype("datetime64[ns]").astype(np.int64),
            "years": years, "o": bf["o"], "h": bf["h"], "l": bf["l"], "cl": bf["cl"], "atr": bf["atr14"], "sig": sig,
            "tl_pos": pos, "tl_ok": ok, "trail": {}, "fy": fy, "df": df, "fund": bf["fund"]}


def signed(P: Dict, sgn: int) -> Dict[str, np.ndarray]:
    """Знаковые ряды: шорт — зеркало (op = −o, hi = −low, lo = −high, cl = −close)."""
    if sgn > 0:
        return {"op": P["o"], "hi": P["h"], "lo": P["l"], "cl": P["cl"]}
    key = "_neg"
    if key not in P:
        P[key] = {"op": -P["o"], "hi": -P["l"], "lo": -P["h"], "cl": -P["cl"]}
    return P[key]


def trail_series(P: Dict, det: str, sgn: int) -> Tuple[np.ndarray, np.ndarray]:
    """Для трейлинга: на каждом баре j — бар подтверждения последнего экстремума своего вида (минимума для лонга),
    подтверждённого на баре ≤ j, и уровень стопа под ним в знаковом пространстве (s · a_px − 0.5 ATR14[conf])."""
    key = (det, sgn)
    if key not in P["trail"]:
        sg = P["sig"][det]
        own = sg[sg["s"].to_numpy() == sgn]
        conf = own["c"].to_numpy(int)
        lvl = sgn * own["a_px"].to_numpy(float) - STRUCT_PAD * own["atr_c"].to_numpy(float)
        k = np.searchsorted(conf, np.arange(P["n"]), side="right") - 1
        lc = np.where(k >= 0, conf[np.maximum(k, 0)], -1)
        lv = np.where(k >= 0, lvl[np.maximum(k, 0)], -np.inf)
        P["trail"][key] = (lc, np.where(np.isfinite(lv), lv, -np.inf))
    return P["trail"][key]


# ----------------------------------------------------------------------------------------------
# Симулятор
# ----------------------------------------------------------------------------------------------
def simulate(A: Dict[str, np.ndarray], n: int, ent: np.ndarray, S0: np.ndarray, TP: np.ndarray, rule_bar: np.ndarray,
             H: int | np.ndarray, trail: Tuple[np.ndarray, np.ndarray] | None = None,
             tp_ser: Tuple[np.ndarray, np.ndarray] | None = None) -> Dict[str, np.ndarray]:
    """Сделки по сигналам ent (вход open[t + 1]) без прореживания. S0 / TP — начальный стоп / тейк (знаковые; NaN — нет);
    rule_bar — бар закрытия, на котором срабатывает выход по правилу (−1 — нет); H — барьер в барах (0 — нет; цикл 5 —
    массив по сделкам); trail — ряды `trail_series` (стоп только поднимается); tp_ser (цикл 5, выход E2 «цель — младшая
    средняя») — (ряд уровня цели по барам пары, знаковый; маска сделок, у которых он действует): тейк на баре k — ближний
    из TP и ряда[k], исполнение по уровню бара (открытие за уровнем → open). Возврат: бар исполнения выхода, цена (знаковая), причина."""
    op, hi, lo, cl = A["op"], A["hi"], A["lo"], A["cl"]
    m = len(ent)
    fbar = np.full(m, n - 1, dtype=np.int64)
    xpx = np.zeros(m)
    why = np.full(m, 4, dtype=np.int8)
    if m == 0:
        return {"fbar": fbar, "xpx": xpx, "why": why}
    e = ent + 1
    jr = np.where((rule_bar >= e) & (rule_bar <= n - 1), rule_bar - e, BIG)
    if isinstance(H, np.ndarray):
        jb = np.where(H > 0, H - 1, BIG).astype(np.int64)
    else:
        jb = np.full(m, H - 1 if H > 0 else BIG, dtype=np.int64)
    jc = np.minimum(jr, jb)
    need = np.minimum(np.where(jc < BIG, jc + 1, n - e), n - e)        # столбцов матрицы на сделку
    s0 = 0
    while s0 < m:
        s1, hm = s0, 0
        while s1 < m and max(hm, need[s1]) * (s1 - s0 + 1) <= CELLS:
            hm = max(hm, int(need[s1]))
            s1 += 1
        if s1 == s0:                                                    # одна очень длинная сделка
            hm, s1 = int(need[s0]), s0 + 1
        sl = slice(s0, s1)
        E, T = e[sl], ent[sl]
        J = np.arange(hm)
        K = E[:, None] + J
        valid = K <= n - 1
        Kc = np.minimum(K, n - 1)
        if trail is not None:
            lc, lv = trail
            Kp = np.maximum(Kc - 1, 0)
            Sm = np.where(lc[Kp] > T[:, None], lv[Kp], -np.inf)
            Sm = np.maximum.accumulate(Sm, axis=1)
            base = np.where(np.isfinite(S0[sl]), S0[sl], -np.inf)[:, None]
            moved = Sm > base
            Sm = np.maximum(Sm, base)
        else:
            Sm = np.where(np.isfinite(S0[sl]), S0[sl], -np.inf)[:, None] * np.ones((1, hm))
            moved = np.zeros((len(E), hm), dtype=bool)
        tp = TP[sl][:, None]
        if tp_ser is not None:
            ser, use = tp_ser
            tp = np.fmin(np.broadcast_to(tp, Kc.shape), np.where(use[sl][:, None], ser[Kc], np.nan))
        with np.errstate(invalid="ignore"):
            st = valid & (lo[Kc] <= Sm)
            tk = valid & (hi[Kc] >= tp)
        intra = st | tk
        ji = np.where(intra.any(1), intra.argmax(1), BIG)
        jcs = jc[sl]
        rows = np.arange(len(E))
        fb = np.full(len(E), n - 1, dtype=np.int64)
        px = np.full(len(E), cl[n - 1])
        wy = np.full(len(E), 4, dtype=np.int8)
        mi = (ji < BIG) & (ji <= jcs)
        if mi.any():
            r, j = rows[mi], ji[mi]
            k = E[mi] + j
            is_st = st[r, j]
            sv = Sm[r, j]
            tv = TP[sl][mi] if tp_ser is None else tp[r, j]
            px[mi] = np.where(is_st, np.minimum(op[k], sv), np.maximum(op[k], tv))
            fb[mi] = k
            wy[mi] = np.where(is_st, np.where(moved[r, j], 5, 0), 1)
        mcx = (jcs < BIG) & ~mi & (E + np.minimum(jcs, n) <= n - 1)
        if mcx.any():
            k = E[mcx] + jcs[mcx]
            nxt = k + 1 <= n - 1
            px[mcx] = np.where(nxt, op[np.minimum(k + 1, n - 1)], cl[k])
            fb[mcx] = np.where(nxt, k + 1, k)
            wy[mcx] = np.where(~nxt, 4, np.where(jr[sl][mcx] <= jb[sl][mcx], 2, 3))   # нет бара исполнения → eod
        fbar[sl], xpx[sl], why[sl] = fb, px, wy
        s0 = s1
    return {"fbar": fbar, "xpx": xpx, "why": why}


def pnl_ft(e_s: np.ndarray, xpx: np.ndarray) -> np.ndarray:
    """PnL сделки, USDT: номинал 300, комиссия FEE на номинал входа и выхода (как freqtrade futures)."""
    return NOTIONAL * (xpx - e_s) / np.abs(e_s) - FEE * NOTIONAL * (1.0 + xpx / e_s)


def node_candidates(P: Dict, nd: Dict) -> Dict[str, np.ndarray]:
    """Все сделки узла по паре (до прореживания одной позицией и лимитом портфеля)."""
    sg = P["sig"][nd["det"]]
    sgn = nd["sgn"]
    sel = (sg["s"].to_numpy() == sgn) & sg["inwin"].to_numpy(bool) & filter_mask(sg, nd["f"])
    s = sg[sel]
    ent = s["c"].to_numpy(int)
    if len(ent) == 0:
        return {}
    A = signed(P, sgn)
    e_s = A["op"][ent + 1]
    ac = s["atr_c"].to_numpy(float)
    st = nd["st"]
    if st == "none":
        S0 = np.full(len(ent), np.nan)
    elif st == "struct":
        S0 = sgn * s["a_px"].to_numpy(float) - STRUCT_PAD * ac
    else:
        S0 = e_s - float(st) * ac
    tpv = float(nd["tp"])
    TP = e_s + tpv * ac if tpv > 0 else np.full(len(ent), np.nan)
    rule_bar = s["nxt_c"].to_numpy(int) if nd["ex"] == "rev" else np.full(len(ent), -1)
    H = int(round(nd["bh"] / TF_HOURS[nd["tf"]])) if nd["bh"] > 0 else 0
    trail = trail_series(P, nd["det"], sgn) if nd["ex"] == "trail" else None
    sim = simulate(A, P["n"], ent, S0, TP, rule_bar, H, trail)
    return {"t": ent, "fbar": sim["fbar"], "xpx": sim["xpx"], "why": sim["why"], "e_s": e_s, "S0": S0, "TP": TP, "atr": ac}


def accept(packs: List[Dict], cands: List[Dict], lim: int) -> List[np.ndarray]:
    """Одна позиция на пару + лимит одновременных позиций по портфелю (0 — нет): проход по времени входа (затем пара).
    Вход допустим, если время входа > времени исполнения прошлого выхода этой пары (как `ici_stand.greedy`)."""
    keep = [np.zeros(len(c.get("t", [])), dtype=bool) for c in cands]
    et_l, xt_l, pi_l, ii_l = [], [], [], []
    for pi, (P, c) in enumerate(zip(packs, cands)):
        if not c:
            continue
        et_l.append(P["t_ns"][c["t"] + 1])
        xt_l.append(P["t_ns"][c["fbar"]])
        pi_l.append(np.full(len(c["t"]), pi))
        ii_l.append(np.arange(len(c["t"])))
    if not et_l:
        return keep
    et, xt, pi_a, ii = (np.concatenate(x) for x in (et_l, xt_l, pi_l, ii_l))
    order = np.lexsort((pi_a, et))
    last = np.full(len(packs), np.iinfo(np.int64).min)
    heap: List[int] = []
    for k in order:
        p, t_in = pi_a[k], et[k]
        if t_in <= last[p]:
            continue
        if lim > 0:
            while heap and heap[0] <= t_in:
                heapq.heappop(heap)
            if len(heap) >= lim:
                continue
            heapq.heappush(heap, xt[k])
        keep[p][ii[k]] = True
        last[p] = xt[k]
    return keep


def add_equity(eq: Dict[str, np.ndarray], P: Dict, sgn: int, t: np.ndarray, fbar: np.ndarray, e_s: np.ndarray,
               pnl: np.ndarray, w: np.ndarray | None = None) -> None:
    """Эквити узла на общей сетке ТФ: реализованный PnL на баре выхода; нереализованный по close (за вычетом комиссии
    входа) и число открытых позиций на барах удержания [вход, выход) — разностными массивами (как `ici_stand.add_equity`).
    w (цикл 5) — доля номинала сделки (полупозиция частичного выхода 0.5, множитель стейка сайзинга); pnl уже с этой долей;
    открытые позиции считаются в долях стейка 100 (маржа)."""
    n = P["n"]
    cl = signed(P, sgn)["cl"]
    e = t + 1
    inv, con, cnt, real = (np.zeros(n + 1) for _ in range(4))
    has = fbar > e
    if w is None:
        np.add.at(inv, e[has], 1.0 / np.abs(e_s[has]))
        np.add.at(inv, fbar[has], -1.0 / np.abs(e_s[has]))
        np.add.at(con, e[has], NOTIONAL * (sgn + FEE))
        np.add.at(con, fbar[has], -NOTIONAL * (sgn + FEE))
        np.add.at(cnt, e[has], 1.0)
        np.add.at(cnt, fbar[has], -1.0)
    else:
        wh = w[has]
        np.add.at(inv, e[has], wh / np.abs(e_s[has]))
        np.add.at(inv, fbar[has], -wh / np.abs(e_s[has]))
        np.add.at(con, e[has], wh * NOTIONAL * (sgn + FEE))
        np.add.at(con, fbar[has], -wh * NOTIONAL * (sgn + FEE))
        np.add.at(cnt, e[has], wh)
        np.add.at(cnt, fbar[has], -wh)
    np.add.at(real, fbar, pnl)
    inv, con, cnt = np.cumsum(inv)[:n], np.cumsum(con)[:n], np.cumsum(cnt)[:n]
    unrl = NOTIONAL * cl * inv - con
    ok, pos = P["tl_ok"], P["tl_pos"]
    eq["real"][pos[ok]] += real[:n][ok]
    if w is None:
        eq["unrl"][pos[ok]] += np.where(cnt[ok] > 0.5, unrl[ok], 0.0)
        eq["open"][pos[ok]] += np.round(cnt[ok])
    else:
        eq["unrl"][pos[ok]] += np.where(cnt[ok] > 1e-9, unrl[ok], 0.0)
        eq["open"][pos[ok]] += np.round(cnt[ok], 6)


def run_node(packs: List[Dict], nd: Dict, keep_trades: bool = False) -> Tuple[Dict, pd.DataFrame | None]:
    """Узел по всем парам: кандидаты → одна позиция на пару + лимит → метрики (`ici_stand.node_metrics`) и пара × год."""
    cands = [node_candidates(P, nd) for P in packs]
    keep = accept(packs, cands, nd["lim"])
    tl = timeline(nd["tf"])
    eq = {"real": np.zeros(len(tl)), "unrl": np.zeros(len(tl)), "open": np.zeros(len(tl))}
    parts = []
    for P, c, k in zip(packs, cands, keep):
        if not c or not k.any():
            continue
        t, fb, xp, e_s = c["t"][k], c["fbar"][k], c["xpx"][k], c["e_s"][k]
        pnl = pnl_ft(e_s, xp)
        add_equity(eq, P, nd["sgn"], t, fb, e_s, pnl)
        S0 = c["S0"][k]
        with np.errstate(invalid="ignore", divide="ignore"):
            r_mult = np.where(np.isfinite(S0) & (e_s - S0 > 0), (xp - e_s) / (e_s - S0), np.nan)
        parts.append(pd.DataFrame({
            "pair": P["pair"], "t": t, "year": P["years"][t + 1], "entry_time": P["index"][t + 1],
            "exit_time": P["index"][fb], "entry": np.abs(e_s), "exit": np.abs(xp), "pnl": pnl, "why": c["why"][k], "bars": fb - (t + 1),
            "sl_atr": (e_s - S0) / c["atr"][k], "tp_atr": (c["TP"][k] - e_s) / c["atr"][k], "r_mult": r_mult}))
    tr = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["pair", "year", "pnl"])
    if tr.empty:
        return {"cls": "empty"}, None
    m = node_metrics(tr, eq, tl)
    isx = tr[tr["year"].isin(IS_YEARS)]
    m["why"] = {REASONS[int(k)]: round(float(v), 3) for k, v in isx["why"].value_counts(normalize=True).items()}
    m["bars_mean"] = float(isx["bars"].mean()) if len(isx) else float("nan")
    rm = isx["r_mult"].replace([np.inf, -np.inf], np.nan).dropna()
    m["r_mean"] = float(rm.mean()) if len(rm) else float("nan")
    m["max_open"] = int(eq["open"].max())
    tot = float(isx["pnl"].sum())
    if len(isx) and tot != 0:
        day = pd.to_datetime(isx["exit_time"], utc=True).dt.floor("D")
        dsum = isx.groupby(day)["pnl"].sum().sort_values(ascending=False)
        m["top10_days_share"] = float(dsum.head(10).sum() / tot)
    g = tr.groupby(["pair", "year"])["pnl"].agg(["size", "sum"])
    m["pair_year"] = {f"{p}|{y}": [int(r["size"]), round(float(r["sum"]), 2)] for (p, y), r in g.iterrows()}
    ps = isx.groupby("pair")["pnl"].sum()
    m["pairs_pos_is"] = [int((ps > 0).sum()), int(len(ps))]
    if keep_trades:
        tr.insert(0, "node", nd["id"])
        return m, tr
    return m, None


# ----------------------------------------------------------------------------------------------
# regress — приёмка x0
# ----------------------------------------------------------------------------------------------
def regress(a: argparse.Namespace) -> None:
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    dets = ("zz20hl", "ext6")
    lg = pd.read_parquet(a.legs, columns=["pair", "tf", "det", "c", "e", "x", "s", "net_pct", "year"])
    lg = lg[(lg["tf"] == "2h") & lg["det"].isin(dets) & lg["pair"].isin(pairs)].copy()
    lg["usdt0"] = NOTIONAL * lg["net_pct"]
    t0 = time.time()
    packs = [build_pair(data_dir, p, "2h", set(dets)) for p in pairs]
    print(f"пакеты: {len(packs)} пар, {time.time() - t0:.0f} с", flush=True)
    rows = []
    for det in dets:
        for sd in ("L", "S"):
            nd = parse_node(node_id(det, "2h", sd, "rev", "none", "0", 0, "off", 0))
            cands = [node_candidates(P, nd) for P in packs]
            keep = accept(packs, cands, 0)
            for P, c, k in zip(packs, cands, keep):
                if not c:
                    continue
                t, fb, xp, e_s, wy = c["t"][k], c["fbar"][k], c["xpx"][k], c["e_s"][k], c["why"][k]
                rows.append(pd.DataFrame({"pair": P["pair"], "det": det, "s": nd["sgn"], "c": t, "e1": t + 1, "x1": fb,
                                          "why": wy, "n_dropped": int((~k).sum()),
                                          "usdt1": NOTIONAL * ((xp - e_s) / np.abs(e_s) - xc.COST_RT),
                                          "usdt_ft": pnl_ft(e_s, xp), "year_c": P["years"][t]}))
    st = pd.concat(rows, ignore_index=True)
    # ноги с L = 0 (цена следующего пивота = цене A; бывает на парах с крупным шагом цены) P1 отбрасывал условием L > 0
    # (cr = net / L) — у стенда это честные сделки; в сверку не входят, считаются отдельно (разбор x0 21.10)
    l0 = []
    for P in packs:
        for det in dets:
            piv = xc.pivots(load_pair(data_dir, P["pair"], "2h"), det, P["atr"])
            pr, cf, kd = (piv[k].to_numpy() for k in ("price", "conf_idx", "kind"))
            z = np.flatnonzero(pr[:-1] == pr[1:])
            l0 += [(P["pair"], det, int(-kd[i]), int(cf[i])) for i in z]
    l0k = pd.DataFrame(l0, columns=["pair", "det", "s", "c"]).assign(l0=True)
    st = st.merge(l0k, on=["pair", "det", "s", "c"], how="left")
    st["l0"] = st["l0"].fillna(False).astype(bool)
    st_l0 = st[st["l0"] & (st["why"] != 4)]
    st_eod = st[st["why"] == 4]
    st_ok = st[(st["why"] != 4) & ~st["l0"]]
    key = ["pair", "det", "s", "c"]
    mrg = lg.merge(st_ok, on=key, how="outer", indicator=True)
    both = mrg[mrg["_merge"] == "both"]
    only0 = int((mrg["_merge"] == "left_only").sum())
    only1 = int((mrg["_merge"] == "right_only").sum())
    bars_ok = bool(((both["e"] == both["e1"]) & (both["x"] == both["x1"])).all())
    d = (both["usdt1"] - both["usdt0"]).abs()
    gy0 = lg.groupby(["det", "s", "pair", "year"])["usdt0"].sum()
    gy1 = st_ok.groupby(["det", "s", "pair", "year_c"])["usdt1"].sum()
    gy1.index = gy1.index.set_names(["det", "s", "pair", "year"])
    gg = pd.concat([gy0, gy1], axis=1).fillna(0.0)
    gd = (gg["usdt0"] - gg["usdt1"]).abs()
    rep = {
        "legs_p1": int(len(lg)), "trades_stand": int(len(st)), "stand_eod_excluded": int(len(st_eod)),
        "stand_L0_excluded": int(len(st_l0)), "sum_usdt_L0": float(st_l0["usdt1"].sum()),
        "matched": int(len(both)), "only_p1": only0, "only_stand": only1, "entry_exit_bars_equal": bars_ok,
        "dropped_by_one_position": int(st.groupby(["det", "s", "pair"])["n_dropped"].first().sum()),
        "sum_usdt_p1": float(lg["usdt0"].sum()), "sum_usdt_stand": float(st_ok["usdt1"].sum()),
        "max_abs_diff_trade": float(d.max()) if len(d) else 0.0,
        "pair_year_cells": int(len(gg)), "max_abs_diff_pair_year": float(gd.max()) if len(gd) else 0.0,
        "sum_usdt_ft_model_stand": float(st_ok["usdt_ft"].sum()),
        "by_group": {f"{dt}|{'L' if s > 0 else 'S'}": {"n_p1": int(((lg["det"] == dt) & (lg["s"] == s)).sum()),
                                                      "n_stand": int(((st_ok["det"] == dt) & (st_ok["s"] == s)).sum()),
                                                      "sum_p1": float(lg[(lg["det"] == dt) & (lg["s"] == s)]["usdt0"].sum()),
                                                      "sum_stand": float(st_ok[(st_ok["det"] == dt) & (st_ok["s"] == s)]["usdt1"].sum())}
                     for dt in dets for s in (1, -1)},
        "elapsed_s": round(time.time() - t0, 1),
    }
    rep["pass"] = bool(only0 == 0 and only1 == 0 and bars_ok and rep["max_abs_diff_trade"] < 1e-9
                       and rep["max_abs_diff_pair_year"] < 1e-6)
    (out / "regress.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    if only0 or only1:
        mrg[mrg["_merge"] != "both"].head(300).to_csv(out / "regress_mismatch.csv", index=False)
    print(json.dumps(rep, ensure_ascii=False), flush=True)
    (out / "regress.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# gen — списки узлов
# ----------------------------------------------------------------------------------------------
X1_DETS = ("zz20hl", "zz15hl", "zz30hl", "ext6", "ext12")
EF_GRID: Tuple[Tuple[str, str, str], ...] = (                             # (выход, стоп, тейк) — 12 узлов на носитель + контроль
    ("rev", "none", "0"),
    ("rev", "2", "0"), ("rev", "1", "0"), ("rev", "3", "0"), ("rev", "struct", "0"),
    ("take", "2", "4"), ("take", "1", "2"), ("take", "3", "6"), ("take", "struct", "4"),
    ("trail", "2", "0"), ("trail", "1", "0"), ("trail", "3", "0"), ("trail", "struct", "0"),
)


def gen(a: argparse.Namespace) -> None:
    ids: List[str] = []
    if a.set == "x1a":
        for det in X1_DETS:
            for sd in ("L", "S"):
                for ex, st, tp in EF_GRID:
                    ids.append(node_id(det, "2h", sd, ex, st, tp, 120, "off", 0))
    elif a.set == "x1b":
        # оси D1–D8 и контрольные строки по одному значению + барьер 48 / 240 ч, на опорных детекторах × сторонах ×
        # опорных выходах (--refs "ex:st:tp;…"), барьер 120 ч
        refs = [tuple(r.split(":")) for r in a.refs.split(";") if r]
        for det in ("zz20hl", "ext6"):
            for sd in ("L", "S"):
                for ex, st, tp in refs:
                    for ax, vals in D_AXES.items():
                        for fv in vals:
                            ids.append(node_id(det, "2h", sd, ex, st, tp, 120, fv, 0))
                    for bh in (48, 240):
                        ids.append(node_id(det, "2h", sd, ex, st, tp, bh, "off", 0))
    elif a.set == "x2a":
        # сочетания двух D-осей (бриф §2: ≤ 2 оси, только прошедшие по одной — прирост ≥ 3 / 4 и плато) на том же носителе
        # и выходе; значения — все прошедшие на этом носителе × выходе (соседи для плато входят сами); контрольные строки
        # (vol15 / fb2 / sess / fund) и барьер — не D-оси, в сочетания не берутся
        ax = pd.read_csv(a.axes)
        ax = ax[ax["pass_axis"].astype(bool)]
        axis_of = {v: k for k, vs in D_AXES.items() if k != "CTL" for v in vs}
        ax = ax[ax["val"].isin(axis_of)]
        for (det, sd, exit_), g in ax.groupby(["det", "sd", "exit"]):
            ex, st, tp = exit_.split(":")
            vals = sorted(set(g["val"]), key=lambda v: list(axis_of).index(v))
            for i, v1 in enumerate(vals):
                for v2 in vals[i + 1:]:
                    if axis_of[v1] != axis_of[v2]:
                        ids.append(node_id(det, "2h", sd, ex, st, tp, 120, f"{v1}+{v2}", 0))
    elif a.set == "x3p":
        # плато x3 по осям F и барьеру для узлов-кандидатов (--src): rev / trail — стоп 1 / 3 / struct; take — стоп 3 / struct при
        # тейке 4, тейк 2 / 6 при стопе 2, масштаб 1 / 2 и 3 / 6 (стоп 1 × тейк 4 не берётся: «тугой стоп × далёкий тейк»);
        # барьер 48 / 240 ч
        for nid in read_nodes("@" + a.src):
            d = parse_node(nid)
            if d["ex"] == "take":
                fs = [("3", "4"), ("struct", "4"), ("2", "2"), ("2", "6"), ("1", "2"), ("3", "6")]
            else:
                fs = [("1", "0"), ("3", "0"), ("struct", "0")]
            for st, tp in fs:
                if (st, tp) != (d["st"], d["tp"]):
                    ids.append(node_id(d["det"], d["tf"], d["sd"], d["ex"], st, tp, d["bh"], d["f"], d["lim"]))
            for bh in (48, 240):
                if bh != d["bh"]:
                    ids.append(node_id(d["det"], d["tf"], d["sd"], d["ex"], d["st"], d["tp"], bh, d["f"], d["lim"]))
    else:
        raise ValueError(a.set)
    Path(a.file).write_text("\n".join(ids) + "\n", encoding="utf-8")
    print(f"{a.set}: {len(ids)} узлов → {a.file}")


# ----------------------------------------------------------------------------------------------
# sweep / report
# ----------------------------------------------------------------------------------------------
def read_nodes(spec: str) -> List[str]:
    if spec.startswith("@"):
        return [x.strip() for x in Path(spec[1:]).read_text().splitlines() if x.strip() and not x.startswith("#")]
    return [x for x in spec.split(";") if x]


def sweep(a: argparse.Namespace) -> None:
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [parse_node(x) for x in read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    save = set(read_nodes(a.save)) if a.save and a.save != "all" else set()
    t0 = time.time()
    res: Dict = {}
    trades: List[pd.DataFrame] = []
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        dets = {nd["det"] for nd in nds}
        packs = [build_pair(data_dir, p, tf, dets, a.cut_days) for p in pairs]
        print(f"{tf}: пакеты {len(packs)} пар × {len(dets)} детекторов, {time.time() - t0:.0f} с", flush=True)
        for k, nd in enumerate(nds):
            m, tr = run_node(packs, nd, keep_trades=(a.save == "all" or nd["id"] in save))
            res[nd["id"]] = m
            if tr is not None:
                trades.append(tr)
            if (k + 1) % 10 == 0 or k + 1 == len(nds):
                print(f"{tf}: узлов {k + 1}/{len(nds)}, {time.time() - t0:.0f} с", flush=True)
                (out / f"nodes_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
        del packs
    (out / f"nodes_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    if trades:
        pd.concat(trades, ignore_index=True).to_parquet(out / f"trades_{a.tag}.parquet", index=False)
    print(f"готово: {len(nodes)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


def _f(x: float, d: int = 2) -> str:
    return "—" if x is None or not np.isfinite(x) else f"{x:.{d}f}"


def node_row(nid: str, m: Dict) -> str:
    if m.get("cls") == "empty":
        return f"| `{nid}` | 0 | — | — | — | — | — | — | — | — | — | empty |"
    Y = m["years"]
    ns = "/".join(str(Y[str(y)]["n"]) for y in IS_YEARS) + f" · {Y['2026']['n']}"
    ps = "/".join(_f(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {_f(Y['2026']['pf'])}"
    w = m.get("why", {})
    ws = "/".join(f"{w.get(k, 0):.2f}" for k in ("stop", "trail", "take", "rule", "barrier"))
    pp = m.get("pairs_pos_is", [0, 0])
    return (f"| `{nid}` | {ns} | {ps} | {Y['2026']['sum']:+.0f} | {m['usdt_per_year']:+.0f} | {_f(m['is_pf'])} | {m['dd_k2_is']:.0f} | "
            f"{100 * m['ret_cap3']:+.1f} % · {100 * m['ret_cap5']:+.1f} % | {ws} | {_f(m.get('bars_mean', float('nan')), 1)} | "
            f"{pp[0]}/{pp[1]} | {m['cls']} |")


def report(a: argparse.Namespace) -> None:
    out = Path(a.out)
    res = json.loads((out / f"nodes_{a.tag}.json").read_text(encoding="utf-8"))
    md: List[str] = [f"# Extrema стенд — узлы `{a.tag}` (стейк 100 × 3, 36 пар; N / PF по годам входа; IS 2022–2025)\n",
                     "| узел | N 22/23/24/25 · 26 | PF 22/23/24/25 · 26 | Σ 26 | USDT/год IS | PF IS | K2′ DD | доход/кап ×3 · ×5 | "
                     "выходы IS стоп/трейл/тейк/правило/барьер | бары ср. | пар Σ>0 | класс |",
                     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for nid, m in res.items():
        md.append(node_row(nid, m))
    md.append("")
    if a.pairs_for:
        for nid in read_nodes(a.pairs_for):
            m = res.get(nid)
            if not m or m.get("cls") == "empty":
                continue
            py = m["pair_year"]
            prs = sorted({k.split("|")[0] for k in py})
            md.append(f"## пара × год: `{nid}` (N · Σ USDT)\n")
            md.append("| пара | " + " | ".join(str(y) for y in YEARS) + " | Σ IS |")
            md.append("|---|" + "---|" * (len(YEARS) + 1))
            for p in prs:
                cells, s_is = [], 0.0
                for y in YEARS:
                    v = py.get(f"{p}|{y}")
                    cells.append(f"{v[0]} · {v[1]:+.0f}" if v else "—")
                    if v and y in IS_YEARS:
                        s_is += v[1]
                md.append(f"| {p} | " + " | ".join(cells) + f" | {s_is:+.0f} |")
            md.append("")
    txt = "\n".join(md)
    (out / f"report_{a.tag}.md").write_text(txt, encoding="utf-8")
    print(txt)


# соседи значений по оси (для плато); у осей с противоположными значениями (hl / ll, ax08 / ax13, rgw / rga) соседей по
# значению нет — плато проверяется по соседним выходам
AXIS_NEIGHBORS: Dict[str, Tuple[str, ...]] = {
    "str1": ("str2",), "str2": ("str1", "str3"), "str3": ("str2",),
    "vr33": ("vr67",), "vr67": ("vr33", "vr90"), "vr90": ("vr67",),
    "cr38": ("cr51",), "cr51": ("cr38",), "ra15": ("ra25",), "ra25": ("ra15",),
    "lag1": ("lag2",), "lag2": ("lag1", "lag4"), "lag4": ("lag2",),
}


def axes(a: argparse.Namespace) -> None:
    """Карта осей: для каждого узла с фильтром / барьером ≠ 120 ч — PF по годам IS против базы (тот же носитель и выход,
    f = off, барьер 120 ч): Δ PF по годам, «прирост» = Δ > 0 в ≥ 3 годах из 4; плато — сосед по оси с приростом
    (или прирост при ≥ 2 опорных выходах из 3 для осей без соседей по значению). Таблица → axes_<tag>.md / .csv."""
    out = Path(a.out)
    res: Dict = {}
    for tg in a.src.split(","):
        res.update(json.loads((out / f"nodes_{tg}.json").read_text(encoding="utf-8")))
    rows = []
    for nid, m in res.items():
        d = parse_node(nid)
        if d["f"] == "off" and d["bh"] == 120:
            continue
        base = node_id(d["det"], d["tf"], d["sd"], d["ex"], d["st"], d["tp"], 120, "off", d["lim"])
        b = res.get(base)
        if not b or b.get("cls") == "empty" or m.get("cls") == "empty":
            continue
        pf_n = [m["years"][str(y)]["pf"] for y in IS_YEARS]
        pf_b = [b["years"][str(y)]["pf"] for y in IS_YEARS]
        dl = [x - y if np.isfinite(x) and np.isfinite(y) else np.nan for x, y in zip(pf_n, pf_b)]
        rows.append({"det": d["det"], "sd": d["sd"], "exit": f"{d['ex']}:{d['st']}:{d['tp']}", "val": d["f"] if d["f"] != "off" else f"bh{d['bh']}",
                     "pf": pf_n, "dpf": dl, "gain_years": int(sum(1 for x in dl if np.isfinite(x) and x > 0)),
                     "pf26": m["years"]["2026"]["pf"], "pf26_base": b["years"]["2026"]["pf"],
                     "n_min": m["n_min"], "usdt": m["usdt_per_year"], "usdt_base": b["usdt_per_year"], "cls": m["cls"],
                     "ret3": m["ret_cap3"], "dd": m["dd_k2_is"]})
    df = pd.DataFrame(rows)
    if df.empty:
        print("нет узлов с осями")
        return
    gain = {(r.det, r.sd, r.exit, r.val): r.gain_years >= 3 for r in df.itertuples()}
    plat = []
    for r in df.itertuples():
        nb = AXIS_NEIGHBORS.get(r.val, ())
        if nb:
            ok = any(gain.get((r.det, r.sd, r.exit, v), False) for v in nb)
        else:
            ok = sum(gain.get((r.det, r.sd, ex, r.val), False) for ex in df["exit"].unique()) >= 2
        plat.append(bool(ok))
    df["plateau"] = plat
    df["pass_axis"] = (df["gain_years"] >= 3) & df["plateau"]
    df.drop(columns=["pf", "dpf"]).assign(
        pf=[" / ".join(_f(x) for x in p) for p in df["pf"]], dpf=[" / ".join(f"{x:+.2f}" if np.isfinite(x) else "—" for x in p) for p in df["dpf"]]
    ).to_csv(out / f"axes_{a.tag}.csv", index=False)
    md = [f"# Extrema стенд — карта осей `{a.tag}` (источники {a.src}): узел против базы «тот же носитель и выход, без фильтра, барьер 120 ч»\n",
          "Прирост = Δ PF > 0 в году; ✅ ось — прирост в ≥ 3 годах из 4 и плато (сосед по оси с приростом; для осей без соседей по значению — "
          "прирост при ≥ 2 опорных выходах из 3).\n",
          "| носитель | выход | значение | PF 22/23/24/25 | Δ PF 22/23/24/25 | лет + | плато | PF 26 (база) | N мин | USDT/год (база) | DD K2′ | доход/кап ×3 | класс | ось |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    order = {v: i for i, v in enumerate([x for vs in D_AXES.values() for x in vs] + ["bh48", "bh240"])}
    df["_o"] = df["val"].map(lambda v: order.get(v, 999))
    for r in df.sort_values(["det", "sd", "exit", "_o"]).itertuples():
        md.append(f"| {r.det} {r.sd} | {r.exit} | {r.val} | {' / '.join(_f(x) for x in r.pf)} | "
                  f"{' / '.join(f'{x:+.2f}' if np.isfinite(x) else '—' for x in r.dpf)} | {r.gain_years} | {'✓' if r.plateau else '—'} | "
                  f"{_f(r.pf26)} ({_f(r.pf26_base)}) | {r.n_min} | {r.usdt:+.0f} ({r.usdt_base:+.0f}) | {r.dd:.0f} | {100 * r.ret3:+.1f} % | {r.cls} | "
                  f"{'✅' if r.pass_axis else ''} |")
    md.append("")
    md.append("## Сводка: значения осей, прошедшие (прирост ≥ 3 / 4 и плато), по носителю и выходу\n")
    ps = df[df["pass_axis"]]
    for (det, sd), g in ps.groupby(["det", "sd"]):
        md.append(f"- **{det} {sd}:** " + "; ".join(f"{r.val} @ {r.exit} ({' / '.join(_f(x) for x in r.pf)}, {r.usdt:+.0f}/год, N мин {r.n_min}, {r.cls})"
                                                  for r in g.sort_values("_o").itertuples()))
    if ps.empty:
        md.append("- нет ни одного")
    txt = "\n".join(md)
    (out / f"axes_{a.tag}.md").write_text(txt, encoding="utf-8")
    print(f"осей-значений: {len(df)}, прошли: {int(df['pass_axis'].sum())}, классы: {df['cls'].value_counts().to_dict()}")


# ----------------------------------------------------------------------------------------------
# controls — контроли x3 (бриф §3 x3): плацебо (а) случайные входы, (б) случайный фильтр той же доли, (в) ряды, перемешанные
# блоками по 5 дней; сравнение — средний PnL сделки узла по годам и по IS против p95 распределения плацебо
# ----------------------------------------------------------------------------------------------
_CTL: Dict = {}


def rule_after(P: Dict, det: str, sgn: int, t: np.ndarray) -> np.ndarray:
    """Бар подтверждения первого экстремума противоположного вида после бара t (выход «переворот» для случайного входа)."""
    sg = P["sig"][det]
    opp = sg["c"].to_numpy(int)[sg["s"].to_numpy() == -sgn]
    i = np.searchsorted(opp, t, side="right")
    return np.where(i < len(opp), opp[np.minimum(i, max(len(opp) - 1, 0))] if len(opp) else -1, -1)


def sim_random(P: Dict, nd: Dict, ent: np.ndarray, sl_pool: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """PnL сделок узла со входами на произвольных барах ent (контроль (а)): стоп / тейк / барьер / трейлинг узла;
    структурный стоп — дистанция в ATR, выбранная из сделок самого узла; переворот — следующий экстремум против."""
    sgn = nd["sgn"]
    A = signed(P, sgn)
    e_s = A["op"][ent + 1]
    ac = P["atr"][ent]
    st = nd["st"]
    if st == "none":
        S0 = np.full(len(ent), np.nan)
    elif st == "struct":
        S0 = e_s - (rng.choice(sl_pool, size=len(ent)) if len(sl_pool) else np.full(len(ent), 2.0)) * ac
    else:
        S0 = e_s - float(st) * ac
    tpv = float(nd["tp"])
    TP = e_s + tpv * ac if tpv > 0 else np.full(len(ent), np.nan)
    rb = rule_after(P, nd["det"], sgn, ent) if nd["ex"] == "rev" else np.full(len(ent), -1)
    H = int(round(nd["bh"] / TF_HOURS[nd["tf"]])) if nd["bh"] > 0 else 0
    tr = trail_series(P, nd["det"], sgn) if nd["ex"] == "trail" else None
    sim = simulate(A, P["n"], ent, S0, TP, rb, H, tr)
    return pnl_ft(e_s, sim["xpx"])


def node_year_pnl(packs: List[Dict], nd: Dict) -> Tuple[np.ndarray, np.ndarray]:
    """Годы входа и PnL принятых сделок узла (одна позиция на пару + лимит) — для контроля (в)."""
    cands = [node_candidates(P, nd) for P in packs]
    keep = accept(packs, cands, nd["lim"])
    ys, ps = [], []
    for P, c, k in zip(packs, cands, keep):
        if c and k.any():
            ys.append(P["years"][c["t"][k] + 1])
            ps.append(pnl_ft(c["e_s"][k], c["xpx"][k]))
    if not ys:
        return np.zeros(0, int), np.zeros(0)
    return np.concatenate(ys), np.concatenate(ps)


def _shuffle_draw(d: int) -> Dict[str, Dict[str, Tuple[float, int]]]:
    """Один розыгрыш контроля (в): ряды всех пар перемешаны блоками по 5 дней внутри года, узлы пересчитаны целиком."""
    rng = np.random.default_rng(_CTL["seed"] + 7919 * d)
    out: Dict = {}
    for tf, packs in _CTL["packs"].items():
        nds = [nd for nd in _CTL["nodes"] if nd["tf"] == tf]
        dets = {nd["det"] for nd in nds}
        sp = [build_pair(Path("."), P["pair"], tf, dets, df=xc.block_shuffle(P["df"], rng, tf), fund=P["fund"]) for P in packs]
        for nd in nds:
            y, p = node_year_pnl(sp, nd)
            out[nd["id"]] = {str(yy): (float(p[y == yy].sum()), int((y == yy).sum())) for yy in YEARS}
            mi = np.isin(y, IS_YEARS)
            out[nd["id"]]["IS"] = (float(p[mi].sum()), int(mi.sum()))
    return out


def controls(a: argparse.Namespace) -> None:
    import multiprocessing as mp
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [parse_node(x) for x in read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    D = a.draws
    rng = np.random.default_rng(a.seed)
    ykeys = [str(y) for y in YEARS] + ["IS"]
    t0 = time.time()
    packs_by_tf = {tf: [build_pair(data_dir, p, tf, {nd["det"] for nd in nodes if nd["tf"] == tf}) for p in pairs]
                   for tf in sorted({nd["tf"] for nd in nodes})}
    print(f"пакеты: {time.time() - t0:.0f} с", flush=True)
    acc = {nd["id"]: {k: {ky: [np.zeros(D), np.zeros(D)] for ky in ykeys} for k in ("a", "b", "c")} for nd in nodes}
    real: Dict = {}
    for nd in nodes:
        packs = packs_by_tf[nd["tf"]]
        m, tr = run_node(packs, nd, keep_trades=True)
        if tr is None:
            continue
        real[nd["id"]] = {"metrics": {k: m[k] for k in ("cls", "usdt_per_year", "pf_min", "pf_mean", "n_min", "dd_k2_is", "ret_cap3")},
                          "top10": m.get("top10_days_share"), "pairs_pos": m.get("pairs_pos_is")}
        sl_pool = tr.loc[tr["year"].isin(IS_YEARS), "sl_atr"].replace([np.inf, -np.inf], np.nan).dropna().to_numpy(float)
        A = acc[nd["id"]]
        for P in packs:
            ntp = tr[tr["pair"] == P["pair"]]
            yrs = P["years"]
            n = P["n"]
            ok_bar = (np.arange(n) + 1 <= n - 1) & np.isfinite(P["atr"]) & (yrs >= P["fy"])
            # (а) случайные входы той же частоты (пара × год), те же правила выхода
            for y, ne in ntp.groupby("year").size().items():
                pop = np.flatnonzero(ok_bar & (np.concatenate([yrs[1:], [0]]) == y))
                if len(pop) == 0:
                    continue
                smp = rng.choice(pop, size=(D, ne), replace=True).ravel()
                pn = sim_random(P, nd, smp, sl_pool, rng).reshape(D, ne)
                A["a"][str(y)][0] += pn.sum(1)
                A["a"][str(y)][1] += ne
                if y in IS_YEARS:
                    A["a"]["IS"][0] += pn.sum(1)
                    A["a"]["IS"][1] += ne
            # (б) случайный фильтр той же доли: подвыборка нефильтрованных сигналов носителя того же размера по годам
            if nd["f"] != "off":
                base = dict(nd, f="off", id=nd["id"].replace(f"|f={nd['f']}|", "|f=off|"))
                cb = node_candidates(P, base)
                if not cb:
                    continue
                sg = P["sig"][nd["det"]]
                sel = (sg["s"].to_numpy() == nd["sgn"]) & sg["inwin"].to_numpy(bool)
                fm = filter_mask(sg[sel], nd["f"])
                yb = yrs[cb["t"] + 1]
                pnl_b = pnl_ft(cb["e_s"], cb["xpx"])
                for d in range(D):
                    pick = []
                    for y in np.unique(yb):
                        iy = np.flatnonzero(yb == y)
                        k = int(fm[iy].sum())
                        if k:
                            pick.append(rng.choice(iy, size=k, replace=False))
                    if not pick:
                        continue
                    pk = np.sort(np.concatenate(pick))
                    last, kept = -1, []
                    for i in pk:                                   # одна позиция на пару
                        if cb["t"][i] >= last:
                            kept.append(i)
                            last = cb["fbar"][i]
                    kept = np.asarray(kept, dtype=int)
                    for y in YEARS:
                        mm = kept[yb[kept] == y]
                        A["b"][str(y)][0][d] += pnl_b[mm].sum()
                        A["b"][str(y)][1][d] += len(mm)
                    mi = kept[np.isin(yb[kept], IS_YEARS)]
                    A["b"]["IS"][0][d] += pnl_b[mi].sum()
                    A["b"]["IS"][1][d] += len(mi)
        print(f"(а)/(б) {nd['id']}: {time.time() - t0:.0f} с", flush=True)
    # (в) перемешанные блоками ряды — пересчёт узлов целиком, розыгрыши параллельно
    if a.shuffle_draws > 0:
        _CTL.update({"packs": packs_by_tf, "nodes": nodes, "seed": a.seed})
        with mp.get_context("fork").Pool(a.workers) as pool:
            for k, (d, res) in enumerate(zip(range(a.shuffle_draws), pool.imap(_shuffle_draw, range(a.shuffle_draws)))):
                for nid, cells in res.items():
                    for ky, (s, c) in cells.items():
                        acc[nid]["c"][ky][0][d] += s
                        acc[nid]["c"][ky][1][d] += c
                if (k + 1) % 10 == 0:
                    print(f"(в) {k + 1}/{a.shuffle_draws}: {time.time() - t0:.0f} с", flush=True)
    res: Dict = {}
    for nd in nodes:
        if nd["id"] not in real:
            continue
        tr_y = run_node(packs_by_tf[nd["tf"]], nd, keep_trades=True)[1]
        r: Dict = {"real": real[nd["id"]]}
        for ky in ykeys:
            x = tr_y[tr_y["year"].isin(IS_YEARS)]["pnl"] if ky == "IS" else tr_y[tr_y["year"] == int(ky)]["pnl"]
            cell = {"n": int(len(x)), "mean": float(x.mean()) if len(x) else float("nan")}
            for kind in ("a", "b", "c"):
                s, c = acc[nd["id"]][kind][ky]
                okc = c > 0
                if okc.sum() < max(10, (a.shuffle_draws if kind == "c" else D) // 2):
                    continue
                mv = s[okc] / c[okc]
                cell[kind] = {"p50": float(np.quantile(mv, 0.5)), "p95": float(np.quantile(mv, 0.95)),
                              "gt95": bool(len(x) and cell["mean"] > np.quantile(mv, 0.95)),
                              "lt50": bool(len(x) and cell["mean"] < np.quantile(mv, 0.5))}
            r[ky] = cell
        for kind in ("a", "b", "c"):
            r[f"{kind}_years_gt95"] = int(sum(r[str(y)].get(kind, {}).get("gt95", False) for y in IS_YEARS))
            r[f"{kind}_is_gt95"] = bool(r["IS"].get(kind, {}).get("gt95", False))
        res[nd["id"]] = r
    (out / f"controls_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Extrema стенд — контроли x3 `{a.tag}`: средний PnL сделки (USDT) по годам против p50 / p95 плацебо "
          f"(а) случайные входы ({D}), (б) случайный фильтр той же доли ({D}), (в) ряды, перемешанные блоками 5 дней ({a.shuffle_draws})\n",
          "| узел | год | N | средний | (а) p50 / p95 | (б) p50 / p95 | (в) p50 / p95 |", "|---|---|---|---|---|---|---|"]
    for nid, r in res.items():
        for ky in ykeys:
            c = r[ky]
            cells = []
            for kind in ("a", "b", "c"):
                q = c.get(kind)
                cells.append("—" if not q else f"{q['p50']:+.2f} / {q['p95']:+.2f}{' ✅' if q['gt95'] else (' ⚠️<p50' if q['lt50'] else '')}")
            md.append(f"| `{nid}` | {ky} | {c['n']} | {c['mean']:+.2f} | " + " | ".join(cells) + " |")
        md.append(f"| `{nid}` | итог | | | ≥ p95 лет {r['a_years_gt95']}/4, IS {'✅' if r['a_is_gt95'] else '✗'} | "
                  f"≥ p95 лет {r['b_years_gt95']}/4, IS {'✅' if r['b_is_gt95'] else '✗'} | ≥ p95 лет {r['c_years_gt95']}/4, IS {'✅' if r['c_is_gt95'] else '✗'} |")
    (out / f"controls_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"готово: контроли {len(res)} узлов, {time.time() - t0:.0f} с", flush=True)


DET_NEIGHBORS: Dict[str, Tuple[str, ...]] = {"zz20hl": ("zz15hl", "zz30hl"), "zz15hl": ("zz20hl",), "zz30hl": ("zz20hl",),
                                             "ext6": ("ext12",), "ext12": ("ext6",)}
CLS_RANK = {"A": 2, "B": 1}


def value_neighbors(f: str) -> List[str]:
    """Узлы-соседи по значениям фильтров: каждое значение по очереди заменяется соседним по оси (AXIS_NEIGHBORS)."""
    if f == "off":
        return []
    vals = f.split("+")
    out = []
    for i, v in enumerate(vals):
        for nb in AXIS_NEIGHBORS.get(v, ()):
            out.append("+".join(vals[:i] + [nb] + vals[i + 1:]))
    return out


def cands(a: argparse.Namespace) -> None:
    """Кандидаты: узлы класса A / B (2h) с плато по значениям фильтров (каждый посчитанный сосед по оси — тоже ≥ B; оси без
    соседей по значению — без проверки, плато по ним и по стопу / тейку / барьеру — x3). Пишет cands_<tag>.md / .csv и список
    узлов переноса x2b (тот же узел на 4h и на соседних детекторах 2h; лимит портфеля 10 / 5 — на --top_lim лучших по USDT / год)."""
    out = Path(a.out)
    res: Dict = {}
    for tg in a.src.split(","):
        res.update(json.loads((out / f"nodes_{tg}.json").read_text(encoding="utf-8")))
    rows = []
    for nid, m in res.items():
        d = parse_node(nid)
        if d["tf"] != "2h" or d["lim"] != 0 or m.get("cls") not in CLS_RANK:
            continue
        nbs = [node_id(d["det"], d["tf"], d["sd"], d["ex"], d["st"], d["tp"], d["bh"], f, 0) for f in value_neighbors(d["f"])]
        seen = [x for x in nbs if x in res]
        okn = [x for x in seen if res[x].get("cls") in CLS_RANK]
        Y = m["years"]
        rows.append({"node": nid, "det": d["det"], "sd": d["sd"], "exit": f"{d['ex']}:{d['st']}:{d['tp']}", "f": d["f"], "bh": d["bh"],
                     "cls": m["cls"], "pf": " / ".join(_f(Y[str(y)]["pf"]) for y in IS_YEARS), "pf26": Y["2026"]["pf"],
                     "pf_min": m["pf_min"], "pf_mean": m["pf_mean"], "n_min": m["n_min"], "usdt": m["usdt_per_year"],
                     "dd": m["dd_k2_is"], "ret3": m["ret_cap3"], "ret5": m["ret_cap5"], "sum26": Y["2026"]["sum"],
                     "nb_seen": len(seen), "nb_ok": len(okn), "plateau": len(seen) > 0 and len(seen) == len(okn),
                     "no_nb": len(seen) == 0,
                     "top10": m.get("top10_days_share", float("nan")), "pairs_pos": "/".join(map(str, m.get("pairs_pos_is", [0, 0])))})
    df = pd.DataFrame(rows)
    if df.empty:
        print("кандидатов нет")
        (out / f"cands_{a.tag}.md").write_text("кандидатов нет\n", encoding="utf-8")
        return
    df = df.sort_values(["cls", "plateau", "usdt"], ascending=[True, False, False])
    df.to_csv(out / f"cands_{a.tag}.csv", index=False)
    md = [f"# Extrema стенд — кандидаты `{a.tag}` (источники {a.src}): класс A / B, плато по значениям фильтров\n",
          "| узел | класс | PF 22/23/24/25 | PF 26 | N мин | USDT/год | Σ 26 | DD K2′ | доход/кап ×3 · ×5 | соседей ≥ B / посчитано | плато | топ-10 дней | пар Σ>0 |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in df.itertuples():
        md.append(f"| `{r.node}` | {r.cls} | {r.pf} | {_f(r.pf26)} | {r.n_min} | {r.usdt:+.0f} | {r.sum26:+.0f} | {r.dd:.0f} | "
                  f"{100 * r.ret3:+.1f} % · {100 * r.ret5:+.1f} % | {r.nb_ok}/{r.nb_seen} | {'—' if r.no_nb else ('✓' if r.plateau else '✗')} | "
                  f"{_f(r.top10)} | {r.pairs_pos} |")
    md.append("\n«—» в плато — у значений узла нет соседей по значению (D3 / D7 / D8, без фильтра): плато по выходам / стопам / детектору — x3.")
    (out / f"cands_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    # перенос x2b: кандидаты с плато или без соседей по значению (или все B, если --all)
    sel = df if a.all else df[df["plateau"] | df["no_nb"]]
    ids: List[str] = []
    for r in sel.itertuples():
        d = parse_node(r.node)
        ids.append(node_id(d["det"], "4h", d["sd"], d["ex"], d["st"], d["tp"], d["bh"], d["f"], 0))
        for nb in DET_NEIGHBORS.get(d["det"], ()):
            ids.append(node_id(nb, "2h", d["sd"], d["ex"], d["st"], d["tp"], d["bh"], d["f"], 0))
    for r in sel.sort_values("usdt", ascending=False).head(a.top_lim).itertuples():
        d = parse_node(r.node)
        for lim in (10, 5):
            ids.append(node_id(d["det"], "2h", d["sd"], d["ex"], d["st"], d["tp"], d["bh"], d["f"], lim))
    ids = [x for x in dict.fromkeys(ids) if x not in res]
    Path(out / f"nodes_{a.tag}_transfer.txt").write_text("\n".join(ids) + "\n", encoding="utf-8")
    print(f"кандидатов: {len(df)} (A {int((df['cls'] == 'A').sum())}, B {int((df['cls'] == 'B').sum())}), с плато {int(df['plateau'].sum())}, "
          f"без соседей {int(df['no_nb'].sum())}; "
          f"узлов переноса: {len(ids)}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema_Swing цикл 2 — денежный стенд")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("regress")
    r.add_argument("--data", required=True)
    r.add_argument("--legs", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pairs", default="")
    g = sp.add_parser("gen")
    g.add_argument("--set", required=True)
    g.add_argument("--file", required=True)
    g.add_argument("--refs", default="rev:2:0;take:2:4", help="опорные выходы x1b: ex:st:tp через ;")
    g.add_argument("--axes", default="", help="x2a: axes_<tag>.csv карты осей x1")
    g.add_argument("--src", default="", help="x3p: файл узлов-кандидатов")
    s = sp.add_parser("sweep")
    s.add_argument("--data", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--tag", required=True)
    s.add_argument("--nodes", required=True)
    s.add_argument("--pairs", default="")
    s.add_argument("--cut_days", type=int, default=0)
    s.add_argument("--save", default="", help="узлы для trades_<tag>.parquet: all или @файл / список через ;")
    rp = sp.add_parser("report")
    rp.add_argument("--out", required=True)
    rp.add_argument("--tag", required=True)
    rp.add_argument("--pairs_for", default="")
    ax = sp.add_parser("axes")
    ax.add_argument("--out", required=True)
    ax.add_argument("--tag", required=True)
    ax.add_argument("--src", required=True, help="теги nodes_<tag>.json через запятую (база и оси)")
    cd = sp.add_parser("cands")
    cd.add_argument("--out", required=True)
    cd.add_argument("--tag", required=True)
    cd.add_argument("--src", required=True)
    cd.add_argument("--top_lim", type=int, default=4)
    cd.add_argument("--all", action="store_true", help="перенос для всех B, не только с плато")
    ct = sp.add_parser("controls")
    ct.add_argument("--data", required=True)
    ct.add_argument("--out", required=True)
    ct.add_argument("--tag", required=True)
    ct.add_argument("--nodes", required=True)
    ct.add_argument("--pairs", default="")
    ct.add_argument("--draws", type=int, default=200)
    ct.add_argument("--shuffle_draws", type=int, default=200)
    ct.add_argument("--workers", type=int, default=2)
    ct.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    {"regress": regress, "gen": gen, "sweep": sweep, "report": report, "axes": axes, "cands": cands,
     "controls": controls}[a.cmd](a)


if __name__ == "__main__":
    main()
