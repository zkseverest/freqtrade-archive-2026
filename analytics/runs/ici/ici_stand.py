#!/usr/bin/env python3
"""
ICI — ступень 1–2: стенд денег и контроли (бриф `agent/factory/briefs/ICI_2026-10.md` §3; журнал
`user-data-ai/strategies/ICI_Research.md`). События — детекторы `analytics/signals/ici_core.py` (одна точка истины),
уровни стопа / тейка — `ici_core.levels_*`.

Исполнение (знаковое пространство, шорт = зеркальные ряды):
  * вход — open бара t+1 после триггера на закрытии бара t; одна позиция на пару; новый вход только на баре
    ПОСЛЕ бара исполнения выхода (как freqtrade: на баре выхода вход не делается — block_same_candle_reentry);
  * стоп / тейк — по high / low баров удержания (начиная с бара входа); открытие за уровнем → исполнение по open;
    касание обоих в одном баре → стоп (консервативно);
  * выходы по закрытию (EMA10, слом пивота) и барьер по времени (H баров удержания) — по open следующего бара;
  * деньги: стейк 100 × плечо 3 (номинал 300), комиссия 0.06 % на номинал входа и выхода.

Команды:
  regress  приёмка: узел «барьер 24 бара без стопа и тейка» на ВСЕХ вариантах ступени 0 (выход по close бара t+24,
           издержки ступени 0) обязан воспроизвести события и Σ хода × ATR % из events.csv (бар в бар, до округления).
  sweep    узлы (носитель × стоп × выход × барьер × режим × vol_min) → trades_<tag>.csv + nodes_<tag>.json (метрики).
  controls контроли ступени 2 на узлах: плацебо режима (блоки 5 дней внутри года), плацебо триггера (случайный бар
           окна «режим + коррекция»), случайный вход той же частоты с теми же барьерами; D розыгрышей.

Запуск (ВПС2, контейнер freqtrade, лимит памяти снаружи):
    python3 analytics/runs/ici/ici_stand.py regress --data <dir> --events runs/ici/out/events.csv --out runs/ici/stand
    python3 analytics/runs/ici/ici_stand.py sweep --data <dir> --out runs/ici/stand --tag it1 --nodes sweep1
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.signals import ici_core as ic  # noqa: E402

PAIRS36: List[str] = [
    "1000SHIB", "1INCH", "AAVE", "ADA", "ARPA", "ATOM", "AVAX", "BAND", "BCH", "BNB", "BTC", "DASH", "DOGE", "DOT",
    "EGLD", "ENJ", "ETH", "FIL", "HBAR", "IOTA", "LINK", "LTC", "NEAR", "OP", "POL", "QTUM", "SOL", "SUI", "SUSHI",
    "TAO", "TRX", "UNI", "XLM", "XMR", "XRP", "ZEC",
]
IS_YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025)
YEARS: Tuple[int, ...] = (2022, 2023, 2024, 2025, 2026)
STAKE, LEV, FEE = 100.0, 3.0, 0.0006
NOTIONAL = STAKE * LEV
SL_PAD = 0.5                      # структурный стоп: экстремум коррекции − 0.5 ATR14
CHUNK = 20000

# носитель → (вариант ступени 0, сторона, семейство уровней)
CARRIERS: Dict[str, Tuple[str, int, str]] = {
    "S4b_L": ("S4b_hook_break", 1, "S4"), "S4b_S": ("S4b_hook_break", -1, "S4"),
    "S1pf_L": ("S1_peak_fail", 1, "S1"), "S1b2_L": ("S1_peak_fail_b2", 1, "S1"), "S1vol_L": ("S1_vol", 1, "S1"),
    "S6_L": ("S6_inside_sq", 1, "S6"),
    "S1pf_S": ("S1_peak_fail", -1, "S1"), "S4a_L": ("S4a_hook_pivot", 1, "S4"), "S4a_S": ("S4a_hook_pivot", -1, "S4"),
}
# выход по сетапу: опорный и сосед (семейство → список); «bar» = только барьер по времени
EXITS: Dict[str, Tuple[str, ...]] = {"S1": ("ema10", "take"), "S4": ("piv", "imp"), "S6": ("imp", "ema10")}
REASONS = ("stop", "take", "rule", "barrier", "eod")

# Цикл 2 (бриф ICI_v2_2026-10.md §2 ступень 1): носители S15 / S16 — семейство = имя варианта ici_core (уровни своей структуры);
# носитель «<вариант>_L» / «<вариант>_S». Тейки S15: tL (у экстремума импульса 1, «T_L»), t075, r2, r3; отмена — закрытие
# ниже средней M после входа (знаковое) во всех узлах S15. Тейки S16: tE1, t075, r2, r3, t050, t100, tst (T_struct — выход при
# подтверждении минимума ниже предыдущего). Стопы: struct (экстремум коррекции / E2 − 0.5 ATR), struct025, struct10 (S16), atrK.
for _v in list(ic.S15_VARIANTS) + list(ic.S16_VARIANTS) + ["S16_bos", "S16_k2_bos"]:
    CARRIERS[f"{_v}_L"] = (_v, 1, _v)
    CARRIERS[f"{_v}_S"] = (_v, -1, _v)
STRUCT_PAD: Dict[str, float] = {"struct": SL_PAD, "struct025": 0.25, "struct10": 1.0}
TAKE_FRAC: Dict[str, float] = {"t050": 0.5, "t075": 0.75, "t100": 1.0}


def fam_kind(fam: str) -> str:
    """Тип семейства: S1 / S4 / S6 (цикл 1) или S15 / S16 (цикл 2; семейство = вариант)."""
    return fam.split("_")[0] if fam.startswith(("S15_", "S16_")) else fam


# ----------------------------------------------------------------------------------------------
# Данные и пакет пары-стороны
# ----------------------------------------------------------------------------------------------
def load_pair(data_dir: Path, pair: str, tf: str = "2h", cut_days: int = 0) -> pd.DataFrame:
    """Чтение feather freqtrade: индекс — date (UTC); cut_days — джиттер старта данных (отрезать первые дни)."""
    df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.drop_duplicates("date").sort_values("date").set_index("date")
    df = df[["open", "high", "low", "close", "volume"]].astype(float)
    if cut_days > 0:
        df = df[df.index >= df.index[0] + pd.Timedelta(days=cut_days)]
    return df


def node_id(car: str, stop: str, ex: str, H: int, rg: str, vm: float) -> str:
    return f"{car}|st={stop}|ex={ex}|H={H}|rg={rg}|vm={vm:g}"


def parse_node(nid: str) -> Dict:
    car, *kv = nid.split("|")
    d = dict(x.split("=") for x in kv)
    return {"id": nid, "car": car, "stop": d["st"], "ex": d["ex"], "H": int(d["H"]), "rg": d["rg"], "vm": float(d["vm"])}


def build_pack(df: pd.DataFrame, sgn: int, fams: set, need_all: bool | str = False, tf: str = "2h") -> Dict:
    """Контекст стороны + детекторы + уровни + режимы на барах + маска окна входов (tf — ТФ триггера; окна детекторов
    в барах ici_core не масштабируются — ось trig_tf 1h только как информация для финалистов, бриф §3)."""
    ctx = ic.build_context(df, sgn, tf)
    n = ctx["n"]
    P: Dict = {"n": n, "sgn": sgn, "ctx": ctx, "op": ctx["op"], "hi": ctx["hi"], "lo": ctx["lo"], "cl": ctx["cl"],
               "atr": ctx["atr"], "c_real": ctx["c"], "o_real": ctx["o"], "index": df.index,
               "years": df.index.year.to_numpy()}
    if need_all == "v2":
        P["dets"] = ic.all_setups_v2(ctx)
    elif need_all:
        P["dets"] = ic.all_setups(ctx)
    else:
        dets: Dict = {}
        if "S1" in fams:
            d1 = ic.det_s1(ctx)
            dets.update(d1)
            dets["S1_peak_fail_b2"] = ic.det_s1(ctx, B=2.0)["S1_peak_fail"]
        if "S4" in fams:
            dets.update(ic.det_s4(ctx))
        if "S6" in fams:
            dets.update(ic.det_s6(ctx))
        P["dets"] = dets
    P["mser"], P["llc"] = {}, {}
    for fam in fams:                                       # цикл 2: структура варианта = триггер, окно и уровни
        if fam.startswith("S15_"):
            r = ic.s15_struct(ctx, **ic.S15_VARIANTS[fam])
            P["dets"][fam] = (r["trig"], r["armed"])
            P["mser"][fam] = ic.mr_corr_signal(ctx, ic.S15_VARIANTS[fam]["frame"])[1]
        elif fam.startswith("S16_"):
            kw = ic.s16_kw(fam)
            r = ic.s16_struct(ctx, **kw)
            trig = (r["trig"] & ic._bos(ctx, 3)) if fam.endswith("_bos") else r["trig"]
            P["dets"][fam] = (trig, r["armed"])
            O = int(kw.get("O", 6))
            if O not in P["llc"]:
                P["llc"][O] = ic.ext_lower_low_conf(ctx, O)
    lv: Dict = {}
    for fam in fams:
        if fam.startswith("S15_"):
            lv[fam] = ic.s15_struct(ctx, **ic.S15_VARIANTS[fam])
        elif fam.startswith("S16_"):
            lv[fam] = ic.s16_struct(ctx, **ic.s16_kw(fam))
    if "S1" in fams:
        lv["S1"] = ic.levels_s1(ctx)
    if "S4" in fams:
        lv["S4"] = ic.levels_s4(ctx)
    if "S6" in fams:
        lv["S6"] = ic.levels_s6(ctx)
    P["lv"] = lv
    P["above10"] = np.asarray(ctx["cl"] > ctx["ema10"], dtype=bool)
    P["below10"] = np.asarray(ctx["cl"] < ctx["ema10"], dtype=bool)
    P["pl_price"], P["pl_conf"] = ic.pivot_lows_asof(ctx)
    reg_d = ic.daily_regime_states(df)
    P["reg_d"] = reg_d
    day_pos = np.searchsorted(reg_d.index.values, df.index.values, side="right") - 1
    P["day_pos"] = day_pos
    P["day_year"] = reg_d.index.year.to_numpy()
    P["reg_raw"] = {k: _proj(reg_d[k].to_numpy(float), day_pos) for k in ("ema50_200", "ema20_50")}
    # проверка: проекция через day_pos = ffill-проекция ici_core (одна формула)
    ref = ic.project_daily(reg_d, df.index)["ema50_200"].to_numpy(float)
    assert np.array_equal(np.nan_to_num(ref, nan=9.0), np.nan_to_num(P["reg_raw"]["ema50_200"], nan=9.0)), "проекция режима"
    P["vol_rank"] = ctx["vol_rank"]
    yrs = P["years"]
    inwin = (yrs >= YEARS[0]) & (yrs <= YEARS[-1])
    inwin[n - 1] = False                                   # нужен бар входа
    P["inwin"] = inwin
    return P


def _proj(daily_vals: np.ndarray, day_pos: np.ndarray) -> np.ndarray:
    out = np.full(len(day_pos), np.nan)
    ok = day_pos >= 0
    out[ok] = daily_vals[day_pos[ok]]
    return out


def regime_mask(P: Dict, rg: str, raw: Dict[str, np.ndarray] | None = None) -> np.ndarray:
    """Маска режима на барах: ema50_200 / ema20_50 — в сторону сделки; off — бары с готовым режимом без знака;
    rev — обратный режим (информация)."""
    r = P["reg_raw"] if raw is None else raw
    sgn = P["sgn"]
    if rg == "off":
        return ~np.isnan(P["reg_raw"]["ema50_200"])
    if rg == "rev":
        return r["ema50_200"] == -sgn
    return r[rg] == sgn


# ----------------------------------------------------------------------------------------------
# Уровни узла и симулятор
# ----------------------------------------------------------------------------------------------
def node_levels(P: Dict, fam: str, nd: Dict, ent: np.ndarray, stop_atr: np.ndarray | None = None,
                take_atr: np.ndarray | None = None) -> Tuple[np.ndarray, np.ndarray]:
    """Стоп и тейк (знаковое пространство) для входов по триггерам на барах ent.
    stop_atr / take_atr — расстояния в ATR от цены входа (для случайного входа: пересэмплированы из сделок узла)."""
    op, atr = P["op"], P["atr"]
    e_px = op[ent + 1]
    a = atr[ent]
    if stop_atr is not None:
        S = e_px - stop_atr * a
        TP = e_px + take_atr * a if take_atr is not None else np.full(len(ent), np.nan)
        return S, np.where(TP > e_px, TP, np.nan)
    if fam.startswith(("S15_", "S16_")):
        return node_levels_v2(P, fam, nd, ent, e_px, a)
    lv = P["lv"][fam]
    st = nd["stop"]
    if st == "struct":
        ext = lv["bar_ext"][ent] if fam == "S6" else lv["corr_ext"][ent]
        S = ext - SL_PAD * a
    elif st.startswith("atr"):
        S = e_px - float(st[3:]) * a
    elif st == "none":
        S = np.full(len(ent), np.nan)
    else:
        raise ValueError(st)
    ex = nd["ex"]
    if fam == "S1" and ex == "take":
        TP = lv["take"][ent].copy()
    elif fam in ("S4", "S6") and ex == "imp":
        TP = lv["corr_ext"][ent] + lv["imp_len"][ent]
    else:
        TP = np.full(len(ent), np.nan)
    TP = np.where(TP > e_px, TP, np.nan)                   # тейк не выше входа — не используется
    return S, TP


def node_levels_v2(P: Dict, fam: str, nd: Dict, ent: np.ndarray, e_px: np.ndarray, a: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
    """Стоп и тейк узлов цикла 2 (знаковое пространство). S15: экстремум коррекции corr, E1, P1; S16: E2 (в окне — текущий
    экстремум коррекции), E1, P1 — из `ici_core.s15_struct` / `s16_struct` (одна точка истины с детектором)."""
    lv = P["lv"][fam]
    s16 = fam.startswith("S16_")
    ext = lv["e2"][ent] if s16 else lv["corr"][ent]
    e1, p1 = lv["e1"][ent], lv["p1"][ent]
    st = nd["stop"]
    if st in STRUCT_PAD:
        S = ext - STRUCT_PAD[st] * a
    elif st.startswith("atr"):
        S = e_px - float(st[3:]) * a
    elif st == "none":
        S = np.full(len(ent), np.nan)
    else:
        raise ValueError(st)
    ex = nd["ex"]
    if ex in ("tL", "tE1"):
        TP = e1.copy()
    elif ex in TAKE_FRAC:
        TP = ext + TAKE_FRAC[ex] * (e1 - p1)
    elif ex in ("r2", "r3"):
        TP = e_px + float(ex[1:]) * (e_px - S)
    else:                                                  # tst / bar — без тейка
        TP = np.full(len(ent), np.nan)
    TP = np.where(TP > e_px, TP, np.nan)                   # тейк не выше входа — не используется
    return S, TP


def rule_arr(P: Dict, fam: str, ex: str) -> np.ndarray | None:
    """Булев ряд выхода по закрытию для цикла 2: S15 — отмена (закрытие ниже средней M, знаковое); S16 tst — подтверждён
    минимум ниже предыдущего (порядок O варианта). None — правила нет."""
    if fam.startswith("S15_"):
        return np.asarray(P["cl"] < P["mser"][fam], dtype=bool)
    if fam.startswith("S16_") and ex == "tst":
        return P["llc"][int(ic.s16_kw(fam).get("O", 6))]
    return None


def simulate(P: Dict, ent: np.ndarray, S: np.ndarray, TP: np.ndarray, rule: str, H: int,
             fill: str = "open", rarr: np.ndarray | None = None) -> Dict[str, np.ndarray]:
    """Векторный симулятор сделок для входов по триггерам ent (вход open[t+1]). Возвращает бар исполнения выхода,
    цену выхода (знаковое пространство), код причины. fill='close' — барьер по close бара t+H (регрессия ступени 0)."""
    n, op, hi, lo, cl = P["n"], P["op"], P["hi"], P["lo"], P["cl"]
    m = len(ent)
    fbar = np.zeros(m, dtype=int)
    xpx = np.zeros(m)
    why = np.zeros(m, dtype=np.int8)
    J = np.arange(H)
    for s0 in range(0, m, CHUNK):
        E = ent[s0:s0 + CHUNK]
        e = E + 1
        K = e[:, None] + J
        valid = K <= n - 1
        Kc = np.minimum(K, n - 1)
        s_ = S[s0:s0 + CHUNK][:, None]
        tp_ = TP[s0:s0 + CHUNK][:, None]
        with np.errstate(invalid="ignore"):
            st = valid & (lo[Kc] <= s_)
            tk = valid & (hi[Kc] >= tp_)
        intra = st | tk
        if rule == "ema10":
            Kp = np.minimum(E[:, None] + J, n - 1)                 # бары t … k−1
            seen = np.maximum.accumulate(P["above10"][Kp], axis=1)
            cx = valid & P["below10"][Kc] & seen
        elif rule == "piv":
            Kp = np.minimum(K - 1, n - 1)
            with np.errstate(invalid="ignore"):
                cx = valid & (P["pl_conf"][Kp] >= e[:, None]) & (cl[Kc] < P["pl_price"][Kp])
        elif rule == "arr" and rarr is not None:          # цикл 2: правило по закрытию бара из готового ряда
            cx = valid & rarr[Kc]
        else:
            cx = np.zeros_like(valid)
        rule_hit = cx.copy()
        cx[:, H - 1] |= valid[:, H - 1]                            # барьер по времени
        ji = np.where(intra.any(1), intra.argmax(1), H)
        jc = np.where(cx.any(1), cx.argmax(1), H)
        rows = np.arange(len(E))
        fb = np.full(len(E), n - 1)
        px = cl[n - 1] * np.ones(len(E))
        wy = np.full(len(E), 4, dtype=np.int8)                       # eod
        # стоп / тейк внутри бара
        mi = (ji < H) & (ji <= jc)
        if mi.any():
            r, j = rows[mi], ji[mi]
            k = e[mi] + j
            is_st = st[r, j]
            px_st = np.minimum(op[k], S[s0:s0 + CHUNK][mi])
            px_tk = np.maximum(op[k], TP[s0:s0 + CHUNK][mi])
            px[mi] = np.where(is_st, px_st, px_tk)
            fb[mi] = k
            wy[mi] = np.where(is_st, 0, 1)
        # выход по закрытию / барьер
        mc = (jc < H) & ~mi
        if mc.any():
            r, j = rows[mc], jc[mc]
            k = e[mc] + j
            if fill == "close":
                px[mc], fb[mc] = cl[k], k
            else:
                nxt = k + 1 <= n - 1
                px[mc] = np.where(nxt, op[np.minimum(k + 1, n - 1)], cl[k])
                fb[mc] = np.where(nxt, k + 1, k)
            wy[mc] = np.where(rule_hit[r, j], 2, 3)
        fbar[s0:s0 + CHUNK], xpx[s0:s0 + CHUNK], why[s0:s0 + CHUNK] = fb, px, wy
    return {"fbar": fbar, "xpx": xpx, "why": why}


def greedy(ent: np.ndarray, fbar: np.ndarray) -> np.ndarray:
    """Одна позиция на пару: вход по триггеру t (бар входа t+1) только если t+1 > бара исполнения прошлого выхода."""
    keep, last = [], -1
    for i, t in enumerate(ent):
        if t >= last:
            keep.append(i)
            last = fbar[i]
    return np.asarray(keep, dtype=int)


def pnl_usdt(P: Dict, ent: np.ndarray, xpx: np.ndarray) -> np.ndarray:
    """PnL сделки в USDT: номинал 300, комиссия FEE на номинал входа и выхода (как freqtrade futures)."""
    e_s = P["op"][ent + 1]
    ratio = xpx / e_s                                               # = x_real / e_real
    ret = (xpx - e_s) / np.abs(e_s)
    return NOTIONAL * ret - FEE * NOTIONAL * (1.0 + ratio)


def rule_of(fam: str, ex: str) -> str:
    if fam.startswith("S15_") or (fam.startswith("S16_") and ex == "tst"):
        return "arr"
    return ex if ex in ("ema10", "piv") else "none"


def run_node_pair(P: Dict, nd: Dict, cut_mask: np.ndarray | None = None) -> Dict[str, np.ndarray]:
    """Сделки узла по паре-стороне (после прореживания одной позицией)."""
    setup, sgn, fam = CARRIERS[nd["car"]]
    trig = P["dets"][setup][0]
    allowed = regime_mask(P, nd["rg"]) & P["inwin"]
    if nd["vm"] > 0:
        allowed &= np.asarray(P["vol_rank"] >= nd["vm"], dtype=bool)
    if cut_mask is not None:
        allowed &= cut_mask
    ent = np.flatnonzero(trig & allowed)
    if len(ent) == 0:
        return {}
    S, TP = node_levels(P, fam, nd, ent)
    sim = simulate(P, ent, S, TP, rule_of(fam, nd["ex"]), nd["H"], rarr=rule_arr(P, fam, nd["ex"]))
    k = greedy(ent, sim["fbar"])
    ent_k = ent[k]
    out = {"t": ent_k, "fbar": sim["fbar"][k], "xpx": sim["xpx"][k], "why": sim["why"][k],
           "S": S[k], "TP": TP[k]}
    out["pnl"] = pnl_usdt(P, ent_k, out["xpx"])
    return out


# ----------------------------------------------------------------------------------------------
# regress — приёмка стенда к ступени 0
# ----------------------------------------------------------------------------------------------
def regress(a: argparse.Namespace) -> None:
    """Узел «барьер 24 бара, без стопа и тейка, выход по close бара t+24, издержки ступени 0» по всем вариантам,
    сторонам и режимам ступени 0 → сравнение с events.csv по ключу (пара, сторона, режим, вариант, бар)."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    ev = pd.read_csv(a.events, usecols=["pair", "side", "regime", "setup", "bar", "year", "fwd24", "cost", "atr_pct"])
    if a.pairs:
        ev = ev[ev["pair"].isin(pairs)]
    ev["usdt0"] = NOTIONAL * (ev["fwd24"] - ev["cost"]) * ev["atr_pct"]
    rows: List[Dict] = []
    t0 = time.time()
    for pi, pair in enumerate(pairs):
        df = load_pair(data_dir, pair)
        years = df.index.year.to_numpy()
        for sgn, side in ((1, "long"), (-1, "short")):
            P = build_pack(df, sgn, {"S1", "S4", "S6"}, need_all=(a.set if a.set == "v2" else True))
            fw = ic.forward_all(P["ctx"], (6, 12, 24))
            in_years = (years >= 2022) & (years <= 2026)
            for reg in ("ema50_200", "off"):
                reg_ok = (~np.isnan(P["reg_raw"]["ema50_200"])) if reg == "off" else (P["reg_raw"][reg] == sgn)
                allowed = reg_ok & fw["valid"] & in_years
                for name, (trig, _armed) in P["dets"].items():
                    ent = np.flatnonzero(trig & allowed)
                    if len(ent) == 0:
                        continue
                    nanv = np.full(len(ent), np.nan)
                    sim = simulate(P, ent, nanv, nanv, "none", ic.HOLD_BARS, fill="close")
                    k = greedy(ent, sim["fbar"])
                    t = ent[k]
                    e_s = P["op"][t + 1]
                    usdt = NOTIONAL * ((sim["xpx"][k] - e_s) - ic.COST_RT * np.abs(e_s)) / P["c_real"][t]
                    for tt, u, yb in zip(t, usdt, years[t]):
                        rows.append({"pair": pair, "side": side, "regime": reg, "setup": name, "bar": int(tt),
                                     "year": int(yb), "usdt1": float(u)})
        print(f"[{pi + 1}/{len(pairs)}] {pair}: строк стенда {len(rows)}, {time.time() - t0:.0f} с", flush=True)
    st = pd.DataFrame(rows)
    key = ["pair", "side", "regime", "setup", "bar"]
    m = ev.merge(st, on=key, how="outer", indicator=True)
    only0, only1 = int((m["_merge"] == "left_only").sum()), int((m["_merge"] == "right_only").sum())
    both = m[m["_merge"] == "both"]
    d = (both["usdt1"] - both["usdt0"]).abs()
    g = both.groupby(["side", "regime", "setup"]).agg(n=("bar", "size"), s0=("usdt0", "sum"), s1=("usdt1", "sum")).reset_index()
    rep = {
        "events_step0": int(len(ev)), "trades_stand": int(len(st)), "matched": int(len(both)),
        "only_step0": only0, "only_stand": only1,
        "sum_usdt_step0": float(both["usdt0"].sum()), "sum_usdt_stand": float(both["usdt1"].sum()),
        "max_abs_diff_usdt": float(d.max()) if len(d) else 0.0,
        "max_group_rel_diff": float(((g["s1"] - g["s0"]).abs() / g["s0"].abs().clip(lower=1e-9)).max()) if len(g) else 0.0,
        "groups": int(len(g)), "elapsed_s": round(time.time() - t0, 1),
    }
    rep["pass"] = bool(only0 == 0 and only1 == 0 and rep["max_abs_diff_usdt"] < 1e-6)
    (out / "regress.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    g.to_csv(out / "regress_groups.csv", index=False)
    if only0 or only1:
        m[m["_merge"] != "both"].head(200).to_csv(out / "regress_mismatch.csv", index=False)
    print(json.dumps(rep, ensure_ascii=False), flush=True)


# ----------------------------------------------------------------------------------------------
# Узлы, метрики
# ----------------------------------------------------------------------------------------------
def nodes_sweep1() -> List[str]:
    """Свип 1: на каждом носителе опорный узел + соседи по одной оси (стоп · выход · барьер · режим · vol_min)."""
    ids: List[str] = []
    for car, (_s, _g, fam) in CARRIERS.items():
        ex0, ex1 = EXITS[fam]
        base = dict(car=car, stop="struct", ex=ex0, H=24, rg="ema50_200", vm=0.0)
        var = [base,
               {**base, "stop": "atr2"}, {**base, "stop": "atr3"},
               {**base, "ex": ex1}, {**base, "ex": "bar"}, {**base, "H": 60},
               {**base, "rg": "off"}, {**base, "rg": "ema20_50"},
               {**base, "vm": 0.5}, {**base, "vm": 0.8}]
        for v in var:
            ids.append(node_id(v["car"], v["stop"], v["ex"], v["H"], v["rg"], v["vm"]))
    return ids


def pf(x: np.ndarray) -> float:
    g, l_ = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l_) if l_ > 0 else (float("inf") if g > 0 else float("nan"))


def node_metrics(tr: pd.DataFrame, eq: Dict[str, np.ndarray], tl: pd.DatetimeIndex) -> Dict:
    """Метрики узла: по годам N / PF / Σ / WR / средняя; IS: Σ, USDT/год, maxDD реализованный и K2′ (по эквити с
    открытыми позициями на сетке 2h), пик занятой маржи, класс гейта §4."""
    res: Dict = {"years": {}}
    for y in YEARS:
        x = tr.loc[tr["year"] == y, "pnl"].to_numpy()
        res["years"][str(y)] = {"n": int(len(x)), "pf": pf(x) if len(x) else float("nan"), "sum": float(x.sum()),
                                "wr": float((x > 0).mean()) if len(x) else float("nan"),
                                "mean": float(x.mean()) if len(x) else float("nan")}
    xi = tr.loc[tr["year"].isin(IS_YEARS), "pnl"].to_numpy()
    res["is_n"], res["is_sum"], res["is_pf"] = int(len(xi)), float(xi.sum()), pf(xi) if len(xi) else float("nan")
    res["usdt_per_year"] = float(xi.sum() / len(IS_YEARS))
    for lab, (d0, d1) in (("is", ("2022-01-01", "2026-01-01")), ("y2026", ("2026-01-01", "2027-01-01"))):
        msk = (tl >= pd.Timestamp(d0, tz="UTC")) & (tl < pd.Timestamp(d1, tz="UTC"))
        real = np.cumsum(eq["real"][msk])
        mtm = real + eq["unrl"][msk]
        res[f"dd_k2_{lab}"] = float((np.maximum.accumulate(mtm) - mtm).max()) if msk.any() else 0.0
        res[f"dd_real_{lab}"] = float((np.maximum.accumulate(real) - real).max()) if msk.any() else 0.0
        res[f"peak_margin_{lab}"] = float(eq["open"][msk].max() * STAKE) if msk.any() else 0.0
    pfs = [res["years"][str(y)]["pf"] for y in IS_YEARS]
    ns = [res["years"][str(y)]["n"] for y in IS_YEARS]
    pfs_f = [p if np.isfinite(p) else 0.0 for p in pfs]
    n_ok = min(ns) >= 100
    cls = "info"
    if n_ok and all(p >= 1.2 for p in pfs_f):
        cls = "A"
    elif n_ok and sum(p >= 1.0 for p in pfs_f) >= 3 and np.mean(pfs_f) >= 1.0:
        cls = "B"
    res["pf_min"], res["pf_mean"], res["n_min"], res["cls"] = float(min(pfs_f)), float(np.mean(pfs_f)), int(min(ns)), cls
    # таргеты пользователя (ориентиры): доход на достаточный капитал = пик маржи + 2 × K2′ maxDD, плечо 3 и 5
    cap3 = res["peak_margin_is"] + 2 * res["dd_k2_is"]
    res["cap3"] = cap3
    res["ret_cap3"] = float(res["usdt_per_year"] / cap3) if cap3 > 0 else float("nan")
    k5 = 5.0 / LEV
    cap5 = res["peak_margin_is"] + 2 * res["dd_k2_is"] * k5
    res["ret_cap5"] = float(res["usdt_per_year"] * k5 / cap5) if cap5 > 0 else float("nan")
    return res


def timeline(tf: str = "2h") -> pd.DatetimeIndex:
    return pd.date_range("2022-01-01", "2026-10-01", freq=tf, tz="UTC")


def add_equity(eq: Dict[str, np.ndarray], P: Dict, tl: pd.DatetimeIndex, o: Dict[str, np.ndarray]) -> None:
    """Вклад сделок пары в эквити узла на общей сетке 2h: реализованный PnL на баре исполнения выхода, нереализованный
    (по close, за вычетом комиссии входа) на барах удержания до выхода, число открытых позиций."""
    idx = P["index"]
    pos = np.searchsorted(tl.values, idx.values)
    ok_bar = (pos < len(tl)) & (tl.values[np.minimum(pos, len(tl) - 1)] == idx.values)
    cl, op = P["cl"], P["op"]
    for t, fb, pnl in zip(o["t"], o["fbar"], o["pnl"]):
        e = t + 1
        if ok_bar[fb]:
            eq["real"][pos[fb]] += pnl
        if fb > e:
            ks = np.arange(e, fb)
            ks = ks[ok_bar[ks]]
            if len(ks):
                e_s = op[e]
                u = NOTIONAL * (cl[ks] - e_s) / abs(e_s) - FEE * NOTIONAL
                eq["unrl"][pos[ks]] += u
                eq["open"][pos[ks]] += 1


def sweep(a: argparse.Namespace) -> None:
    """Прогон узлов: сделки всех пар → trades_<tag>.csv, метрики → nodes_<tag>.json."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.nodes == "sweep1":
        ids = nodes_sweep1()
    elif a.nodes.startswith("@"):
        ids = [x.strip() for x in Path(a.nodes[1:]).read_text().splitlines() if x.strip() and not x.startswith("#")]
    else:
        ids = a.nodes.split(";")
    nodes = [parse_node(x) for x in ids]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    tl = timeline(a.tf)
    eqs = {nd["id"]: {"real": np.zeros(len(tl)), "unrl": np.zeros(len(tl)), "open": np.zeros(len(tl))} for nd in nodes}
    rows: List[pd.DataFrame] = []
    t0 = time.time()
    for pi, pair in enumerate(pairs):
        df = load_pair(data_dir, pair, tf=a.tf, cut_days=a.cut_days)
        for sgn, side in ((1, "long"), (-1, "short")):
            nds = [nd for nd in nodes if CARRIERS[nd["car"]][1] == sgn]
            if not nds:
                continue
            fams = {CARRIERS[nd["car"]][2] for nd in nds}
            P = build_pack(df, sgn, fams, tf=a.tf)
            for nd in nds:
                o = run_node_pair(P, nd)
                if not o:
                    continue
                add_equity(eqs[nd["id"]], P, tl, o)
                t = o["t"]
                a_ = P["atr"][t]
                e_s = P["op"][t + 1]
                rows.append(pd.DataFrame({
                    "node": nd["id"], "pair": pair, "side": side, "t": t,
                    "entry_time": P["index"][t + 1], "exit_time": P["index"][o["fbar"]],
                    "year": P["years"][t + 1], "entry": np.abs(e_s), "exit": np.abs(o["xpx"]),
                    "pnl": o["pnl"], "why": [REASONS[w] for w in o["why"]], "bars": o["fbar"] - (t + 1),
                    "sl_atr": (e_s - o["S"]) / a_, "tp_atr": (o["TP"] - e_s) / a_,
                    "r_mult": (o["xpx"] - e_s) / (e_s - o["S"]),
                }))
        print(f"[{pi + 1}/{len(pairs)}] {pair}: {time.time() - t0:.0f} с", flush=True)
    tr = pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()
    tr.to_csv(out / f"trades_{a.tag}.csv", index=False)
    res = {}
    for nd in nodes:
        sub = tr[tr["node"] == nd["id"]] if len(tr) else tr
        m = node_metrics(sub, eqs[nd["id"]], tl) if len(sub) else {"cls": "empty"}
        if len(sub):
            m["why"] = sub[sub["year"].isin(IS_YEARS)]["why"].value_counts(normalize=True).round(3).to_dict()
            m["bars_mean"] = float(sub["bars"].mean())
            rm = sub.loc[sub["year"].isin(IS_YEARS), "r_mult"].replace([np.inf, -np.inf], np.nan).dropna()
            m["r_mean"] = float(rm.mean()) if len(rm) else float("nan")      # средний R (IS), стоп = 1R
        res[nd["id"]] = m
    (out / f"nodes_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"готово: {len(nodes)} узлов, {len(tr)} сделок, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# controls — контроли ступени 2
# ----------------------------------------------------------------------------------------------
def shuffle_daily(vals: np.ndarray, day_year: np.ndarray, rng: np.random.Generator, block: int = 5) -> np.ndarray:
    """Плацебо режима: дни с готовым режимом внутри каждого года перемешаны блоками по `block` дней (доля та же)."""
    out = vals.copy()
    for y in np.unique(day_year):
        pos = np.flatnonzero((day_year == y) & ~np.isnan(vals))
        if len(pos) < 2:
            continue
        blocks = [pos[i:i + block] for i in range(0, len(pos), block)]
        perm = rng.permutation(len(blocks))
        out[pos] = np.concatenate([vals[blocks[i]] for i in perm])
    return out


def controls(a: argparse.Namespace) -> None:
    """Контроли на узлах: по каждому узлу и году — средний PnL сделки узла против распределений (D розыгрышей)
    плацебо режима, плацебо триггера и случайного входа той же частоты; доля 10 лучших дней."""
    data_dir, out = Path(a.data), Path(a.out)
    ids = [x.strip() for x in Path(a.nodes[1:]).read_text().splitlines() if x.strip() and not x.startswith("#")] \
        if a.nodes.startswith("@") else a.nodes.split(";")
    nodes = [parse_node(x) for x in ids]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    D = a.draws
    rng = np.random.default_rng(a.seed)
    tr_all = pd.read_csv(out / f"trades_{a.src}.csv", usecols=["node", "pair", "year", "pnl", "sl_atr", "tp_atr", "exit_time"])
    ykeys = [str(y) for y in YEARS] + ["IS"]
    acc = {nd["id"]: {k: {ky: [np.zeros(D), np.zeros(D)] for ky in ykeys} for k in ("reg", "trg", "rnd")} for nd in nodes}
    t0 = time.time()
    for pi, pair in enumerate(pairs):
        df = load_pair(data_dir, pair)
        for sgn, side in ((1, "long"), (-1, "short")):
            nds = [nd for nd in nodes if CARRIERS[nd["car"]][1] == sgn]
            if not nds:
                continue
            P = build_pack(df, sgn, {CARRIERS[nd["car"]][2] for nd in nds})
            yrs = P["years"]
            for nd in nds:
                setup, _sg, fam = CARRIERS[nd["car"]]
                trig, armed = P["dets"][setup]
                nt = tr_all[(tr_all["node"] == nd["id"]) & (tr_all["pair"] == pair)]
                ne_y = nt.groupby("year").size().to_dict()
                vm_ok = np.asarray(P["vol_rank"] >= nd["vm"], dtype=bool) if nd["vm"] > 0 else np.ones(P["n"], bool)
                base_ok = P["inwin"] & vm_ok
                rule = rule_of(fam, nd["ex"])
                rarr = rule_arr(P, fam, nd["ex"])
                A = acc[nd["id"]]
                # (1) плацебо режима: исходы всех триггеров окна посчитаны один раз, в розыгрыше меняется только маска
                if nd["rg"] in ("ema50_200", "ema20_50"):
                    ent_all = np.flatnonzero(trig & base_ok)
                    if len(ent_all):
                        S, TP = node_levels(P, fam, nd, ent_all)
                        sim = simulate(P, ent_all, S, TP, rule, nd["H"], rarr=rarr)
                        pnl_all = pnl_usdt(P, ent_all, sim["xpx"])
                        dvals = P["reg_d"][nd["rg"]].to_numpy(float)
                        for d in range(D):
                            sh = _proj(shuffle_daily(dvals, P["day_year"], rng), P["day_pos"])
                            msk = (sh[ent_all] == sgn)
                            idx = np.flatnonzero(msk)
                            if len(idx) == 0:
                                continue
                            k = greedy(ent_all[idx], sim["fbar"][idx])
                            sel = idx[k]
                            yy = yrs[ent_all[sel] + 1]
                            for y in YEARS:
                                mm = yy == y
                                A["reg"][str(y)][0][d] += pnl_all[sel][mm].sum()
                                A["reg"][str(y)][1][d] += mm.sum()
                            mi = np.isin(yy, IS_YEARS)
                            A["reg"]["IS"][0][d] += pnl_all[sel][mi].sum()
                            A["reg"]["IS"][1][d] += mi.sum()
                allowed = regime_mask(P, nd["rg"]) & base_ok
                # (2) плацебо триггера: случайный бар окна «режим + коррекция», та же численность по паре-году
                pop = np.flatnonzero(armed & allowed)
                # (3) случайный вход: любой бар с готовым режимом (без знака), расстояния стопа / тейка из сделок узла
                pop_r = np.flatnonzero(regime_mask(P, "off") & P["inwin"])
                nd_tr = tr_all[(tr_all["node"] == nd["id"]) & tr_all["year"].isin(IS_YEARS)]
                sl_d = nd_tr["sl_atr"].to_numpy(float)
                tp_d = nd_tr["tp_atr"].to_numpy(float)
                for y, ne in ne_y.items():
                    y = int(y)
                    if y not in YEARS:
                        continue
                    for kind, pp in (("trg", pop), ("rnd", pop_r)):
                        pp_y = pp[yrs[pp + 1] == y]
                        if len(pp_y) == 0:
                            continue
                        smp = rng.choice(pp_y, size=(D, ne), replace=True).ravel()
                        if kind == "trg":
                            S, TP = node_levels(P, fam, nd, smp)
                        else:
                            if nd["stop"] == "struct":
                                pick = rng.integers(0, len(sl_d), size=len(smp)) if len(sl_d) else np.zeros(len(smp), int)
                                sa = sl_d[pick] if len(sl_d) else np.full(len(smp), 2.0)
                                ta = tp_d[pick] if len(tp_d) else np.full(len(smp), np.nan)
                            else:
                                sa = np.full(len(smp), float(nd["stop"][3:]))
                                pick = rng.integers(0, len(tp_d), size=len(smp)) if len(tp_d) else np.zeros(len(smp), int)
                                ta = tp_d[pick] if len(tp_d) else np.full(len(smp), np.nan)
                            S, TP = node_levels(P, fam, nd, smp, stop_atr=sa, take_atr=ta)
                        sim = simulate(P, smp, S, TP, rule, nd["H"], rarr=rarr)
                        pn = pnl_usdt(P, smp, sim["xpx"]).reshape(D, ne)
                        A[kind][str(y)][0] += pn.sum(1)
                        A[kind][str(y)][1] += ne
                        if y in IS_YEARS:
                            A[kind]["IS"][0] += pn.sum(1)
                            A[kind]["IS"][1] += ne
        print(f"[{pi + 1}/{len(pairs)}] {pair}: {time.time() - t0:.0f} с", flush=True)
    res: Dict = {}
    for nd in nodes:
        nt = tr_all[tr_all["node"] == nd["id"]]
        r: Dict = {}
        for ky in ykeys:
            x = nt[nt["year"].isin(IS_YEARS)]["pnl"] if ky == "IS" else nt[nt["year"] == int(ky)]["pnl"]
            cell = {"n": int(len(x)), "mean": float(x.mean()) if len(x) else float("nan")}
            for kind in ("reg", "trg", "rnd"):
                s, c = acc[nd["id"]][kind][ky]
                ok = c > 0
                if ok.sum() < D // 2:
                    continue
                mv = s[ok] / c[ok]
                cell[kind] = {"p50": float(np.quantile(mv, 0.5)), "p95": float(np.quantile(mv, 0.95)),
                              "gt95": bool(cell["mean"] > np.quantile(mv, 0.95)) if len(x) else False}
            r[ky] = cell
        isx = nt[nt["year"].isin(IS_YEARS)].copy()
        if len(isx):
            day = pd.to_datetime(isx["exit_time"], utc=True).dt.floor("D")
            dsum = isx.groupby(day)["pnl"].sum().sort_values(ascending=False)
            tot = float(isx["pnl"].sum())
            r["top10_days_share"] = float(dsum.head(10).sum() / tot) if tot != 0 else float("nan")
        res[nd["id"]] = r
    (out / f"controls_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"готово: контроли {len(nodes)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"controls_{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# diag — разбор «узел хуже p50 плацебо триггера»: исходы ВСЕХ баров окна против сделок узла по дистанции входа
# ----------------------------------------------------------------------------------------------
def diag(a: argparse.Namespace) -> None:
    """Для узла: все бары окна «режим + коррекция» (популяция плацебо триггера) и триггеры узла (без прореживания) —
    средний PnL по годам и по терцилям дистанции входа над экстремумом коррекции (в ATR; терцили — по популяции IS).
    Отвечает, объясняется ли разрыв узел ↔ плацебо ценой входа (вход на пробое выше по окну), а не дефектом стенда."""
    data_dir, out = Path(a.data), Path(a.out)
    nd = parse_node(a.node)
    setup, sgn, fam = CARRIERS[nd["car"]]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rows: List[pd.DataFrame] = []
    for pair in pairs:
        P = build_pack(load_pair(data_dir, pair), sgn, {fam})
        trig, armed = P["dets"][setup]
        allowed = regime_mask(P, nd["rg"]) & P["inwin"]
        if nd["vm"] > 0:
            allowed &= np.asarray(P["vol_rank"] >= nd["vm"], dtype=bool)
        for kind, msk in (("pop", armed & allowed), ("trig", trig & allowed)):
            ent = np.flatnonzero(msk)
            if len(ent) == 0:
                continue
            S, TP = node_levels(P, fam, nd, ent)
            sim = simulate(P, ent, S, TP, rule_of(fam, nd["ex"]), nd["H"])
            e_px = P["op"][ent + 1]
            ext = P["lv"][fam]["corr_ext"][ent]
            rows.append(pd.DataFrame({"kind": kind, "pair": pair, "year": P["years"][ent + 1],
                                      "dist": (e_px - ext) / P["atr"][ent], "pnl": pnl_usdt(P, ent, sim["xpx"]),
                                      "why": [REASONS[w] for w in sim["why"]]}))
    d = pd.concat(rows, ignore_index=True)
    is_pop = d[(d["kind"] == "pop") & d["year"].isin(IS_YEARS)]
    edges = np.quantile(is_pop["dist"].dropna(), [1 / 3, 2 / 3])
    d["bin"] = np.digitize(d["dist"], edges)
    md = [f"# ICI разбор плацебо триггера: `{a.node}`\n",
          f"Дистанция входа над экстремумом коррекции, ATR; терцили популяции IS: ≤ {edges[0]:.2f} · {edges[0]:.2f}–{edges[1]:.2f} · > {edges[1]:.2f}. "
          "Ячейка: N · средний PnL сделки, USDT (без прореживания одной позицией).\n",
          "| год | популяция: все | терциль 1 | терциль 2 | терциль 3 | триггеры: все | дистанция триггеров (медиана) | триггеры в терцили 3 |",
          "|---|---|---|---|---|---|---|---|"]
    for y in list(YEARS) + ["IS"]:
        sel = d["year"].isin(IS_YEARS) if y == "IS" else (d["year"] == y)
        p, t = d[sel & (d["kind"] == "pop")], d[sel & (d["kind"] == "trig")]
        cells = [f"{len(p)} · {p['pnl'].mean():+.2f}"]
        for b in (0, 1, 2):
            pb = p[p["bin"] == b]
            cells.append(f"{len(pb)} · {pb['pnl'].mean():+.2f}" if len(pb) else "—")
        t3 = t[t["bin"] == 2]
        cells += [f"{len(t)} · {t['pnl'].mean():+.2f}" if len(t) else "—", f"{t['dist'].median():.2f}" if len(t) else "—",
                  f"{len(t3)} · {t3['pnl'].mean():+.2f}" if len(t3) else "—"]
        md.append(f"| {y} | " + " | ".join(cells) + " |")
    md.append("")
    md.append("Причины выхода IS (доли): популяция — " + ", ".join(f"{k} {v:.2f}" for k, v in
              is_pop["why"].value_counts(normalize=True).items()) + "; триггеры — " + ", ".join(
              f"{k} {v:.2f}" for k, v in d[(d['kind'] == 'trig') & d['year'].isin(IS_YEARS)]["why"].value_counts(normalize=True).items()))
    txt = "\n".join(md)
    (out / f"diag_{a.tag}.md").write_text(txt, encoding="utf-8")
    print(txt)


# ----------------------------------------------------------------------------------------------
# report — компактные таблицы узлов
# ----------------------------------------------------------------------------------------------
def _f(x: float, d: int = 2) -> str:
    return "—" if x is None or not np.isfinite(x) else f"{x:.{d}f}"


def report(a: argparse.Namespace) -> None:
    """Таблица узлов свипа: N / PF по годам IS и 2026, USDT/год (IS), PF IS, K2′ DD, капитал и доход на капитал (плечо 3 / 5),
    причины выхода, класс гейта §4. Опционально — пара × год (N · Σ) для узлов из --pairs_for."""
    out = Path(a.out)
    res = json.loads((out / f"nodes_{a.tag}.json").read_text(encoding="utf-8"))
    md: List[str] = [f"# ICI стенд — узлы `{a.tag}` (стейк 100 × 3, 36 пар; PF / N по годам входа; IS 2022–2025)\n",
                     "| узел | N 22/23/24/25 · 26 | PF 22/23/24/25 · 26 | Σ 26 | USDT/год IS | PF IS | K2′ DD | капитал ×3 | доход/кап ×3 · ×5 | выходы IS (стоп/тейк/правило/барьер) | R ср. IS | класс |",
                     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for nid, m in res.items():
        if m.get("cls") == "empty":
            md.append(f"| `{nid}` | 0 | — | — | — | — | — | — | — | — | — | empty |")
            continue
        Y = m["years"]
        ns = "/".join(str(Y[str(y)]["n"]) for y in IS_YEARS) + f" · {Y['2026']['n']}"
        ps = "/".join(_f(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {_f(Y['2026']['pf'])}"
        w = m.get("why", {})
        ws = "/".join(f"{w.get(k, 0):.2f}" for k in ("stop", "take", "rule", "barrier"))
        md.append(f"| `{nid}` | {ns} | {ps} | {Y['2026']['sum']:+.0f} | {m['usdt_per_year']:+.0f} | {_f(m['is_pf'])} | {m['dd_k2_is']:.0f} | "
                  f"{m['cap3']:.0f} | {100 * m['ret_cap3']:+.0f} % · {100 * m['ret_cap5']:+.0f} % | {ws} | {_f(m.get('r_mean', float('nan')))} | {m['cls']} |")
    md.append("")
    if a.pairs_for:
        tr = pd.read_csv(out / f"trades_{a.tag}.csv", usecols=["node", "pair", "year", "pnl"])
        for nid in a.pairs_for.split(";"):
            sub = tr[tr["node"] == nid]
            if sub.empty:
                continue
            g = sub.groupby(["pair", "year"])["pnl"].agg(["size", "sum"]).reset_index()
            md.append(f"## пара × год: `{nid}` (N · Σ USDT)\n")
            md.append("| пара | " + " | ".join(str(y) for y in YEARS) + " | Σ IS |")
            md.append("|---|" + "---|" * (len(YEARS) + 1))
            for pair in sorted(g["pair"].unique()):
                gp = g[g["pair"] == pair].set_index("year")
                cells = [f"{int(gp.loc[y, 'size'])} · {gp.loc[y, 'sum']:+.0f}" if y in gp.index else "—" for y in YEARS]
                s_is = gp.loc[[y for y in IS_YEARS if y in gp.index], "sum"].sum()
                md.append(f"| {pair} | " + " | ".join(cells) + f" | {s_is:+.0f} |")
            pos = sub[sub["year"].isin(IS_YEARS)].groupby("pair")["pnl"].sum()
            md.append(f"\nпар с Σ IS > 0: {int((pos > 0).sum())} из {len(pos)}\n")
    txt = "\n".join(md)
    (out / f"report_{a.tag}.md").write_text(txt, encoding="utf-8")
    print(txt)


def main() -> None:
    ap = argparse.ArgumentParser(description="ICI — стенд денег и контроли")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("regress")
    r.add_argument("--data", required=True)
    r.add_argument("--events", required=True)
    r.add_argument("--out", required=True)
    r.add_argument("--pairs", default="")
    r.add_argument("--set", default="v1", choices=("v1", "v2"), help="набор детекторов: v1 — S1–S8, v2 — S9–S16")
    s = sp.add_parser("sweep")
    s.add_argument("--data", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--tag", required=True)
    s.add_argument("--nodes", default="sweep1")
    s.add_argument("--pairs", default="")
    s.add_argument("--cut_days", type=int, default=0)
    s.add_argument("--tf", default="2h", help="ТФ триггера (2h; 1h — информация для финалистов)")
    c = sp.add_parser("controls")
    c.add_argument("--data", required=True)
    c.add_argument("--out", required=True)
    c.add_argument("--tag", required=True)
    c.add_argument("--src", required=True, help="tag свипа с trades_<src>.csv")
    c.add_argument("--nodes", required=True)
    c.add_argument("--pairs", default="")
    c.add_argument("--draws", type=int, default=200)
    c.add_argument("--seed", type=int, default=42)
    rp = sp.add_parser("report")
    rp.add_argument("--out", required=True)
    rp.add_argument("--tag", required=True)
    rp.add_argument("--pairs_for", default="", help="узлы через ; — таблица пара × год")
    dg = sp.add_parser("diag")
    dg.add_argument("--data", required=True)
    dg.add_argument("--out", required=True)
    dg.add_argument("--tag", required=True)
    dg.add_argument("--node", required=True)
    dg.add_argument("--pairs", default="")
    a = ap.parse_args()
    {"regress": regress, "sweep": sweep, "controls": controls, "report": report, "diag": diag}[a.cmd](a)


if __name__ == "__main__":
    main()
