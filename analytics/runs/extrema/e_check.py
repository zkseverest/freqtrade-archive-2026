#!/usr/bin/env python3
"""
Extrema_Swing цикл 5 — приёмка механики выходов (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3 e0), пары BTC и ZEC:

causal   причинность правил выхода `extrema_core.z_exit_cond` (все `X_RULES`), уровней цели E2 (`z_exit_level`) и супертренда
         (`mr_core.supertrend`) на трёх наборах входа опорных узлов (2h с крестом, 2h без креста, 4h без креста): полный ряд против
         рядов, обрезанных по 4 датам, — значения на барах обрезанного ряда обязаны совпасть бит-в-бит.
st       независимая побарная реализация супертренда (свой цикл полос и направления; ATR — принятый `mr_core.atr`) против
         `mr_core.supertrend`: направление и линия бит-в-бит, (10, 3) и (20, 5), ТФ 2h и 4h.
exec     пошаговое исполнение узлов с новыми выходами (цикл по барам, обычные цены, шорт): свои условия правил (возврат над
         среднюю, пересечения средних по своим 4h-барам, свой супертренд, зеркальный сигнал), цель-средняя с проверкой «ниже входа»,
         частичный выход двумя полупозициями (1R + безубыток → 2R; 2R + трейлинг ZigZag), составные выходы — против
         `z_stand.run_node`: бары входа / выхода, причины (обеих полупозиций), PnL. Не меньше двух узлов на каждый тип выхода.

Запуск (ВПС2, контейнер): python3 analytics/runs/extrema/e_check.py --data <dir> --out runs/extrema/z/e0/chk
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

PAIRS = ("BTC", "ZEC")
CUTS: Dict[str, Tuple[str, ...]] = {            # 4h — по границам 4h-баров (иначе обрезка рвёт 4h-бар источника посередине)
    "2h": ("2022-07-01 06:00", "2023-03-15 14:00", "2024-06-10 00:00", "2025-02-01 20:00"),
    "4h": ("2022-07-01 08:00", "2023-03-15 16:00", "2024-06-10 00:00", "2025-02-01 20:00")}
V_R1, V_R2, V_R3 = "M:e200_4h,rt:fake", "M:e200_4h,rg:off,rt:fake", "M:e200_4h,rg:off,rt:fake,tr:c"
SETS: List[Tuple[str, str]] = [("2h", V_R1), ("2h", V_R2), ("4h", V_R3)]
TD = {"2h": pd.Timedelta("2h"), "4h": pd.Timedelta("4h")}


def _eq(a: np.ndarray, b: np.ndarray) -> bool:
    a, b = np.asarray(a, float), np.asarray(b, float)
    return bool(np.array_equal(np.isnan(a), np.isnan(b)) and np.array_equal(a[~np.isnan(a)], b[~np.isnan(b)]))


def _fund(data_dir: Path, pair: str) -> pd.DataFrame | None:
    p = data_dir / f"{pair}_USDT_USDT-1h-funding_rate.feather"
    return pd.read_feather(p) if p.exists() else None


# ----------------------------------------------------------------------------------------------
# causal
# ----------------------------------------------------------------------------------------------
def causal(data_dir: Path) -> Dict:
    rep: Dict = {}
    for pair in PAIRS:
        fund = _fund(data_dir, pair)
        for tf, v in SETS:
            df = load_pair(data_dir, pair, tf)
            hs = load_pair(data_dir, pair, zs.HTF_SRC_TF) if tf != zs.HTF_SRC_TF else None
            p = xc.z_params("Z1", v)
            full = xc.z_context(df, tf, fund, hs)
            for cut in CUTS[tf]:
                ts = pd.Timestamp(cut, tz="UTC")
                dfc = df[df.index < ts]
                K = len(dfc)
                zc = xc.z_context(dfc, tf, fund, None if hs is None else hs[hs.index < ts])
                for kind in xc.X_RULES:
                    key = f"{pair}|{tf}|{v}|{kind}"
                    r = rep.setdefault(key, {"ok": True, "n_full": int(xc.z_exit_cond(full, kind, p, -1).sum()), "bad": []})
                    if not np.array_equal(xc.z_exit_cond(full, kind, p, -1)[:K], xc.z_exit_cond(zc, kind, p, -1)):
                        r["ok"] = False
                        r["bad"].append(cut)
                for kind in xc.X_E2_MA:
                    key = f"{pair}|{tf}|{v}|{kind}"
                    r = rep.setdefault(key, {"ok": True, "bad": []})
                    if not _eq(xc.z_exit_level(full, kind, -1)[:K], xc.z_exit_level(zc, kind, -1)):
                        r["ok"] = False
                        r["bad"].append(cut)
                for per, mult in ((10, 3.0), (20, 5.0)):
                    key = f"{pair}|{tf}|supertrend{per}_{mult:g}"
                    r = rep.setdefault(key, {"ok": True, "bad": []})
                    la, da = mc.supertrend(df, per, mult)
                    lb, db = mc.supertrend(dfc, per, mult)
                    if not (_eq(la.to_numpy()[:K], lb.to_numpy()) and _eq(da.to_numpy()[:K], db.to_numpy())):
                        r["ok"] = False
                        r["bad"].append(cut)
    return {"pass": all(r["ok"] for r in rep.values()), "n": len(rep), "cases": rep}


# ----------------------------------------------------------------------------------------------
# st — независимая реализация супертренда
# ----------------------------------------------------------------------------------------------
def st_naive(df: pd.DataFrame, per: int, mult: float) -> Tuple[np.ndarray, np.ndarray]:
    """Супертренд побарно: полосы от середины бара ± mult × ATR (принятый `mr_core.atr`), правила TradingView."""
    h, l, c = (df[k].to_numpy(float) for k in ("high", "low", "close"))
    a = mc.atr(df, per).to_numpy(float)
    n = len(df)
    line, dirs = np.full(n, np.nan), np.full(n, np.nan)
    started, FU, FL, D = False, 0.0, 0.0, -1
    for i in range(n):
        if np.isnan(a[i]):
            continue
        mid = (h[i] + l[i]) / 2.0
        ub, lb = mid + mult * a[i], mid - mult * a[i]
        if not started:
            FU, FL, D, started = ub, lb, -1, True
        else:
            if not (ub < FU or c[i - 1] > FU):
                ub = FU
            if not (lb > FL or c[i - 1] < FL):
                lb = FL
            FU, FL = ub, lb
            if D == -1 and c[i] > FU:
                D = 1
            elif D == 1 and c[i] < FL:
                D = -1
        dirs[i] = D
        line[i] = FL if D == 1 else FU
    return line, dirs


def st_check(data_dir: Path) -> Dict:
    rep: Dict = {}
    for pair in PAIRS:
        for tf in ("2h", "4h"):
            df = load_pair(data_dir, pair, tf)
            for per, mult in ((10, 3.0), (20, 5.0)):
                la, da = mc.supertrend(df, per, mult)
                lb, db = st_naive(df, per, mult)
                rep[f"{pair}|{tf}|{per}_{mult:g}"] = {"ok": bool(_eq(la.to_numpy(), lb) and _eq(da.to_numpy(), db)),
                                                     "flips": int((np.diff(db[np.isfinite(db)]) != 0).sum())}
    return {"pass": all(r["ok"] for r in rep.values()), "cases": rep}


# ----------------------------------------------------------------------------------------------
# exec — пошаговое исполнение
# ----------------------------------------------------------------------------------------------
EXEC_NODES: Tuple[str, ...] = tuple(
    [zs.node_id("Z1", V_R1, tf="2h", st="struct", tp=tp, bh=480)
     for tp in ("e1", "e2_50", "e3", "st10_3", "st4h", "p1r", "rev", "revh", "r2+st10_3")]
    + [zs.node_id("Z1", V_R2, tf="2h", st="struct", tp=tp, bh=480)
       for tp in ("e1t", "e2_100", "e3f", "st20_5", "st4h", "p2rt", "rev", "revh", "p1r+e1", "e2_50+st10_3")]
    + [zs.node_id("Z1", V_R3, tf="4h", st="struct", tp=tp, bh=480)
       for tp in ("e1", "e2_50", "e3", "st10_3", "p1r", "p2rt", "rev", "r2+e3f", "p2rt+st20_5")])


def _bars4(df2: pd.DataFrame) -> pd.DataFrame:
    """Свои 4h-бары: группировка 2h-баров по началу 4h-периода (OHLC, объём суммой)."""
    g = df2[["open", "high", "low", "close", "volume"]].dropna().groupby(df2.index.floor("4h"))
    return pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(), "low": g["low"].min(), "close": g["close"].last(),
                         "volume": g["volume"].sum()})


def _map_close(ev_labels: List[pd.Timestamp], index: pd.DatetimeIndex, tf: str) -> np.ndarray:
    """Событие закрытого 4h-бара (метка T) → первый бар ТФ входа, закрывающийся не раньше T + 4h."""
    out = np.zeros(len(index), dtype=bool)
    labs = list(index.as_unit("ns").asi8)                                  # индекс данных — datetime64[ms]; Timestamp.value — нс
    for T in ev_labels:
        k = bisect.bisect_left(labs, (T + pd.Timedelta("4h") - TD[tf]).value)
        if k < len(labs):
            out[k] = True
    return out


def naive_conds(P: Dict, nd: Dict) -> Dict[str, np.ndarray]:
    """Условия правил-закрытий узла (шорт, обычные цены), побарно; True на баре k — выход open[k + 1]."""
    df, zc, tf = P["df"], P["zc"], nd["tf"]
    n = len(df)
    c = df["close"].to_numpy(float)
    p = xc.z_params("Z1", nd["v"])
    out: Dict[str, np.ndarray] = {}
    for comp in nd["tp_comps"]:
        if comp not in zs.TP_RULE:
            continue
        cond = np.zeros(n, dtype=bool)
        if comp in ("e1", "e1t"):
            M = xc._htf(zc, "4h", "e200")                                  # средняя сетапа (принятая проекция)
            ad = zc["atr_d"]
            for k in range(n):
                if np.isfinite(M[k]) and np.isfinite(ad[k]):
                    cond[k] = c[k] > M[k] + (0.25 * ad[k] if comp == "e1t" else 0.0)
        elif comp in ("e3", "st4h", "revh"):
            b = _bars4(zc["htf_src"])
            lab = list(b.index)
            if comp == "e3":
                f50, f200 = mc.ema(b["close"], 50).to_numpy(float), mc.ema(b["close"], 200).to_numpy(float)
                ev = [lab[j] for j in range(1, len(b)) if np.isfinite(f50[j]) and np.isfinite(f200[j]) and np.isfinite(f50[j - 1])
                      and np.isfinite(f200[j - 1]) and f50[j] > f200[j] and f50[j - 1] <= f200[j - 1]]
            elif comp == "st4h":
                _, d4 = st_naive(b, 10, 3.0)
                ev = [lab[j] for j in range(1, len(b)) if d4[j] == 1 and d4[j - 1] == -1]
            else:
                z4 = xc.z_context(b, "4h", zc["fund_raw"], None)
                tr = xc.z_detect(z4, "Z1", dict(p, rg="off", tr="a"), 1)["trig"]
                ev = [lab[j] for j in np.flatnonzero(tr)]
            cond = _map_close(ev, df.index, tf)
        elif comp == "e3f":
            f20, f50 = mc.ema(df["close"], 20).to_numpy(float), mc.ema(df["close"], 50).to_numpy(float)
            for k in range(1, n):
                if np.isfinite(f20[k]) and np.isfinite(f50[k]) and np.isfinite(f20[k - 1]) and np.isfinite(f50[k - 1]):
                    cond[k] = f20[k] > f50[k] and f20[k - 1] <= f50[k - 1]
        elif comp in ("st10_3", "st20_5"):
            per, mult = {"st10_3": (10, 3.0), "st20_5": (20, 5.0)}[comp]
            _, d = st_naive(df, per, mult)
            for k in range(1, n):
                cond[k] = d[k] == 1 and d[k - 1] == -1
        elif comp == "rev":
            cond = xc.z_detect(zc, "Z1", dict(p, rg="off", tr="a"), 1)["trig"].copy()
        out[comp] = cond
    return out


def naive_exec(P: Dict, nd: Dict) -> List[Dict]:
    """Шорт по барам в обычных ценах: одна позиция на пару; полупозиции частичного выхода; стоп / тейк по high / low (оба → стоп,
    открытие за уровнем → open); правило на закрытии бара → open следующего; барьер; трейлинг ZigZag со следующего бара."""
    df = P["df"]
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    n = len(df)
    years = df.index.year.to_numpy()
    zc = P["zc"]
    d = xc.z_detect(zc, nd["z"], nd["v"], -1)
    comps = nd["tp_comps"]
    conds = naive_conds(P, nd)
    rule_any = np.zeros(n, dtype=bool)
    for x in conds.values():
        rule_any |= x
    atr = mc.atr(df, 14).to_numpy(float)
    piv = xc.pivots_zigzag(df, 2.0, "hl", atr)
    trail_at = {int(r.conf_idx): float(r.price) + 0.5 * atr[int(r.conf_idx)] for r in piv[piv["kind"] == 1].itertuples()}
    e2 = next((x for x in comps if x in xc.X_E2_MA), None)
    ser = xc._htf(zc, "4h", f"e{xc.X_E2_MA[e2]}") if e2 else None
    H = zs.hbars(nd["bh"], nd["tf"]) if nd["bh"] > 0 else 0
    part = next((x for x in comps if x in zs.TP_PART), None)
    out, last_exit = [], -1
    for t in np.flatnonzero(d["trig"]):
        if not (P["fy"] <= years[t] <= es.YEARS[-1]) or t + 1 > n - 1 or t < last_exit:
            continue
        e = t + 1
        en = o[e]
        stop0 = -d["stop_s"][t]
        if not (stop0 - en > 0):
            continue
        R = stop0 - en
        lv = [en - float(x[1]) * R for x in comps if x in ("r2", "r3")]
        const = max(lv) if lv else np.nan                                  # ближний уровень шорта — выше
        e2ok = bool(e2 and np.isfinite(ser[e]) and ser[e] < en)
        if e2 and not e2ok:
            const = max(const, en - 2.0 * R) if np.isfinite(const) else en - 2.0 * R
        if part == "p1r":
            halves = [{"stop": stop0, "tp": en - R, "trail": False}, {"stop": stop0, "tp": en - 2.0 * R, "trail": False, "be": True}]
        elif part == "p2rt":
            halves = [{"stop": stop0, "tp": en - 2.0 * R, "trail": False}, {"stop": stop0, "tp": np.nan, "trail": True}]
        else:
            halves = [{"stop": stop0, "tp": const, "trail": "trail" in comps, "ser": e2ok}]
        for hv in halves:
            hv.update(open=True, moved=False, xb=n - 1, px=c[n - 1], why="eod")
        for k in range(e, n):
            a_took = False
            for i, hv in enumerate(halves):
                if not hv["open"]:
                    continue
                lvl = hv["tp"]
                if hv.get("ser"):
                    lvl = max(lvl, ser[k]) if np.isfinite(lvl) else ser[k]
                if h[k] >= hv["stop"]:
                    hv.update(open=False, xb=k, px=max(o[k], hv["stop"]), why="trail" if hv["moved"] else "stop")
                elif np.isfinite(lvl) and l[k] <= lvl:
                    hv.update(open=False, xb=k, px=min(o[k], lvl), why="take")
                    a_took = a_took or (i == 0 and part == "p1r")
            if a_took and halves[1]["open"]:
                halves[1].update(stop=en, moved=True)                      # безубыток со следующего бара
            if any(hv["open"] for hv in halves):
                end = None
                if rule_any[k]:
                    end = "rule"
                elif H > 0 and k - e + 1 == H:
                    end = "barrier"
                if end:
                    for hv in halves:
                        if hv["open"]:
                            if k + 1 <= n - 1:
                                hv.update(open=False, xb=k + 1, px=o[k + 1], why=end)
                            else:
                                hv.update(open=False, xb=k, px=c[k], why="eod")
            for hv in halves:
                if hv["open"] and hv["trail"] and k in trail_at and k > t and trail_at[k] < hv["stop"]:
                    hv.update(stop=trail_at[k], moved=True)
            if not any(hv["open"] for hv in halves):
                break
        w = 1.0 / len(halves)
        pnl = sum(w * (es.NOTIONAL * (en - hv["px"]) / en - es.FEE * es.NOTIONAL * (1.0 + hv["px"] / en)) for hv in halves)
        xb = max(hv["xb"] for hv in halves)
        out.append({"pair": P["pair"], "t": int(t), "fbar": int(xb), "why": halves[-1]["why"], "pnl": float(pnl),
                    "why_a": halves[0]["why"] if part else None, "fbar_a": int(halves[0]["xb"]) if part else None})
        last_exit = xb
    return out


def exec_check(data_dir: Path) -> Dict:
    rep: Dict = {}
    packs_tf: Dict[str, List[Dict]] = {}
    for nid in EXEC_NODES:
        nd = zs.parse_node(nid)
        if nd["tf"] not in packs_tf:
            packs_tf[nd["tf"]] = [zs.build_pair_z(data_dir, p, nd["tf"]) for p in PAIRS]
        packs = packs_tf[nd["tf"]]
        _, tr = zs.run_node(packs, nd, keep_trades=True)
        nv = pd.DataFrame([x for P in packs for x in naive_exec(P, nd)])
        if tr is None or nv.empty:
            rep[nid] = {"n_stand": 0 if tr is None else len(tr), "n_naive": len(nv), "ok": tr is None and nv.empty}
            continue
        tr = tr.assign(fbar=lambda x: x["t"] + 1 + x["bars"])
        m = tr.merge(nv, on=["pair", "t"], how="outer", suffixes=("_s", "_n"), indicator=True)
        both = m[m["_merge"] == "both"]
        why_s = both["why_s"].map(lambda k: es.REASONS[int(k)])
        r = {"n_stand": int(len(tr)), "n_naive": int(len(nv)), "only_stand": int((m["_merge"] == "left_only").sum()),
             "only_naive": int((m["_merge"] == "right_only").sum()),
             "exit_bar_equal": bool((both["fbar_s"] == both["fbar_n"]).all()),
             "why_equal": bool((why_s.to_numpy() == both["why_n"].to_numpy()).all()),
             "max_abs_pnl_diff": float((both["pnl_s"] - both["pnl_n"]).abs().max()),
             "reasons": both["why_n"].value_counts().to_dict(), "sum_pnl": round(float(both["pnl_n"].sum()), 2)}
        if "why_a" in tr.columns:
            wa = both["why_a_s"].map(lambda k: es.REASONS[int(k)])
            r["why_a_equal"] = bool((wa.to_numpy() == both["why_a_n"].to_numpy()).all())
            r["exit_a_bar_equal"] = bool(((both["t"] + 1 + both["bars_a"]) == both["fbar_a"]).all())
            r["reasons_a"] = both["why_a_n"].value_counts().to_dict()
        if "e2v" in tr.columns:
            r["e2_valid_share"] = round(float(tr["e2v"].mean()), 3)
        r["ok"] = bool(r["only_stand"] == 0 and r["only_naive"] == 0 and r["exit_bar_equal"] and r["why_equal"]
                       and r["max_abs_pnl_diff"] < 1e-6 and r.get("why_a_equal", True) and r.get("exit_a_bar_equal", True))
        rep[nid] = r
    return {"pass": all(r["ok"] for r in rep.values()), "n_nodes": len(rep), "nodes": rep}


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 5 — приёмка механики выходов")
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--parts", default="st,causal,exec")
    a = ap.parse_args()
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    rep: Dict = {}
    for part in a.parts.split(","):
        rep[part] = {"causal": causal, "st": st_check, "exec": exec_check}[part](data_dir)
        print(f"{part}: pass={rep[part]['pass']}, {time.time() - t0:.0f} с", flush=True)
        (out / "e_check.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    rep["pass"] = all(rep[p]["pass"] for p in a.parts.split(","))
    (out / "e_check.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: (v["pass"] if isinstance(v, dict) else v) for k, v in rep.items()}, ensure_ascii=False))
    (out / "e_check.done").write_text("ok", encoding="utf-8")


if __name__ == "__main__":
    main()
