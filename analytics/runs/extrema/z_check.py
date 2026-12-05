#!/usr/bin/env python3
"""
Extrema_Swing цикл 3 — приёмка детекторов Z1–Z7 и стенда (бриф v3 §3: «приёмка стенда новых детекторов (2 узла × BTC + ZEC
пошагово) → иначе стоп»). Три проверки, пары BTC и ZEC:

causal   причинность всех детекторов: каждое значение каждой оси брифа (варианты `VARIANTS`) считается на полных данных и на
         данных, обрезанных по 4 датам; триггеры, стопы, опоры, импульсы, окна сетапа и режим на барах обрезанного ряда обязаны
         совпасть бит-в-бит (любое заглядывание в будущее даёт расхождение у края обрезки).
z1loop   независимая побарная реализация Z1 в обычных ценах (шорт, без знакового пространства; своя проекция старших ТФ —
         поиск последнего закрытого периода по меткам; состояние эпизода креста в цикле) против `extrema_core._z1`:
         те же бары триггера и стопы на 8 вариантах (все типы ретеста, все триггеры, объём, 4h-средняя, дословное правило,
         режим off).
exec     пошаговое исполнение двух узлов стенда (цикл по барам, обычные цены): Z1 опорный (структурный стоп, тейк 2R, барьер
         240 ч) и Z1 «любой ретест + пробой лоу» (стоп 2 ATR, трейлинг по максимумам ZigZag 2 ATR, барьер 120 ч) против
         `z_stand.run_node`: бары входа / выхода, причины, PnL; ещё три узла покрывают выходы тейк 2R, «высота импульса» (Z5)
         и «до опоры» (Z3).

Запуск (ВПС2, контейнер): python3 analytics/runs/extrema/z_check.py --data <dir> --out runs/extrema/z0chk
"""
from __future__ import annotations

import argparse
import bisect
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
from analytics.runs.extrema import z_stand as zs  # noqa: E402
from analytics.runs.ici.ici_events import load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402
from analytics.signals import outside_bar_short, pinbar_short, ppr_short  # noqa: E402

PAIRS = ("BTC", "ZEC")
CUTS = ("2022-07-01 06:00", "2023-03-15 14:00", "2024-06-10 00:00", "2025-02-01 20:00")
# все значения осей брифа §1 (каждое хотя бы раз) + зеркало Z1
VARIANTS: List[Tuple[str, str, int, str]] = [
    ("Z1", "ref", -1, "2h"), ("Z1", "M:e200d", -1, "2h"), ("Z1", "M:e50_4h", -1, "2h"), ("Z1", "M:e200_4h", -1, "2h"),
    ("Z1", "rt:any", -1, "2h"), ("Z1", "rt:fake", -1, "2h"), ("Z1", "tr:b", -1, "2h"), ("Z1", "tr:c", -1, "2h"),
    ("Z1", "vol:1", -1, "2h"), ("Z1", "rg:4h", -1, "2h"), ("Z1", "M:e50_4h,rg:1d", -1, "2h"), ("Z1", "rl:lit", -1, "2h"),
    ("Z1", "rg:off,rt:any", -1, "2h"), ("Z1", "ref", 1, "2h"), ("Z1", "rt:any,tr:b", 1, "2h"),
    ("Z2", "ref", -1, "2h"), ("Z2", "f:0.0003", -1, "2h"), ("Z2", "f:0.001", -1, "2h"), ("Z2", "k:1", -1, "2h"),
    ("Z2", "k:3", -1, "2h"), ("Z2", "w:lh", -1, "2h"), ("Z2", "rsi:75", -1, "2h"), ("Z2", "tr:eng", -1, "2h"),
    ("Z3", "ref", -1, "2h"), ("Z3", "L:zz", -1, "2h"), ("Z3", "L:h60d", -1, "2h"), ("Z3", "brk:close", -1, "2h"),
    ("Z3", "vol:1", -1, "2h"), ("Z3", "asia:1", -1, "2h"), ("Z3", "tr:retest", -1, "2h"), ("Z3", "rg:dc", -1, "2h"),
    ("Z4", "ref", -1, "1h"), ("Z4", "ref", -1, "2h"), ("Z4", "L:m48", -1, "1h"), ("Z4", "cand:1", -1, "2h"),
    ("Z5", "ref", -1, "2h"), ("Z5", "imp:0.07", -1, "2h"), ("Z5", "imp:0.15", -1, "2h"), ("Z5", "fund:1", -1, "2h"),
    ("Z5", "tr:retest", -1, "2h"),
    ("Z6", "ref", -1, "2h"), ("Z6", "L:h20d", -1, "2h"), ("Z6", "L:h60d", -1, "2h"), ("Z6", "rsi:4h", -1, "2h"),
    ("Z7", "ref", -1, "2h"), ("Z7", "rise:0.15", -1, "2h"), ("Z7", "rise:0.25", -1, "2h"), ("Z7", "f:0.0003", -1, "2h"),
    ("Z7", "body:1.0", -1, "2h"), ("Z7", "body:2.0", -1, "2h"), ("Z7", "tr:retest", -1, "2h"),
]
# цикл 4 (бриф v4 §3 w0, `--vset v4`): Z1 на ТФ входа 4h (все значения осей брифа v4 §2) + EMA100 4h на 2h; старшие ТФ на ТФ ≠ 2h —
# из ряда 2h той же пары, как у стенда (`z_stand.HTF_SRC_TF`)
VARIANTS_V4: List[Tuple[str, str, int, str]] = [
    ("Z1", "M:e200_4h,rt:fake", -1, "4h"), ("Z1", "M:e50_4h,rt:fake", -1, "4h"), ("Z1", "M:e100_4h,rt:fake", -1, "4h"),
    ("Z1", "M:e200_4h,rg:off,rt:fake", -1, "4h"), ("Z1", "M:e100_4h,rg:off,rt:fake", -1, "4h"), ("Z1", "M:e200_4h,rt:any", -1, "4h"),
    ("Z1", "M:e200_4h,rt:fake,tr:b", -1, "4h"), ("Z1", "M:e200_4h,rt:fake,tr:c", -1, "4h"), ("Z1", "M:e200_4h,rt:fake,fw:6", -1, "4h"),
    ("Z1", "M:e200_4h,rg:off,rt:fake,fw:6", -1, "4h"),
    ("Z1", "M:e100_4h,rt:fake", -1, "2h"), ("Z1", "M:e100_4h,rg:off,rt:fake", -1, "2h"),
]
VSET: Dict[str, List[Tuple[str, str, int, str]]] = {"v3": VARIANTS, "v4": VARIANTS_V4}


def read_fund(data_dir: Path, pair: str) -> pd.DataFrame | None:
    p = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
    return pd.read_feather(p) if p.exists() else None


def _eq(a: np.ndarray, b: np.ndarray) -> bool:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return bool(np.array_equal(np.isnan(a), np.isnan(b)) and np.array_equal(a[~np.isnan(a)], b[~np.isnan(b)]))


def _htf_src(data_dir: Path, pair: str, tf: str, vset: str) -> pd.DataFrame | None:
    """Источник старших ТФ: v3 — бары самого ТФ (как приёмка цикла 3); v4 — как стенд (ряд 2h при ТФ ≠ 2h)."""
    return load_pair(data_dir, pair, zs.HTF_SRC_TF) if vset == "v4" and tf != zs.HTF_SRC_TF else None


def causal(data_dir: Path, vset: str = "v3") -> Dict:
    rep: Dict = {}
    variants = VSET[vset]
    for pair in PAIRS:
        fund = read_fund(data_dir, pair)
        for tf in ("2h", "1h", "4h"):
            vs = [v for v in variants if v[3] == tf]
            if not vs:
                continue
            df = load_pair(data_dir, pair, tf)
            hs = _htf_src(data_dir, pair, tf, vset)
            full = xc.z_context(df, tf, fund, hs)
            for cut in CUTS:
                dfc = df[df.index < pd.Timestamp(cut, tz="UTC")]
                K = len(dfc)
                zc = xc.z_context(dfc, tf, fund, None if hs is None else hs[hs.index < pd.Timestamp(cut, tz="UTC")])
                for z, v, sgn, _ in vs:
                    a, b = xc.z_detect(full, z, v, sgn), xc.z_detect(zc, z, v, sgn)
                    key = f"{pair}|{tf}|{z}|{v}|{sgn}"
                    r = rep.setdefault(key, {"ok": True, "n_trig_full": int(a["trig"].sum()), "bad": []})
                    checks = {"trig": np.array_equal(a["trig"][:K], b["trig"]), "armed": np.array_equal(a["armed"][:K], b["armed"]),
                              "regime": (a["regime"] is None and b["regime"] is None)
                              or (a["regime"] is not None and np.array_equal(a["regime"][:K], b["regime"])),
                              "stop_s": _eq(a["stop_s"][:K], b["stop_s"]), "sup_s": _eq(a["sup_s"][:K], b["sup_s"]),
                              "imp": _eq(a["imp"][:K], b["imp"])}
                    for k, ok in checks.items():
                        if not ok:
                            r["ok"] = False
                            r["bad"].append(f"{cut}:{k}")
    return {"pass": all(r["ok"] for r in rep.values()), "n": len(rep), "cases": rep}


# ----------------------------------------------------------------------------------------------
# z1loop — независимая побарная реализация Z1 (шорт, обычные цены)
# ----------------------------------------------------------------------------------------------
def _proj_lookup(htf: pd.Series, index: pd.DatetimeIndex) -> np.ndarray:
    """Значение последнего закрытого периода: метка L1 = последняя ≤ времени бара, значение — строки перед L1."""
    labels = list(htf.index.asi8)
    vals = htf.to_numpy(float)
    out = np.full(len(index), np.nan)
    for i, t in enumerate(index.asi8):
        k = bisect.bisect_right(labels, t) - 1          # L1
        if k - 1 >= 0:
            out[i] = vals[k - 1]
    return out


def z1_loop(df: pd.DataFrame, p: Dict) -> Tuple[np.ndarray, np.ndarray]:
    """Z1 шорт по барам: (бары триггера, стопы в обычных ценах)."""
    n = len(df)
    o, h, l, c, v = (df[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
    atr = mc.atr(df, 14).to_numpy(float)
    d1 = xc.htf_bars(df, "1D")
    atr_d = _proj_lookup(mc.atr(d1, 14), df.index)
    vma = pd.Series(v).rolling(20, min_periods=20).mean().to_numpy(float)
    rule_m, per = xc.Z1_M[p["M"]]
    bm = xc.htf_bars(df, rule_m)
    M = _proj_lookup(mc.ema(bm["close"], per), df.index)
    if p["rg"] != "off":
        rr = rule_m if p["rg"] == "auto" else {"1d": "1D", "4h": "4h"}[p["rg"]]
        br = xc.htf_bars(df, rr)
        e50 = _proj_lookup(mc.ema(br["close"], 50), df.index)
        e200 = _proj_lookup(mc.ema(br["close"], 200), df.index)
        cR = _proj_lookup(br["close"], df.index)
    cand = (pinbar_short.compute(df).fillna(False) | outside_bar_short.compute(df).fillna(False)
            | ppr_short.compute(df).fillna(False)).to_numpy(bool)
    trig_bars, stops = [], []
    trig_set = set()
    in_regime, ep_armed, ep_touched = False, False, False
    armed = np.zeros(n, dtype=bool)
    windows: List[List] = []                                  # [бар касания, крайний бар окна, уровень (б)]
    for t in range(n):
        if p["rg"] == "off":
            reg = np.isfinite(M[t])
            if reg and not in_regime:
                ep_touched = False
            in_regime = reg
            arm = reg
        else:
            reg = bool(np.isfinite(e50[t]) and np.isfinite(e200[t]) and e50[t] < e200[t])
            if reg and not in_regime:
                ep_armed, ep_touched = False, False
            in_regime = reg
            beyond = reg and cR[t] < min(e50[t], e200[t])
            if p["rl"] == "since":
                ep_armed = ep_armed or beyond
                arm = reg and ep_armed
            else:
                arm = beyond
        armed[t] = arm
        touch = False
        if arm and np.isfinite(atr_d[t]) and np.isfinite(M[t]) and h[t] >= M[t] - xc.Z_TOUCH_ATR_D * atr_d[t] and c[t] < M[t]:
            if p["rt"] == "fake":
                touch = any(t - k >= 0 and c[t - k] > M[t - k] for k in range(1, int(p["fw"]) + 1))
            else:
                touch = t >= 1 and c[t - 1] < M[t - 1]
            if touch and p["rt"] == "first":
                if ep_touched:
                    touch = False
                else:
                    ep_touched = True
        if touch:
            if p["tr"] == "a":
                windows.append([t, t, np.nan])
            elif p["tr"] == "b":
                if t >= 3:
                    windows.append([t, t + 6, l[t - 3:t].min()])
            else:
                windows.append([t, t + 6, np.nan])
        keep: List[List] = []
        fired = False
        for w in windows:
            t0, last, ref = w
            if t > last:
                continue
            if p["tr"] == "a":
                hit = bool(cand[t] or (c[t] < o[t] and c[t] <= l[t] + (h[t] - l[t]) / 3.0))
            elif p["tr"] == "b":
                hit = bool(armed[t] and c[t] < ref)
            else:
                hit = bool(t >= 1 and armed[t] and c[t] < M[t] and c[t - 1] > M[t - 1])
            if hit:
                if not (p["vol"] and not (v[t] >= 1.5 * vma[t])) and not fired and t not in trig_set:
                    fired = True
                    trig_set.add(t)
                    trig_bars.append(t)
                    stops.append(h[t0:t + 1].max() + xc.STRUCT_PAD_Z * atr[t])
                continue                                         # окно касания закрыто первым срабатыванием
            if t < last:
                keep.append(w)
        windows = keep
    ok = np.isfinite(np.asarray(stops, float)) & np.isfinite(atr[np.asarray(trig_bars, int)]) if trig_bars else np.zeros(0, bool)
    return np.asarray(trig_bars, int)[ok], np.asarray(stops, float)[ok]


Z1_LOOP_VARS = ("ref", "rt:any,tr:b", "rt:fake,tr:c", "rt:any,vol:1", "M:e200_4h,rt:any", "M:e200d,rl:lit,rt:any",
                "M:e50d,rg:off,rt:any", "rt:any,tr:c,rg:4h")


def z1loop(data_dir: Path, vset: str = "v3") -> Dict:
    """v4: побарная реализация строит старшие ТФ из баров самого ТФ входа (4h-файл), векторная — как стенд (ресэмпл 2h): совпадение
    проверяет и детектор, и равенство баров 4h-файла ресэмплу 2h на барах триггера."""
    rep: Dict = {}
    cases = ([(v, "2h") for v in Z1_LOOP_VARS] if vset == "v3"
             else [(v, tf) for z, v, sgn, tf in VARIANTS_V4 if z == "Z1" and sgn == -1])
    for pair in PAIRS:
        fund = read_fund(data_dir, pair)
        for tf in sorted({tf for _, tf in cases}):
            df = load_pair(data_dir, pair, tf)
            zc = xc.z_context(df, tf, fund, _htf_src(data_dir, pair, tf, vset))
            for v in [v for v, t in cases if t == tf]:
                p = xc.z_params("Z1", v)
                tb, st = z1_loop(df, p)
                d = xc.z_detect(zc, "Z1", v, -1)
                tv = np.flatnonzero(d["trig"])
                sv = -d["stop_s"][tv]
                same_bars = bool(np.array_equal(tb, tv))
                dmax = float(np.abs(st - sv).max()) if same_bars and len(tv) else (0.0 if same_bars else float("nan"))
                key = f"{pair}|{v}" if vset == "v3" else f"{pair}|{tf}|{v}"
                rep[key] = {"n_loop": int(len(tb)), "n_vec": int(len(tv)), "bars_equal": same_bars, "max_abs_stop_diff": dmax,
                            "only_loop": [int(x) for x in sorted(set(tb) - set(tv))][:10],
                            "only_vec": [int(x) for x in sorted(set(tv) - set(tb))][:10]}
    ok = all(r["bars_equal"] and r["max_abs_stop_diff"] < 1e-9 for r in rep.values())
    return {"pass": ok, "cases": rep}


# ----------------------------------------------------------------------------------------------
# exec — пошаговое исполнение двух узлов
# ----------------------------------------------------------------------------------------------
EXEC_NODES = (zs.node_id("Z1", "ref", st="struct", tp="r2", bh=240),
              zs.node_id("Z1", "rt:any,tr:b", st="2", tp="trail", bh=120),
              # покрытие выходов, не сработавших в двух узлах брифа: тейк R-кратный, «высота импульса» (Z5), «до опоры» (Z3)
              zs.node_id("Z1", "rt:any", st="struct", tp="r2", bh=240),
              zs.node_id("Z5", "ref", st="struct", tp="imp", bh=120),
              zs.node_id("Z3", "ref", st="struct", tp="sup", bh=120))
# цикл 4 (v4): W0 на ТФ входа 4h; без креста + стоп 2 ATR + трейлинг + барьер 240 ч на 4h; 3R на 4h; EMA100 4h на 2h
EXEC_NODES_V4 = (zs.node_id("Z1", "M:e200_4h,rt:fake", tf="4h", st="struct", tp="r2", bh=480),
                 zs.node_id("Z1", "M:e200_4h,rg:off,rt:fake", tf="4h", st="2", tp="trail", bh=240),
                 zs.node_id("Z1", "M:e200_4h,rt:fake,fw:6", tf="4h", st="struct", tp="r3", bh=480),
                 zs.node_id("Z1", "M:e100_4h,rt:fake", tf="2h", st="struct", tp="r2", bh=480))


def naive_short(P: Dict, nd: Dict) -> List[Dict]:
    """Шорт по барам в обычных ценах: одна позиция на пару, стоп / тейк по high / low (оба → стоп, открытие за уровнем → open),
    трейлинг к подтверждённым максимумам ZigZag 2 ATR (+ 0.5 ATR14 бара подтверждения) со следующего бара, барьер, конец данных."""
    df = P["df"]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    n = len(df)
    atr = mc.atr(df, 14).to_numpy(float)
    years = df.index.year.to_numpy()
    d = xc.z_detect(P["zc"], nd["z"], nd["v"], -1)
    piv = xc.pivots_zigzag(df, 2.0, "hl", atr)
    mx = piv[piv["kind"] == 1]
    trail_at = {int(r.conf_idx): float(r.price) + 0.5 * atr[int(r.conf_idx)] for r in mx.itertuples()}
    H = int(round(nd["bh"] / es.TF_HOURS[nd["tf"]])) if nd["bh"] > 0 else 0
    out, last_exit = [], -1
    for t in np.flatnonzero(d["trig"]):
        if not (P["fy"] <= years[t] <= es.YEARS[-1]) or t + 1 > n - 1 or t < last_exit:
            continue
        e = t + 1
        en = o[e]
        stop = -d["stop_s"][t] if nd["st"] == "struct" else en + float(nd["st"]) * atr[t]
        if not (stop - en > 0):
            continue
        R = stop - en
        tp = np.nan
        if nd["tp"] in ("r2", "r3"):
            tp = en - float(nd["tp"][1]) * R
        elif nd["tp"] == "imp":
            tp = en - d["imp"][t]
        elif nd["tp"] == "sup":
            sup = -d["sup_s"][t]
            tp = sup if sup < en else np.nan
        moved = False
        xb, px, why = n - 1, c[n - 1], "eod"
        for k in range(e, n):
            if h[k] >= stop:
                xb, px, why = k, max(o[k], stop), ("trail" if moved else "stop")
                break
            if np.isfinite(tp) and l[k] <= tp:
                xb, px, why = k, min(o[k], tp), "take"
                break
            if H > 0 and k - e + 1 == H:
                if k + 1 <= n - 1:
                    xb, px, why = k + 1, o[k + 1], "barrier"
                else:
                    xb, px, why = k, c[k], "eod"
                break
            if nd["tp"] == "trail" and k in trail_at and k > t and trail_at[k] < stop:
                stop, moved = trail_at[k], True
        pnl = es.NOTIONAL * (en - px) / en - es.FEE * es.NOTIONAL * (1.0 + px / en)
        out.append({"pair": P["pair"], "t": int(t), "fbar": int(xb), "why": why, "pnl": float(pnl)})
        last_exit = xb
    return out


def exec_check(data_dir: Path, vset: str = "v3") -> Dict:
    rep: Dict = {}
    packs_tf: Dict[str, List[Dict]] = {}
    for nid in (EXEC_NODES if vset == "v3" else EXEC_NODES_V4):
        nd = zs.parse_node(nid)
        if nd["tf"] not in packs_tf:
            packs_tf[nd["tf"]] = [zs.build_pair_z(data_dir, p, nd["tf"]) for p in PAIRS]
        packs = packs_tf[nd["tf"]]
        _, tr = zs.run_node(packs, nd, keep_trades=True)
        nv = pd.DataFrame([x for P in packs for x in naive_short(P, nd)])
        if tr is None or nv.empty:
            rep[nid] = {"n_stand": 0 if tr is None else len(tr), "n_naive": len(nv), "ok": tr is None and nv.empty}
            continue
        tr = tr.assign(fbar=lambda x: x["t"] + 1 + x["bars"])
        m = tr.merge(nv, on=["pair", "t"], how="outer", suffixes=("_s", "_n"), indicator=True)
        both = m[m["_merge"] == "both"]
        why_s = both["why_s"].map(lambda k: es.REASONS[int(k)])
        rep[nid] = {"n_stand": int(len(tr)), "n_naive": int(len(nv)), "only_stand": int((m["_merge"] == "left_only").sum()),
                    "only_naive": int((m["_merge"] == "right_only").sum()),
                    "exit_bar_equal": bool((both["fbar_s"] == both["fbar_n"]).all()),
                    "why_equal": bool((why_s.to_numpy() == both["why_n"].to_numpy()).all()),
                    "max_abs_pnl_diff": float((both["pnl_s"] - both["pnl_n"]).abs().max()),
                    "reasons": both["why_n"].value_counts().to_dict(), "sum_pnl": float(both["pnl_n"].sum())}
        r = rep[nid]
        r["ok"] = bool(r["only_stand"] == 0 and r["only_naive"] == 0 and r["exit_bar_equal"] and r["why_equal"]
                       and r["max_abs_pnl_diff"] < 1e-6)
    return {"pass": all(r["ok"] for r in rep.values()), "nodes": rep}


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 3 — приёмка детекторов Z и стенда")
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--parts", default="causal,z1loop,exec")
    ap.add_argument("--vset", default="v3", choices=tuple(VSET), help="v3 — приёмка цикла 3; v4 — ТФ входа 4h и EMA100 4h (цикл 4)")
    a = ap.parse_args()
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    rep: Dict = {}
    for part in a.parts.split(","):
        rep[part] = {"causal": causal, "z1loop": z1loop, "exec": exec_check}[part](data_dir, a.vset)
        print(f"{part}: pass={rep[part]['pass']}, {time.time() - t0:.0f} с", flush=True)
    rep["pass"] = all(rep[p]["pass"] for p in a.parts.split(","))
    (out / "z_check.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in rep.items()}, ensure_ascii=False))
    (out / "z_check.done").write_text("ok", encoding="utf-8")


if __name__ == "__main__":
    main()
