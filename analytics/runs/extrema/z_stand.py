#!/usr/bin/env python3
"""
Extrema_Swing цикл 3 — денежный стенд сетапов Z1–Z7 (бриф `agent/factory/briefs/Extrema_Swing_v3_2026-10.md` §2 z1–z2;
журнал `user-data-ai/strategies/Extrema_Swing_Research.md` §1a.4). Сигналы — `analytics/signals/extrema_core.z_detect` (одна точка
истины для стенда и движка); исполнение, одна позиция на пару, лимит портфеля, эквити K2′ — функции стенда цикла 2
`analytics/runs/extrema/extrema_stand.py` (`simulate`, `accept`, `add_equity`, `pnl_ft`, `trail_series`; паспорт — журнал §6 x0);
метрики и классы — `analytics/runs/ici/ici_stand.node_metrics`.

Исполнение (как цикл 2): вход open[t + 1] после бара триггера t; стоп / тейк по high / low баров удержания (открытие за уровнем →
open, оба в баре → стоп); выход по правилу — open следующего бара; барьер bh часов; комиссия 0.06 % на номинал входа и выхода;
стейк 100 × плечо 3. Стоп st: struct — структурный стоп детектора (экстремум окна сетапа + 0.5 ATR), k — k ATR14[t] от входа;
сигнал, у которого цена входа уже за стопом (R ≤ 0), не торгуется (счётчик `skipped_r0`). Выход tp: r2 / r3 — тейк 2R / 3R от
фактического начального стопа; sup — «до следующей опоры» (min low 20 дней на баре триггера; если не дальше входа — без тейка);
imp — высота импульса от цены входа (Z5); fneut — выход по закрытию бара, на котором последняя ставка фандинга ≤ 0.01 % (Z2);
trail — стоп переносится за каждый новый подтверждённый максимум ZigZag 2 ATR (+ 0.5 ATR; для шорта; зеркало — минимум);
none — только стоп и барьер.

Узел — строка `z=Z1|v=ref|tf=2h|sd=S|st=struct|tp=r2|bh=240|lim=0` (v — вариант `extrema_core.z_var_key`; sd S — шорт, L — зеркало-лонг Z1).

Команды: gen (списки узлов ступеней), sweep (узлы → nodes_<tag>.json [+ trades_<tag>.parquet]), report (таблица + пара × год).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import extrema_stand as es  # noqa: E402
from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.runs.ici.ici_stand import node_metrics, timeline  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402

NODE_KEYS = ("z", "v", "tf", "sd", "st", "tp", "bh", "lim")
# цикл 5 (бриф v5 §7): необязательные ключи слоёв — в строке узла только при значении ≠ off (id узлов циклов 3–4 не меняются)
OPT_KEYS: Dict[str, str] = {"ix": "off", "sz": "off"}
TP_KINDS = ("r2", "r3", "sup", "imp", "fneut", "trail", "none",
            # цикл 5 (бриф v5 §2): выходы E1–E6 и супертренд; составной выход — «первый сработавший» через «+» (tp=r2+st10_3)
            "e1", "e1t", "e2_50", "e2_100", "e3", "e3f", "st10_3", "st20_5", "st4h", "p1r", "p2rt", "rev", "revh")
TP_LEVEL = ("r2", "r3", "sup", "imp")                                  # уровни-тейки от входа (постоянные на сделку)
TP_LEVEL_SER = tuple(xc.X_E2_MA)                                       # уровень-ряд по барам (E2 «цель — младшая средняя»)
TP_RULE = ("fneut",) + xc.X_RULES                                      # выход по закрытию бара → open следующего
TP_PART = ("p1r", "p2rt")                                              # частичный выход (E5): две полупозиции
IS_YEARS = es.IS_YEARS
YEARS = es.YEARS
HTF_SRC_TF = "2h"                      # источник старших ТФ для ТФ входа ≠ 2h (история с 2020, #44) — как `z_events.HTF_SRC_TF`


def hbars(hours: int, tf: str) -> int:
    """Часы → бары ТФ (`mr_core.BARS_PER_DAY`, #43)."""
    return int(round(hours * mc.bars_per_day(tf) / 24))


def z_timeline(tf: str) -> pd.DatetimeIndex:
    """Сетка эквити ТФ (как `ici_stand.timeline`; минутные ТФ — частота «min»)."""
    return timeline(tf[:-1] + "min" if tf.endswith("m") else tf)


def node_id(z: str, v: str = "ref", tf: str = "2h", sd: str = "S", st: str = "struct", tp: str = "r2", bh: int = 240,
            lim: int = 0, ix: str = "off", sz: str = "off") -> str:
    """Каноническая строка узла (вариант приводится к `z_var_key`; ix / sz — только при значении ≠ off)."""
    s = f"z={z}|v={xc.z_var_key(z, v)}|tf={tf}|sd={sd}|st={st}|tp={tp}|bh={int(bh)}|lim={int(lim)}"
    for k, val in (("ix", ix), ("sz", sz)):
        if val != OPT_KEYS[k]:
            s += f"|{k}={val}"
    return s


def parse_node(nid: str) -> Dict:
    d = dict(x.split("=", 1) for x in nid.split("|"))
    assert set(NODE_KEYS) <= set(d) <= set(NODE_KEYS) | set(OPT_KEYS), f"узел: {nid}"
    for k, dv in OPT_KEYS.items():
        d.setdefault(k, dv)
    d["bh"], d["lim"] = int(d["bh"]), int(d["lim"])
    d["sgn"] = 1 if d["sd"] == "L" else -1
    d["id"] = nid
    comps = d["tp"].split("+")
    d["tp_comps"] = comps
    assert d["z"] in xc.Z_SETUPS and all(c in TP_KINDS for c in comps) and d["tf"] in mc.BARS_PER_DAY, nid
    assert len(comps) == len(set(comps)) and len(comps) <= 3, f"составной выход: {nid}"
    assert sum(c in TP_PART for c in comps) <= 1 and sum(c in TP_LEVEL_SER for c in comps) <= 1, nid
    assert not any(c in TP_PART for c in comps) or all(c in TP_PART or c in TP_RULE for c in comps), \
        f"частичный выход — только с правилами-закрытиями: {nid}"
    assert ("none" not in comps or len(comps) == 1), nid
    assert d["sd"] == "S" or d["z"] == "Z1", f"лонг — только зеркало Z1: {nid}"
    assert all(c in ("r2", "r3", "sup", "imp", "fneut", "trail", "none") for c in comps) or d["z"] == "Z1", \
        f"выходы цикла 5 — только Z1: {nid}"
    xc.z_params(d["z"], d["v"])
    return d


def build_pair_z(data_dir: Path, pair: str, tf: str, df: pd.DataFrame | None = None, fund_raw: pd.DataFrame | None = None,
                 cut_days: int = 0) -> Dict:
    """Пакет пары × ТФ с полями пакета стенда цикла 2, нужными исполнению (`extrema_stand.signed / accept / add_equity /
    trail_series`): ряды, ZigZag 2 ATR (hl) для трейлинга в формате `signal_table` (c, s, a_px, atr_c), сетка эквити — и контекст
    детекторов Z. Без признаков фильтров цикла 2 (ранг волы и т. п. не нужны) — быстрее для контроля (в). df / fund_raw —
    готовый ряд (контроль (в): перемешанные ряды) и фандинг; cut_days — джиттер старта данных."""
    htf_df = None
    if df is None:
        df = load_pair(data_dir, pair, tf)
        if tf != HTF_SRC_TF:
            htf_df = load_pair(data_dir, pair, HTF_SRC_TF)
        if cut_days > 0:
            df = df[df.index >= df.index[0] + pd.Timedelta(days=cut_days)]
            htf_df = None if htf_df is None else htf_df[htf_df.index >= htf_df.index[0] + pd.Timedelta(days=cut_days)]
        fp = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
        fund_raw = pd.read_feather(fp) if fp.exists() else None
    zc = xc.z_context(df, tf, fund_raw, htf_df)
    n = len(df)
    piv = xc.pivots_zigzag(df, 2.0, "hl", zc["atr"])
    conf = piv["conf_idx"].to_numpy(int)
    sig = pd.DataFrame({"c": conf, "s": -piv["kind"].to_numpy(int), "a_px": piv["price"].to_numpy(float), "atr_c": zc["atr"][conf]})
    tl = z_timeline(tf)
    pos = np.searchsorted(tl.values, df.index.values)
    ok = (pos < len(tl)) & (tl.values[np.minimum(pos, len(tl) - 1)] == df.index.values)
    return {"pair": pair, "tf": tf, "n": n, "index": df.index, "t_ns": df.index.values.astype("datetime64[ns]").astype(np.int64),
            "years": df.index.year.to_numpy(), "o": zc["o"], "h": zc["h"], "l": zc["l"], "cl": zc["c"], "atr": zc["atr"],
            "sig": {"zz20hl": sig}, "tl_pos": pos, "tl_ok": ok, "trail": {}, "fy": es.first_year(pair), "df": df, "zc": zc,
            "fund_raw": fund_raw}


def next_true(mask: np.ndarray) -> np.ndarray:
    """nt[k] — первый бар ≥ k с mask True (−1 — нет)."""
    n = len(mask)
    idx = np.where(mask, np.arange(n), n)
    nt = np.minimum.accumulate(idx[::-1])[::-1]
    return np.where(nt < n, nt, -1)


def node_candidates(P: Dict, nd: Dict, rb_over: np.ndarray | None = None) -> Dict[str, np.ndarray]:
    """Все сделки узла по паре (до одной позиции на пару и лимита портфеля).
    Цикл 5: ev — бар первого срабатывания проверяемого выхода (правила-закрытия; касание цели E2 у сделок, где она действует;
    касание уровня частичного выхода 1R / 2R в пределах барьера; −1 — нет). rb_over (контроль (а) e2 «случайный выход того же
    возраста») — проверяемый выход заменён принудительным выходом на закрытии бара rb_over (open следующего; −1 — нет): правила
    узла и цель E2 снимаются (у сделок без цели E2 остаётся тейк 2R); у частичного выхода по rb_over закрывается полупозиция A
    (p1r — со следующего бара стоп второй в безубыток), правила составного частичного выхода остаются."""
    ent = node_entries(P, nd)
    if not ent:
        return {}
    return node_exec(P, nd, ent["c"], ent["e_s"], ent["S0"], ent["atr"], ent["d"], ent["skipped"], rb_over)


def node_entries(P: Dict, nd: Dict) -> Dict:
    """Входы узла по паре: бары сигнала c (вход open[c + 1]), знаковая цена входа, начальный стоп, ATR14 бара сигнала, ряды
    детектора; сигналы с ценой входа за стопом (R ≤ 0) отброшены (счётчик skipped)."""
    zc, n, sgn = P["zc"], P["n"], nd["sgn"]
    d = xc.z_detect(zc, nd["z"], nd["v"], sgn)
    years = P["years"]
    c = np.flatnonzero(d["trig"])
    c = c[(years[c] >= P["fy"]) & (years[c] <= YEARS[-1]) & (c + 1 <= n - 1)]
    if len(c) == 0:
        return {}
    A = es.signed(P, sgn)
    e_s = A["op"][c + 1]
    ac = P["atr"][c]
    S0 = d["stop_s"][c] if nd["st"] == "struct" else e_s - float(nd["st"]) * ac
    ok = np.isfinite(S0) & (e_s - S0 > 0) & np.isfinite(ac)
    skipped = int((~ok).sum())
    c, e_s, ac, S0 = c[ok], e_s[ok], ac[ok], S0[ok]
    if len(c) == 0:
        return {}
    return {"c": c, "e_s": e_s, "S0": S0, "atr": ac, "d": d, "skipped": skipped}


def node_exec(P: Dict, nd: Dict, c: np.ndarray, e_s: np.ndarray, S0: np.ndarray, ac: np.ndarray, d: Dict | None, skipped: int,
              rb_over: np.ndarray | None = None) -> Dict[str, np.ndarray]:
    """Исполнение выхода узла на барах пакета P для входов open[c + 1] со знаковой ценой e_s и стопом S0 (цикл 5, слой «интра»:
    пакет младшего ТФ и входы, перенесённые с ТФ входа; барьер — в барах ТФ пакета). Описание выходов — `node_candidates`."""
    n, sgn, zc = P["n"], nd["sgn"], P["zc"]
    A = es.signed(P, sgn)
    R = e_s - S0
    comps = nd["tp_comps"]
    TP = np.full(len(c), np.nan)
    for comp in comps:                                                # ближний из уровней-тейков (первый сработавший)
        if comp in ("r2", "r3"):
            lv = e_s + float(comp[1]) * R
        elif comp == "sup":
            sup = d["sup_s"][c]
            lv = np.where(sup > e_s, sup, np.nan)
        elif comp == "imp":
            lv = e_s + d["imp"][c]
        else:
            continue
        TP = np.fmin(TP, lv)
    tp_ser, e2v = None, None
    for comp in comps:                                                # E2: цель — младшая средняя 4h, иначе тейк 2R
        if comp in TP_LEVEL_SER:
            ser = xc.z_exit_level(zc, comp, sgn)
            with np.errstate(invalid="ignore"):
                e2v = ser[c + 1] > e_s
            TP = np.where(e2v, TP, np.fmin(TP, e_s + 2.0 * R))
            tp_ser = (ser, e2v)
    rule_bar = _rule_bar(P, nd, c)
    H = hbars(nd["bh"], nd["tf"]) if nd["bh"] > 0 else 0
    part = next((x for x in comps if x in TP_PART), None)
    base = {"t": c, "e_s": e_s, "S0": S0, "atr": ac, "skipped_r0": skipped}
    if any(x in xc.X_RULES or x in TP_LEVEL_SER or x in TP_PART for x in comps):
        ev = rule_bar.copy() if part is None else np.full(len(c), -1)
        if e2v is not None:
            comp = next(x for x in comps if x in TP_LEVEL_SER)
            cache = P.setdefault("_nt", {})
            if ("touch", comp, sgn) not in cache:
                with np.errstate(invalid="ignore"):
                    cache[("touch", comp, sgn)] = next_true(A["hi"] >= tp_ser[0])
            ev = _min_bar(ev, np.where(e2v, cache[("touch", comp, sgn)][c + 1], -1))
        if part is not None:
            st_ = es.simulate(A, n, c, np.full(len(c), -np.inf), e_s + (1.0 if part == "p1r" else 2.0) * R, np.full(len(c), -1), H)
            ev = np.where(st_["why"] == 1, st_["fbar"], -1)
        base["ev"] = ev
    if part is None:
        trail = es.trail_series(P, "zz20hl", sgn) if "trail" in comps else None
        if rb_over is not None:
            rule_bar, tp_ser = rb_over, None
        sim = es.simulate(A, n, c, S0, TP, rule_bar, H, trail, tp_ser)
        out = dict(base, fbar=sim["fbar"], xpx=sim["xpx"], why=sim["why"], TP=TP)
        if e2v is not None:
            out["e2v"] = e2v
        return out
    # E5 частичный выход: полупозиция A — тейк 1R (p1r) / 2R (p2rt); полупозиция B — p1r: после касания 1R стоп в безубыток
    # (со следующего бара), тейк 2R; p2rt: трейлинг ZigZag 2 ATR от входа без тейка. Правила-закрытия и барьер — у обеих
    lvl_a = e_s + (1.0 if part == "p1r" else 2.0) * R
    if rb_over is None:
        sa = es.simulate(A, n, c, S0, lvl_a, rule_bar, H)
        sa_b = sa
    else:                                                             # контроль (а): A закрывается по rb_over (open следующего бара)
        sa = es.simulate(A, n, c, S0, np.full(len(c), np.nan), _min_bar(rule_bar, rb_over), H)
        cut = (sa["why"] == 2) & (rb_over >= 0) & (sa["fbar"] == rb_over + 1) & ((rule_bar < 0) | (rb_over < rule_bar))
        sa_b = {"fbar": np.where(cut, rb_over, sa["fbar"]), "xpx": sa["xpx"], "why": np.where(cut, 1, sa["why"]).astype(np.int8)}
    if part == "p2rt":
        sb = es.simulate(A, n, c, S0, np.full(len(c), np.nan), rule_bar, H, es.trail_series(P, "zz20hl", sgn))
    else:
        sb = _p1r_rest(A, n, c, e_s, R, rule_bar, H, sa_b)
    return dict(base, fbar=np.maximum(sa["fbar"], sb["fbar"]), xpx=sb["xpx"], why=sb["why"], TP=e_s + 2.0 * R,
                part={"fbar_a": sa["fbar"], "xpx_a": sa["xpx"], "why_a": sa["why"], "fbar_b": sb["fbar"]})


def _min_bar(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Поэлементно ранний из двух баров срабатывания (−1 — нет)."""
    return np.where(a < 0, b, np.where(b < 0, a, np.minimum(a, b)))


def _rule_bar(P: Dict, nd: Dict, c: np.ndarray) -> np.ndarray:
    """Первый бар закрытия ≥ бара входа, на котором срабатывает одно из правил-закрытий узла (−1 — нет); ряды next_true — в кэше пакета."""
    rb = np.full(len(c), -1)
    zc = P["zc"]
    cache = P.setdefault("_nt", {})
    for comp in nd["tp_comps"]:
        if comp not in TP_RULE:
            continue
        key = (comp, nd["z"], nd["v"], nd["sgn"])
        if key not in cache:
            if comp == "fneut":
                with np.errstate(invalid="ignore"):
                    cache[key] = next_true(zc["fund"] <= xc.Z_FUND_NEUTRAL)
            else:
                cache[key] = next_true(xc.z_exit_cond(zc, comp, xc.z_params(nd["z"], nd["v"]), nd["sgn"]))
        f = cache[key][c + 1]
        rb = np.where(rb < 0, f, np.where(f < 0, rb, np.minimum(rb, f)))
    return rb


def _p1r_rest(A: Dict[str, np.ndarray], n: int, c: np.ndarray, e_s: np.ndarray, R: np.ndarray, rule_bar: np.ndarray, H: int,
              sa: Dict[str, np.ndarray]) -> Dict[str, np.ndarray]:
    """Вторая полупозиция E5 p1r. До касания 1R она идёт вместе с первой (тот же стоп, правила, барьер — выход тот же). Если первая
    закрыта тейком 1R на баре kA: на том же баре — тейк 2R, если high дошёл (уровень бара, открытие за уровнем → open); иначе правило
    / барьер на закрытии kA → open kA + 1; иначе с бара kA + 1 — стоп в безубыток (цена входа; причина 5 «стоп перенесён»), тейк 2R,
    те же правила, остаток барьера."""
    op, hi, cl = A["op"], A["hi"], A["cl"]
    fb, xp, wy = sa["fbar"].copy(), sa["xpx"].copy(), sa["why"].copy()
    tk = np.flatnonzero(sa["why"] == 1)
    if len(tk) == 0:
        return {"fbar": fb, "xpx": xp, "why": wy}
    kA = sa["fbar"][tk]
    TP2 = e_s[tk] + 2.0 * R[tk]
    e = c[tk] + 1
    hit2 = hi[kA] >= TP2
    last = kA + 1 > n - 1
    rb = rule_bar[tk]
    k1 = np.minimum(kA + 1, n - 1)
    i1 = hit2
    fb[tk[i1]], xp[tk[i1]], wy[tk[i1]] = kA[i1], np.maximum(op[kA[i1]], TP2[i1]), 1
    i2 = ~hit2 & last
    fb[tk[i2]], xp[tk[i2]], wy[tk[i2]] = kA[i2], cl[kA[i2]], 4
    rest = ~hit2 & ~last
    i3 = rest & (rb == kA)
    fb[tk[i3]], xp[tk[i3]], wy[tk[i3]] = k1[i3], op[k1[i3]], 2
    i4 = rest & ~i3 & (H > 0) & (kA == e + H - 1)
    fb[tk[i4]], xp[tk[i4]], wy[tk[i4]] = k1[i4], op[k1[i4]], 3
    i5 = rest & ~i3 & ~i4
    if i5.any():
        H2 = (e + H - (kA + 1))[i5] if H > 0 else np.zeros(int(i5.sum()), dtype=np.int64)
        s2 = es.simulate(A, n, kA[i5], e_s[tk][i5], TP2[i5], rb[i5], H2)
        w2 = np.where(s2["why"] == 0, 5, s2["why"]).astype(np.int8)
        fb[tk[i5]], xp[tk[i5]], wy[tk[i5]] = s2["fbar"], s2["xpx"], w2
    return {"fbar": fb, "xpx": xp, "why": wy}


def cand_pnl(c: Dict, k: np.ndarray) -> np.ndarray:
    """PnL принятых сделок кандидатов (USDT): частичный выход — сумма полупозиций; сайзинг — множитель стейка `w`."""
    if "part" in c:
        pnl = 0.5 * (es.pnl_ft(c["e_s"][k], c["part"]["xpx_a"][k]) + es.pnl_ft(c["e_s"][k], c["xpx"][k]))
    else:
        pnl = es.pnl_ft(c["e_s"][k], c["xpx"][k])
    return pnl * c["w"][k] if "w" in c else pnl


def _trade_part(P: Dict, nd: Dict, c: Dict, k: np.ndarray, eq: Dict[str, np.ndarray]) -> pd.DataFrame:
    """Принятые сделки узла по паре: вклад в эквити узла и таблица сделок."""
    t, fb, xp, e_s, S0 = c["t"][k], c["fbar"][k], c["xpx"][k], c["e_s"][k], c["S0"][k]
    w = c["w"][k] if "w" in c else None
    extra: Dict[str, np.ndarray] = {}
    if "part" in c:
        pa = c["part"]
        fa, xa, fbb = pa["fbar_a"][k], pa["xpx_a"][k], pa["fbar_b"][k]
        wh = 0.5 * (np.ones(len(t)) if w is None else w)
        p_a, p_b = wh * es.pnl_ft(e_s, xa), wh * es.pnl_ft(e_s, xp)
        es.add_equity(eq, P, nd["sgn"], t, fa, e_s, p_a, wh)
        es.add_equity(eq, P, nd["sgn"], t, fbb, e_s, p_b, wh)
        pnl = p_a + p_b
        r_mult = (0.5 * (xa + xp) - e_s) / (e_s - S0)
        extra = {"why_a": pa["why_a"][k], "bars_a": fa - (t + 1), "exit_a": np.abs(xa)}
    else:
        pnl = es.pnl_ft(e_s, xp) if w is None else w * es.pnl_ft(e_s, xp)
        es.add_equity(eq, P, nd["sgn"], t, fb, e_s, pnl, w)
        r_mult = (xp - e_s) / (e_s - S0)
    if "e2v" in c:
        extra["e2v"] = c["e2v"][k]
    if w is not None:
        extra["w"] = w
    return pd.DataFrame({
        "pair": P["pair"], "t": t, "year": P["years"][t + 1], "entry_time": P["index"][t + 1], "exit_time": P["index"][fb],
        "entry": np.abs(e_s), "exit": np.abs(xp), "pnl": pnl, "why": c["why"][k], "bars": fb - (t + 1),
        "sl_atr": (e_s - S0) / c["atr"][k], "tp_atr": (c["TP"][k] - e_s) / c["atr"][k], "r_mult": r_mult, **extra})


def _new_eq(tf: str) -> Dict[str, np.ndarray]:
    tl = z_timeline(tf)
    return {"real": np.zeros(len(tl)), "unrl": np.zeros(len(tl)), "open": np.zeros(len(tl))}


def run_node(packs: List[Dict], nd: Dict, keep_trades: bool = False) -> Tuple[Dict, pd.DataFrame | None]:
    """Узел по всем парам: кандидаты → одна позиция на пару + лимит → метрики и пара × год (как `extrema_stand.run_node`)."""
    cands = [node_candidates(P, nd) for P in packs]
    keep = es.accept(packs, cands, nd["lim"])
    eq = _new_eq(nd["tf"])
    parts = [_trade_part(P, nd, c, k, eq) for P, c, k in zip(packs, cands, keep) if c and k.any()]
    skipped = int(sum(c.get("skipped_r0", 0) for c in cands if c))
    return _finalize(parts, eq, skipped, nd, keep_trades)


def _finalize(parts: List[pd.DataFrame], eq: Dict[str, np.ndarray], skipped: int, nd: Dict,
              keep_trades: bool) -> Tuple[Dict, pd.DataFrame | None]:
    """Метрики узла по сделкам всех пар (`ici_stand.node_metrics`) + выходы, R, доля 10 лучших дней, пара × год."""
    tl = z_timeline(nd["tf"])
    tr = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["pair", "year", "pnl"])
    if tr.empty:
        return {"cls": "empty", "skipped_r0": skipped}, None
    m = node_metrics(tr, eq, tl)
    isx = tr[tr["year"].isin(IS_YEARS)]
    m["why"] = {es.REASONS[int(k)]: round(float(v), 3) for k, v in isx["why"].value_counts(normalize=True).items()}
    m["bars_mean"] = float(isx["bars"].mean()) if len(isx) else float("nan")
    m["r_mean"] = float(isx["r_mult"].mean()) if len(isx) else float("nan")
    m["sl_atr_mean"] = float(isx["sl_atr"].mean()) if len(isx) else float("nan")
    m["max_open"] = int(eq["open"].max())
    m["skipped_r0"] = skipped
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
# gen — списки узлов (пре-регистрация в журнале §6 до прогона)
# ----------------------------------------------------------------------------------------------
Z1_MS = ("e50d", "e200d", "e50_4h", "e200_4h")


def gen(a: argparse.Namespace) -> None:
    ids: List[str] = []
    if a.set == "z1a":
        # Z1 шорт: на каждой из 4 средних — опорный узел + по одной оси от опорного (тип ретеста 2, триггер 2, объём 1, стоп 1,
        # тейк / выход 3, барьер 2) = 12; + ТФ режима ≠ ТФ средней 2; + дословное правило «последнее закрытие ниже обеих» 2
        for M in Z1_MS:
            ids.append(node_id("Z1", f"M:{M}"))
            for v in ("rt:any", "rt:fake", "tr:b", "tr:c", "vol:1"):
                ids.append(node_id("Z1", f"M:{M},{v}"))
            ids.append(node_id("Z1", f"M:{M}", st="2"))
            for tp in ("r3", "sup", "trail"):
                ids.append(node_id("Z1", f"M:{M}", tp=tp))
            for bh in (120, 480):
                ids.append(node_id("Z1", f"M:{M}", bh=bh))
        ids.append(node_id("Z1", "M:e50d,rg:4h"))
        ids.append(node_id("Z1", "M:e50_4h,rg:1d"))
        ids.append(node_id("Z1", "M:e50d,rl:lit"))
        ids.append(node_id("Z1", "M:e200d,rl:lit"))
    elif a.set == "z1m":
        # контроль: зеркальный лонг (Golden Cross, ретест сверху) — 4 средних × {опорный, любой ретест} + e50d × {триггер (б), трейлинг}
        for M in Z1_MS:
            ids.append(node_id("Z1", f"M:{M}", sd="L"))
            ids.append(node_id("Z1", f"M:{M},rt:any", sd="L"))
        ids.append(node_id("Z1", "M:e50d,tr:b", sd="L"))
        ids.append(node_id("Z1", "M:e50d", sd="L", tp="trail"))
    elif a.set == "z1o":
        # контроль «режим off» (ретест средней без креста; «первый ретест после креста» без креста не определён — типы any / fake):
        # 4 средних × {любой ретест, ложный пробой средней} + e50d любой × {триггер (б), трейлинг}; парные узлы с режимом — z1a / z1oc
        for M in Z1_MS:
            ids.append(node_id("Z1", f"M:{M},rg:off,rt:any"))
            ids.append(node_id("Z1", f"M:{M},rg:off,rt:fake"))
        ids.append(node_id("Z1", "M:e50d,rg:off,rt:any,tr:b"))
        ids.append(node_id("Z1", "M:e50d,rg:off,rt:any", tp="trail"))
    elif a.set == "z1oc":
        # парные к z1o узлы с режимом, которых нет в z1a (сочетание «любой ретест» × триггер (б) / трейлинг)
        ids.append(node_id("Z1", "M:e50d,rt:any,tr:b"))
        ids.append(node_id("Z1", "M:e50d,rt:any", tp="trail"))
    elif a.set == "z1tf":
        # ось ТФ входа (решение пользователя 23.10): на ТФ --tf — 4 средних × {опорный (первый ретест), любой, ложный пробой}
        # + «режим off» × ложный пробой на EMA200 / EMA50 4h; остальные оси — опорные («не мельчить»), барьер в часах тот же
        for M in Z1_MS:
            for v in ("", ",rt:any", ",rt:fake"):
                ids.append(node_id("Z1", f"M:{M}{v}", tf=a.tf))
        for M in ("e200_4h", "e50_4h"):
            ids.append(node_id("Z1", f"M:{M},rg:off,rt:fake", tf=a.tf))
    elif a.set == "z1b":
        # сочетания двух осей (журнал §6 Итерация 2): у опорного «первого ретеста» N 2–12 в год — оси от него неинформативны, прошла
        # одна ось «тип ретеста»; носители — «ложный пробой средней» на EMA200 4h и EMA50 4h (класс B в z1a) × вторая ось:
        # триггер (б) / (в), тейк 3R, трейлинг, барьер 480 ч
        for M in ("e200_4h", "e50_4h"):
            for v in ("tr:b", "tr:c"):
                ids.append(node_id("Z1", f"M:{M},rt:fake,{v}"))
            ids.append(node_id("Z1", f"M:{M},rt:fake", tp="r3"))
            ids.append(node_id("Z1", f"M:{M},rt:fake", tp="trail"))
            ids.append(node_id("Z1", f"M:{M},rt:fake", bh=480))
    elif a.set == "w2":
        # цикл 4 (бриф v4 §2, w2): ядро ТФ {2h, 4h} × режим {крест, без креста} × средняя {EMA200, EMA50, EMA100 4h} при опорных
        # «ложный пробой» / свеча отбоя / стоп структурный / 2R / 480 ч (12) + соседи по одной оси от четырёх опорных узлов EMA200 4h
        # (ТФ × режим): любой ретест, триггер (б) / (в), стоп 2 ATR, 3R, трейлинг, барьер 240 ч; на 4h — окно ложного пробоя 6 баров
        for tf in ("2h", "4h"):
            for rg in ("", ",rg:off"):
                for M in ("e200_4h", "e50_4h", "e100_4h"):
                    ids.append(node_id("Z1", f"M:{M}{rg},rt:fake", tf=tf, bh=480))
        for tf in ("2h", "4h"):
            for rg in ("", ",rg:off"):
                base = f"M:e200_4h{rg}"
                ids.append(node_id("Z1", f"{base},rt:any", tf=tf, bh=480))
                for v in ("tr:b", "tr:c") + (("fw:6",) if tf == "4h" else ()):
                    ids.append(node_id("Z1", f"{base},rt:fake,{v}", tf=tf, bh=480))
                ids.append(node_id("Z1", f"{base},rt:fake", tf=tf, st="2", bh=480))
                for tp in ("r3", "trail"):
                    ids.append(node_id("Z1", f"{base},rt:fake", tf=tf, tp=tp, bh=480))
                ids.append(node_id("Z1", f"{base},rt:fake", tf=tf, bh=240))
    elif a.set == "w2b":
        # цикл 4 (бриф v4 §2, w2, сочетания ≤ 2 осей на узлах класса B; журнал §6 w2): у каждого из 4 опорных узлов EMA200 4h —
        # пары осей, каждая из которых по одной прошла класс B и подняла PF ср. / мин. или доход на капитал против опорного;
        # «средняя EMA100 4h» (новое значение ядра) — как вторая ось при лучшем триггере
        combos = {
            ("2h", ""): [("rt:fake,tr:b", "r3", 480), ("rt:fake,tr:c", "r3", 480), ("M100,rt:fake,tr:b", "r2", 480),
                         ("M100,rt:fake", "r3", 480)],
            ("2h", ",rg:off"): [("rt:fake,tr:b", "r3", 480), ("rt:fake,tr:c", "r3", 480), ("rt:fake,tr:c", "r2", 240),
                                ("M100,rt:fake,tr:c", "r2", 480)],
            ("4h", ""): [("rt:fake,tr:c,fw:6", "r2", 480), ("rt:fake,tr:c", "r3", 480), ("rt:fake,tr:b", "r3", 480),
                         ("M100,rt:fake,tr:c", "r2", 480)],
            ("4h", ",rg:off"): [("rt:any,tr:c", "r2", 480), ("rt:fake,tr:c,fw:6", "r2", 480), ("rt:fake,tr:b,fw:6", "r2", 480),
                                ("rt:fake,tr:c", "r2", 240), ("M100,rt:fake,tr:c", "r2", 480)],
        }
        for (tf, rg), lst in combos.items():
            for v, tp, bh in lst:
                m = "e100_4h" if v.startswith("M100") else "e200_4h"
                v = v.replace("M100,", "")
                ids.append(node_id("Z1", f"M:{m}{rg},{v}", tf=tf, tp=tp, bh=bh))
    elif a.set in ("w2l", "w3"):
        # цикл 4 (журнал §6 w2, часть 2): 8 узлов — по 2 лучших в каждой клетке ТФ × режим по правилу v2 §6 (класс → PF мин → Σ IS),
        # один на набор входов (средняя, режим, ретест, триггер; окно ложного пробоя и выход — варианты того же набора);
        # w2l — лимит портфеля 5 / 10 на стенде; w3 — те же узлы без лимита для контролей (W0 2h — контроли z2 цикла 3, не повторять)
        best = [("2h", "M:e200_4h,rt:fake,tr:c"), ("2h", "M:e200_4h,rt:fake"),
                ("2h", "M:e200_4h,rg:off,rt:fake,tr:c"), ("2h", "M:e200_4h,rg:off,rt:fake,tr:b"),
                ("4h", "M:e200_4h,rt:fake,tr:c"), ("4h", "M:e200_4h,rt:fake,fw:6"),
                ("4h", "M:e200_4h,rg:off,rt:fake,tr:c"), ("4h", "M:e200_4h,rg:off,rt:fake,tr:b,fw:6")]
        for tf, v in best:
            if a.set == "w2l":
                for lim in (5, 10):
                    ids.append(node_id("Z1", v, tf=tf, bh=480, lim=lim))
            elif not (tf == "2h" and v == "M:e200_4h,rt:fake"):
                ids.append(node_id("Z1", v, tf=tf, bh=480))
    elif a.set == "e2":
        # цикл 5 (бриф v5 §2–§3 e2): каждый выход E1–E6 и супертренд (2 значения) вместо тейка 2R на опорных R1 / R2 / R3; стоп и барьер
        # неизменны; st4h / revh («на 4h») — только для 2h-узлов (на 4h совпадают с st10_3 / rev); опорные узлы — первыми
        refs = [("2h", "M:e200_4h,rt:fake"), ("2h", "M:e200_4h,rg:off,rt:fake"), ("4h", "M:e200_4h,rg:off,rt:fake,tr:c")]
        for tf, v in refs:
            ids.append(node_id("Z1", v, tf=tf, bh=480))
        for tf, v in refs:
            for tp in ("e1", "e1t", "e2_50", "e2_100", "e3", "e3f", "st10_3", "st20_5", "st4h", "p1r", "p2rt", "rev", "revh"):
                if tf == "4h" and tp in ("st4h", "revh"):
                    continue
                ids.append(node_id("Z1", v, tf=tf, tp=tp, bh=480))
    elif a.set == "e3":
        # цикл 5 (бриф v5 §3 e3; журнал §6 e2): составной выход «первый сработавший» из прошедших e2 (e1t, rev) и компонентов
        # 2R / 3R / трейлинг / частичный; соседи для плато — e1 (сосед e1t), revh (сосед rev; только 2h)
        refs = [("2h", "M:e200_4h,rt:fake"), ("2h", "M:e200_4h,rg:off,rt:fake"), ("4h", "M:e200_4h,rg:off,rt:fake,tr:c")]
        combos = ("r2+e1t", "r2+rev", "r3+e1t", "r3+rev", "trail+e1t", "trail+rev", "p1r+e1t", "p1r+rev", "p2rt+e1t", "r2+e1t+rev",
                  "r2+e1", "r2+revh")
        for tf, v in refs:
            for tp in combos:
                if tf == "4h" and "revh" in tp:
                    continue
                ids.append(node_id("Z1", v, tf=tf, tp=tp, bh=480))
    else:
        raise ValueError(a.set)
    ids = list(dict.fromkeys(ids))
    Path(a.file).write_text("\n".join(ids) + "\n", encoding="utf-8")
    print(f"{a.set}: {len(ids)} узлов → {a.file}")
    if a.skip:
        # узлы, уже посчитанные тем же кодом (регрессия w0), не пересчитываются: список «к расчёту» — без ключей этих JSON
        done = set()
        for fp in a.skip.split(","):
            done |= set(json.loads(Path(fp).read_text(encoding="utf-8")))
        todo = [x for x in ids if x not in done]
        Path(a.file).with_name(Path(a.file).stem + "_todo.txt").write_text("\n".join(todo) + "\n", encoding="utf-8")
        print(f"{a.set}: уже посчитано {len(ids) - len(todo)}, к расчёту {len(todo)}")


# ----------------------------------------------------------------------------------------------
# sweep / report
# ----------------------------------------------------------------------------------------------
def sweep(a: argparse.Namespace) -> None:
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [parse_node(x) for x in es.read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    save = set(es.read_nodes(a.save)) if a.save and a.save != "all" else set()
    t0 = time.time()
    res: Dict = {}
    trades: List[pd.DataFrame] = []
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        if all(nd["lim"] == 0 for nd in nds):
            # без лимита портфеля пары независимы: потоково пара за парой (память — один пакет; 15m / 30m в 2 ГБ);
            # порядок сложения пар тот же, что у run_node, — результат бит-в-бит
            eqs = {nd["id"]: _new_eq(tf) for nd in nds}
            parts: Dict[str, List[pd.DataFrame]] = {nd["id"]: [] for nd in nds}
            skipped = {nd["id"]: 0 for nd in nds}
            for pi, p in enumerate(pairs):
                P = build_pair_z(data_dir, p, tf, cut_days=a.cut_days)
                for nd in nds:
                    c = node_candidates(P, nd)
                    if not c:
                        continue
                    skipped[nd["id"]] += int(c.get("skipped_r0", 0))
                    k = es.accept([P], [c], 0)[0]
                    if k.any():
                        parts[nd["id"]].append(_trade_part(P, nd, c, k, eqs[nd["id"]]))
                del P
                print(f"{tf}: пар {pi + 1}/{len(pairs)}, {time.time() - t0:.0f} с", flush=True)
            for nd in nds:
                m, tr = _finalize(parts.pop(nd["id"]), eqs.pop(nd["id"]), skipped[nd["id"]], nd,
                                  keep_trades=(a.save == "all" or nd["id"] in save))
                res[nd["id"]] = m
                if tr is not None:
                    trades.append(tr)
            (out / f"nodes_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
            continue
        packs = [build_pair_z(data_dir, p, tf, cut_days=a.cut_days) for p in pairs]
        print(f"{tf}: пакеты {len(packs)} пар, {time.time() - t0:.0f} с", flush=True)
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


def report(a: argparse.Namespace) -> None:
    out = Path(a.out)
    res: Dict = {}
    for tg in a.tag.split(","):
        res.update(json.loads((out / f"nodes_{tg}.json").read_text(encoding="utf-8")))
    md: List[str] = [f"# Extrema цикл 3 — узлы `{a.tag}` (стейк 100 × 3, 36 пар; N / PF по годам входа; IS 2022–2025)\n",
                     "| узел | N 22/23/24/25 · 26 | PF 22/23/24/25 · 26 | Σ 26 | USDT/год IS | PF IS | K2′ DD | доход/кап ×3 · ×5 | "
                     "выходы IS стоп/трейл/тейк/правило/барьер | бары ср. | R ср. | пар Σ>0 | класс |",
                     "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for nid, m in res.items():
        if m.get("cls") == "empty":
            md.append(f"| `{nid}` | 0 | — | — | — | — | — | — | — | — | — | — | empty |")
            continue
        Y = m["years"]
        ns = "/".join(str(Y[str(y)]["n"]) for y in IS_YEARS) + f" · {Y['2026']['n']}"
        ps = "/".join(es._f(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {es._f(Y['2026']['pf'])}"
        w = m.get("why", {})
        ws = "/".join(f"{w.get(k, 0):.2f}" for k in ("stop", "trail", "take", "rule", "barrier"))
        pp = m.get("pairs_pos_is", [0, 0])
        md.append(f"| `{nid}` | {ns} | {ps} | {Y['2026']['sum']:+.0f} | {m['usdt_per_year']:+.0f} | {es._f(m['is_pf'])} | "
                  f"{m['dd_k2_is']:.0f} | {100 * m['ret_cap3']:+.1f} % · {100 * m['ret_cap5']:+.1f} % | {ws} | "
                  f"{es._f(m.get('bars_mean', float('nan')), 1)} | {es._f(m.get('r_mean', float('nan')))} | {pp[0]}/{pp[1]} | {m['cls']} |")
    md.append("")
    if a.pairs_for:
        for nid in es.read_nodes(a.pairs_for):
            m = res.get(nid)
            if not m or m.get("cls") == "empty":
                continue
            py = m["pair_year"]
            md.append(f"## пара × год: `{nid}` (N · Σ USDT)\n")
            md.append("| пара | " + " | ".join(str(y) for y in YEARS) + " | Σ IS |")
            md.append("|---|" + "---|" * (len(YEARS) + 1))
            for p in sorted({k.split("|")[0] for k in py}):
                cells, s_is = [], 0.0
                for y in YEARS:
                    v = py.get(f"{p}|{y}")
                    cells.append(f"{v[0]} · {v[1]:+.0f}" if v else "—")
                    if v and y in IS_YEARS:
                        s_is += v[1]
                md.append(f"| {p} | " + " | ".join(cells) + f" | {s_is:+.0f} |")
            md.append("")
    txt = "\n".join(md)
    (out / f"report_{a.tag.replace(',', '_')}.md").write_text(txt, encoding="utf-8")
    print(txt)


# ----------------------------------------------------------------------------------------------
# controls — контроли z2 (бриф v3 §2 z2; логика — `extrema_stand.controls` цикла 2): сравнение среднего PnL сделки узла по годам
# и по IS с p50 / p95 плацебо (а) случайные входы той же частоты (пара × год) с правилами выхода узла; (б) случайный фильтр той же
# доли — для узлов с режимом креста: случайная подвыборка сигналов того же узла без креста («режим off») той же численности по
# годам (проверка, что крест как фильтр лучше случайного отсева); (в) ряды всех пар, перемешанные блоками по 5 дней внутри года
# (`extrema_core.block_shuffle`), узлы пересчитаны целиком
# ----------------------------------------------------------------------------------------------
_CTL: Dict = {}


def sim_random(P: Dict, nd: Dict, ent: np.ndarray, sl_pool: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """PnL сделок узла со входами на случайных барах ent (контроль (а)): структурный стоп — дистанция в ATR из сделок самого
    узла, тейк R-кратный от этого стопа, трейлинг и барьер узла (выходы sup / imp / fneut у кандидатов z2 не используются)."""
    sgn = nd["sgn"]
    A = es.signed(P, sgn)
    e_s = A["op"][ent + 1]
    ac = P["atr"][ent]
    if nd["st"] == "struct":
        dist = rng.choice(sl_pool, size=len(ent)) if len(sl_pool) else np.full(len(ent), 2.0)
    else:
        dist = np.full(len(ent), float(nd["st"]))
    S0 = e_s - dist * ac
    R = e_s - S0
    TP = e_s + float(nd["tp"][1]) * R if nd["tp"] in ("r2", "r3") else np.full(len(ent), np.nan)
    assert nd["tp"] in ("r2", "r3", "trail", "none"), f"контроль (а): выход {nd['tp']} не поддержан"
    H = hbars(nd["bh"], nd["tf"]) if nd["bh"] > 0 else 0
    tr = es.trail_series(P, "zz20hl", sgn) if nd["tp"] == "trail" else None
    sim = es.simulate(A, P["n"], ent, S0, TP, np.full(len(ent), -1), H, tr)
    return es.pnl_ft(e_s, sim["xpx"])


def node_year_pnl(packs: List[Dict], nd: Dict) -> Tuple[np.ndarray, np.ndarray]:
    """Годы входа и PnL принятых сделок узла (одна позиция на пару + лимит)."""
    cands = [node_candidates(P, nd) for P in packs]
    keep = es.accept(packs, cands, nd["lim"])
    ys, ps = [], []
    for P, c, k in zip(packs, cands, keep):
        if c and k.any():
            ys.append(P["years"][c["t"][k] + 1])
            ps.append(cand_pnl(c, k))
    if not ys:
        return np.zeros(0, int), np.zeros(0)
    return np.concatenate(ys), np.concatenate(ps)


def _shuffle_draw(d: int) -> Dict:
    """Один розыгрыш контроля (в): ряды всех пар перемешаны блоками по 5 дней внутри года, узлы пересчитаны целиком."""
    rng = np.random.default_rng(_CTL["seed"] + 7919 * d)
    out: Dict = {}
    packs = _CTL["packs"]
    sp = [build_pair_z(Path("."), P["pair"], P["tf"], df=xc.block_shuffle(P["df"], rng, P["tf"]), fund_raw=P["fund_raw"]) for P in packs]
    for nd in _CTL["nodes"]:
        y, p = node_year_pnl(sp, nd)
        out[nd["id"]] = {str(yy): (float(p[y == yy].sum()), int((y == yy).sum())) for yy in YEARS}
        mi = np.isin(y, IS_YEARS)
        out[nd["id"]]["IS"] = (float(p[mi].sum()), int(mi.sum()))
    return out


def controls(a: argparse.Namespace) -> None:
    import multiprocessing as mp
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [parse_node(x) for x in es.read_nodes(a.nodes)]
    assert len({nd["tf"] for nd in nodes}) == 1, "контроли — один ТФ на запуск"
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    D = a.draws
    rng = np.random.default_rng(a.seed)
    ykeys = [str(y) for y in YEARS] + ["IS"]
    t0 = time.time()
    packs = [build_pair_z(data_dir, p, nodes[0]["tf"]) for p in pairs]
    print(f"пакеты: {time.time() - t0:.0f} с", flush=True)
    acc = {nd["id"]: {k: {ky: [np.zeros(D if k != "c" else a.shuffle_draws), np.zeros(D if k != "c" else a.shuffle_draws)]
                          for ky in ykeys} for k in ("a", "b", "c")} for nd in nodes}
    real: Dict = {}
    trades: Dict = {}
    for nd in nodes:
        m, tr = run_node(packs, nd, keep_trades=True)
        if tr is None:
            continue
        trades[nd["id"]] = tr
        real[nd["id"]] = {k: m.get(k) for k in ("cls", "usdt_per_year", "pf_min", "pf_mean", "n_min", "dd_k2_is", "ret_cap3",
                                                  "top10_days_share", "pairs_pos_is")}
        sl_pool = tr.loc[tr["year"].isin(IS_YEARS), "sl_atr"].replace([np.inf, -np.inf], np.nan).dropna().to_numpy(float)
        A = acc[nd["id"]]
        p_reg = xc.z_params(nd["z"], nd["v"])
        base = None
        if nd["z"] == "Z1" and p_reg["rg"] != "off":
            vb = dict(p_reg, rg="off")
            base = dict(nd, v=xc.z_var_key("Z1", vb))
        for P in packs:
            ntp = tr[tr["pair"] == P["pair"]]
            yrs, n = P["years"], P["n"]
            ok_bar = (np.arange(n) + 1 <= n - 1) & np.isfinite(P["atr"]) & (yrs >= P["fy"])
            ent_year = np.concatenate([yrs[1:], [0]])
            for y, ne in ntp.groupby("year").size().items():               # (а)
                pop = np.flatnonzero(ok_bar & (ent_year == y))
                if len(pop) == 0:
                    continue
                pn = sim_random(P, nd, rng.choice(pop, size=(D, ne), replace=True).ravel(), sl_pool, rng).reshape(D, ne)
                A["a"][str(y)][0] += pn.sum(1)
                A["a"][str(y)][1] += ne
                if y in IS_YEARS:
                    A["a"]["IS"][0] += pn.sum(1)
                    A["a"]["IS"][1] += ne
            if base is None:                                                 # (б)
                continue
            cn, cb = node_candidates(P, nd), node_candidates(P, base)
            if not cn or not cb:
                continue
            yn, yb = yrs[cn["t"] + 1], yrs[cb["t"] + 1]
            pnl_b = es.pnl_ft(cb["e_s"], cb["xpx"])
            for d in range(D):
                pick = []
                for y in np.unique(yn):
                    iy = np.flatnonzero(yb == y)
                    k = min(int((yn == y).sum()), len(iy))
                    if k:
                        pick.append(rng.choice(iy, size=k, replace=False))
                if not pick:
                    continue
                last, kept = -1, []
                for i in np.sort(np.concatenate(pick)):                     # одна позиция на пару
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
    if a.shuffle_draws > 0:                                                  # (в)
        _CTL.update({"packs": packs, "nodes": nodes, "seed": a.seed})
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
        tr_y = trades[nd["id"]]
        r: Dict = {"real": real[nd["id"]]}
        for ky in ykeys:
            x = tr_y[tr_y["year"].isin(IS_YEARS)]["pnl"] if ky == "IS" else tr_y[tr_y["year"] == int(ky)]["pnl"]
            cell = {"n": int(len(x)), "mean": float(x.mean()) if len(x) else float("nan")}
            for kind in ("a", "b", "c"):
                s, c = acc[nd["id"]][kind][ky]
                okc = c > 0
                need = max(10, (a.shuffle_draws if kind == "c" else D) // 2)
                if okc.sum() < need:
                    continue
                mv = s[okc] / c[okc]
                cell[kind] = {"p50": float(np.quantile(mv, 0.5)), "p95": float(np.quantile(mv, 0.95)),
                              "gt95": bool(len(x) and cell["mean"] > np.quantile(mv, 0.95)),
                              "lt50": bool(len(x) and cell["mean"] < np.quantile(mv, 0.5))}
            r[ky] = cell
        for kind in ("a", "b", "c"):
            r[f"{kind}_years_gt95"] = int(sum(r[str(y)].get(kind, {}).get("gt95", False) for y in IS_YEARS))
            r[f"{kind}_years_lt50"] = int(sum(r[str(y)].get(kind, {}).get("lt50", False) for y in IS_YEARS))
            r[f"{kind}_is_gt95"] = bool(r["IS"].get(kind, {}).get("gt95", False))
        res[nd["id"]] = r
    (out / f"controls_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Extrema цикл 3 — контроли z2 `{a.tag}`: средний PnL сделки (USDT) по годам против p50 / p95 плацебо (а) случайные входы ({D}), "
          f"(б) случайный фильтр той же доли — сигналы того же узла без креста ({D}), (в) ряды, перемешанные блоками 5 дней ({a.shuffle_draws})\n",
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
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 3 — денежный стенд Z1–Z7")
    sp = ap.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("gen")
    g.add_argument("--set", required=True)
    g.add_argument("--file", required=True)
    g.add_argument("--tf", default="2h", help="z1tf: ТФ входа")
    g.add_argument("--skip", default="", help="JSON узлов через запятую: эти узлы в <file>_todo.txt не попадают")
    s = sp.add_parser("sweep")
    s.add_argument("--data", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--tag", required=True)
    s.add_argument("--nodes", required=True)
    s.add_argument("--pairs", default="")
    s.add_argument("--cut_days", type=int, default=0, help="джиттер старта данных, дней")
    s.add_argument("--save", default="", help="узлы для trades_<tag>.parquet: all или @файл / список через ;")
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
    rp = sp.add_parser("report")
    rp.add_argument("--out", required=True)
    rp.add_argument("--tag", required=True, help="теги через запятую")
    rp.add_argument("--pairs_for", default="")
    a = ap.parse_args()
    {"gen": gen, "sweep": sweep, "report": report, "controls": controls}[a.cmd](a)


if __name__ == "__main__":
    main()
