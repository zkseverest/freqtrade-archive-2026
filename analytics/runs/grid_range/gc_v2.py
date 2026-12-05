"""
Grid 1h / 4h, часть 5, блок V2.0 (бриф `agent/factory/briefs/Grid_1h4h_P5_2026-10.md` §2.5; гипотеза пользователя 26.10 ≈ 14:10 UTC): динамика объёма за время формирования
области стоимости (≈ 100 ч) → длительность флэта и импульс. Факты, без приёмки.
Объект — эпизод области: (A) каждый бар ТФ в состоянии носителя (режим va + условия состояния ядра, окно лет), (B) сигнальные бары сделок опор части 4.
Носители: 1h F1а-фин (`nodes_c_0a[0]`), 1h-б GW8-фин (`nodes_c_0a[2]`), 4h F4б-обе (`nodes_s_1b[0]`); окно W = vp_n носителя (100 баров 1h; 25 баров 4h = 100 ч).
Метрики тренда объёма бара t (окно — W прошлых баров t − W … t − 1, как профиль области):
  vtr_reg    — наклон МНК объёма по номеру бара окна × W ÷ средний объём окна (относительное изменение за окно);
  vtr_3      — (средний объём последней трети окна − первой) ÷ средний объём окна;
  vtr_ema    — EMA объёма 24 ч ÷ EMA 100 ч (по барам до t − 1) − 1;
  vtr_last24 — средний объём последних 24 ч окна ÷ средний объём предыдущих W − 24 ч − 1.
Классы: по терцилям метрики внутри пары-года (по барам популяции A): «затухание» (≤ q33), «без изменений», «рост» (> q67); абсолютные: ≤ −25 %, −25…−10 %, ±10 %, +10…+25 %, ≥ +25 %.
Исходы бара t (граница области VAL / VAH и ATR ядра — бара t, заморожены): длительность флэта — часов до первого закрытия ТФ за VAH + x·ATR / VAL − x·ATR (x 0.5 — основной, 1.0 —
второй; горизонт 336 ч, дальше — «≥ 336»); доли выходов за 24 / 48 / 96 / 168 ч; импульс после выхода — наибольший ход за 48 ч после закрытия выхода в сторону выхода и против
(в ATR бара t), доля выходов вверх; смещение средней ядра (SMA20 / ленты) и POC за 96 ч в ATR (|Δ|).
Сделки опор (B): Σ, PF, N, доля стопов по классу сигнального бара × сторона × год (опоры: 1h `c_0a:0` / `c_0a:2`, 4h `s_1b:0`).
Контроль: (1) перемешивание класса внутри пары-года (200; бриф) — размах статистики между классами против p95; (2) строже — циклический сдвиг ряда классов внутри пары-года
на случайное число баров (200; сохраняет автокорреляцию соседних баров). Корреляции Спирмена метрик между собой и с vol_rel30 / |poc_drift| / va_w.
    bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_v2.py --out c_v2 --workers 4
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import get_context
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
OUT = os.path.join(BASE, "out")
YEARS = [2022, 2023, 2024, 2025, 2026]
IS = [2022, 2023, 2024, 2025]
METRICS = ("vtr_reg", "vtr_3", "vtr_ema", "vtr_last24")
CLS = ("затухание", "без изменений", "рост")
ABS_EDGES = (-np.inf, -0.25, -0.10, 0.10, 0.25, np.inf)
ABS_LAB = ("≤ −25 %", "−25…−10 %", "±10 %", "+10…+25 %", "≥ +25 %")
HZ = 336                                                      # горизонт длительности флэта, ч
CARRIERS = {"1h F1а-фин": ("1h", "c_0a", 0, "c_0a:0"), "1h-б GW8-фин": ("1h", "c_0a", 2, "c_0a:2"), "4h F4б-обе": ("4h", "s_1b", 0, "s_1b:0")}


def roll_mean(v: np.ndarray, w: int) -> np.ndarray:
    """Среднее по окну w, заканчивающемуся на баре включительно (NaN в окне → NaN)."""
    s = pd.Series(v)
    return s.rolling(w, min_periods=w).mean().values


def trend_metrics(v: np.ndarray, W: int, bpt: int) -> Dict[str, np.ndarray]:
    """Метрики тренда объёма на баре t по окну t − W … t − 1 (сдвиг на 1 бар)."""
    n = len(v)
    out: Dict[str, np.ndarray] = {}
    vv = np.where(np.isfinite(v), v, 0.0)
    bad = pd.Series((~np.isfinite(v)).astype(float)).rolling(W, min_periods=1).sum().values > 0
    x = np.arange(W, dtype=float)
    xc = x - x.mean()
    sxx = float((xc ** 2).sum())
    num = np.full(n, np.nan)
    conv = np.convolve(vv, xc[::-1], mode="valid")              # conv[j] = Σ_k xc[k]·v[j + k], окно j … j + W − 1
    num[W - 1:] = conv
    mean_w = roll_mean(v, W)
    slope = num / sxx
    rel = slope * W / np.where(mean_w > 0, mean_w, np.nan)
    rel[bad] = np.nan
    k3 = max(1, W // 3)
    last3 = roll_mean(v, k3)
    first3 = np.full(n, np.nan)
    first3[W - 1:] = roll_mean(v, k3)[k3 - 1: n - W + k3]
    r3 = (last3 - first3) / np.where(mean_w > 0, mean_w, np.nan)
    s = pd.Series(v)
    e_s = s.ewm(span=max(2, 24 // bpt), adjust=False).mean().values
    e_l = s.ewm(span=max(2, 100 // bpt), adjust=False).mean().values
    rema = e_s / np.where(e_l > 0, e_l, np.nan) - 1.0
    k24 = max(1, 24 // bpt)
    l24 = roll_mean(v, k24)
    prev = np.full(n, np.nan)
    prev[k24:] = roll_mean(v, W - k24)[: n - k24]
    rl = l24 / np.where(prev > 0, prev, np.nan) - 1.0
    for nm, arr in (("vtr_reg", rel), ("vtr_3", r3), ("vtr_ema", rema), ("vtr_last24", rl)):
        sh = np.full(n, np.nan)
        sh[1:] = arr[:-1]                                         # значение бара t — по барам до t − 1
        out[nm] = sh
    return out


def flat_outcomes(c: np.ndarray, h: np.ndarray, l: np.ndarray, val: np.ndarray, vah: np.ndarray, a: np.ndarray, idx: np.ndarray, bpt: int,
                  mean: np.ndarray, poc: np.ndarray) -> Dict[str, np.ndarray]:
    """Исходы баров idx: длительность флэта (x 0.5 / 1.0), импульс после выхода, смещение средней / POC за 96 ч."""
    n = len(c)
    K = HZ // bpt
    res: Dict[str, np.ndarray] = {}
    for x, tag in ((0.5, "d05"), (1.0, "d10")):
        up_lvl, dn_lvl = vah[idx] + x * a[idx], val[idx] - x * a[idx]
        first = np.full(len(idx), -1, dtype=np.int64)
        dirn = np.zeros(len(idx), dtype=np.int8)
        for k in range(1, K + 1):
            j = idx + k
            ok = (j < n) & (first < 0)
            if not ok.any():
                break
            cj = np.where(j < n, c[np.minimum(j, n - 1)], np.nan)
            up = ok & (cj > up_lvl)
            dn = ok & (cj < dn_lvl)
            first[up | dn] = k
            dirn[up] = 1
            dirn[dn] = -1
        res[f"{tag}_k"] = first
        res[f"{tag}_dir"] = dirn
    # импульс после выхода (x 0.5): 48 ч после закрытия бара выхода
    k48 = 48 // bpt
    fk = res["d05_k"]
    cont = np.full(len(idx), np.nan)
    adv = np.full(len(idx), np.nan)
    for q in np.flatnonzero(fk > 0):
        e = idx[q] + fk[q]
        if e + k48 >= n:
            continue
        hh, ll = h[e + 1: e + 1 + k48], l[e + 1: e + 1 + k48]
        if not (np.isfinite(hh).any() and a[idx[q]] > 0):
            continue
        if res["d05_dir"][q] == 1:
            cont[q] = (np.nanmax(hh) - c[e]) / a[idx[q]]
            adv[q] = (c[e] - np.nanmin(ll)) / a[idx[q]]
        else:
            cont[q] = (c[e] - np.nanmin(ll)) / a[idx[q]]
            adv[q] = (np.nanmax(hh) - c[e]) / a[idx[q]]
    res["imp_cont"], res["imp_adv"] = cont, adv
    k96 = 96 // bpt
    j96 = idx + k96
    okj = j96 < n
    jj = np.minimum(j96, n - 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        res["sma_shift"] = np.where(okj, np.abs(mean[jj] - mean[idx]) / a[idx], np.nan)
        res["poc_shift"] = np.where(okj, np.abs(poc[jj] - poc[idx]) / a[idx], np.nan)
    return res


def pair_job(args: Tuple) -> Dict:
    pair, carrier, tf, nd = args
    try:
        ctx = gs.build_ctx(pair, tf, YEARS)
    except RuntimeError as e:
        return {"pair": pair, "error": str(e)}
    ctx["out_dir"] = gs.OUT_DIR
    ind = gs.indicators_for(ctx, nd)
    st = gs.gc.state_mask(ind, nd).values.astype(bool) & ctx["allowed"] & ctx["valid"]
    bpt = gs.mc.TF_HOURS[tf]
    W = int(nd["vp_n"]) if int(nd["vp_n"]) > 0 else int(nd["n"])
    v = ctx["tfdf"]["volume"].values.astype(float)
    M = trend_metrics(v, W, bpt)
    T = gs.p4_table(ctx, nd, ind)
    idx = np.flatnonzero(st)
    tf_ = ctx["tfdf"]
    c, h, l = (tf_[x].values.astype(float) for x in ("close", "high", "low"))
    val, vah = ind["g_val"].values.astype(float), ind["g_vah"].values.astype(float)
    a = ind["atr14"].values.astype(float)
    O = flat_outcomes(c, h, l, val, vah, a, idx, bpt, ind["g_mean"].values.astype(float), ind["g_poc"].values.astype(float))
    df = pd.DataFrame({"carrier": carrier, "pair": pair, "i": idx, "year": ctx["yrs"][idx].astype(int),
                       **{m: M[m][idx] for m in METRICS}, **O,
                       "vol_rel30": T["vol_rel30"][idx], "poc_drift": np.abs(T["poc_drift"][idx]), "va_w": T["va_w"][idx]})
    full = {m: M[m] for m in METRICS}
    return {"pair": pair, "bars": df, "full": full, "yrs": ctx["yrs"], "n": len(c)}


def classes(df: pd.DataFrame, m: str) -> Tuple[np.ndarray, Dict]:
    """Терцили метрики внутри пары-года (по барам популяции A) → класс 0 / 1 / 2; пороги для сигнальных баров."""
    cls = np.full(len(df), -1, dtype=np.int64)
    thr = {}
    for (p, y), g in df.groupby(["pair", "year"]):
        x = g[m].values
        ok = np.isfinite(x)
        if ok.sum() < 30:
            continue
        q1, q2 = np.quantile(x[ok], [1 / 3, 2 / 3])
        thr[(p, y)] = (q1, q2)
        cc = np.where(x <= q1, 0, np.where(x <= q2, 1, 2))
        cc[~ok] = -1
        cls[g.index.values] = cc
    return cls, thr


def pf(x: np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    g_, l_ = x[x > 0].sum(), -x[x < 0].sum()
    return float(g_ / l_) if l_ > 0 else (float("inf") if g_ > 0 else float("nan"))


def stat_block(d: pd.DataFrame, bpt: int) -> Dict:
    """Статистики исходов группы баров."""
    k = d["d05_k"].values
    hrs = np.where(k > 0, k * bpt, HZ)                            # без выхода за горизонт — «≥ 336»
    k10 = d["d10_k"].values
    hrs10 = np.where(k10 > 0, k10 * bpt, HZ)
    r = {"N": len(d), "med": float(np.median(hrs)) if len(d) else np.nan, "p25": float(np.quantile(hrs, .25)) if len(d) else np.nan,
         "p75": float(np.quantile(hrs, .75)) if len(d) else np.nan, "med10": float(np.median(hrs10)) if len(d) else np.nan}
    for H in (48, 96, 168):
        r[f"ge{H}"] = float((hrs >= H).mean()) if len(d) else np.nan
    for H in (24, 48, 96, 168):
        r[f"ex{H}"] = float(((k > 0) & (k * bpt <= H)).mean()) if len(d) else np.nan
    ex = d[d["d05_k"] > 0]
    r["up"] = float((ex["d05_dir"] == 1).mean()) if len(ex) else np.nan
    r["cont"] = float(np.nanmedian(ex["imp_cont"])) if len(ex) and ex["imp_cont"].notna().any() else np.nan
    r["adv"] = float(np.nanmedian(ex["imp_adv"])) if len(ex) and ex["imp_adv"].notna().any() else np.nan
    r["sma"] = float(np.nanmedian(d["sma_shift"])) if len(d) else np.nan
    r["poc"] = float(np.nanmedian(d["poc_shift"])) if len(d) else np.nan
    return r


def control(d: pd.DataFrame, cls: np.ndarray, bpt: int, draws: int, seed: int) -> Dict[str, Tuple[float, float, float]]:
    """Размах между классами (медиана длительности, доля ≥ 96 ч, доля выходов ≤ 48 ч) против p95 перемешивания внутри пары-года и циклического сдвига."""
    k = d["d05_k"].values
    hrs = np.where(k > 0, k * bpt, HZ).astype(float)
    ge96 = (hrs >= 96).astype(float)
    ex48 = ((k > 0) & (k * bpt <= 48)).astype(float)
    ok = cls >= 0
    grp = (d["pair"].astype(str) + "|" + d["year"].astype(str)).values
    groups = [np.flatnonzero((grp == gk) & ok) for gk in np.unique(grp[ok])]

    def rng_of(c_: np.ndarray) -> Tuple[float, float, float]:
        meds = [np.median(hrs[(c_ == q)]) for q in range(3)]
        g96 = [ge96[c_ == q].mean() for q in range(3)]
        e48 = [ex48[c_ == q].mean() for q in range(3)]
        return max(meds) - min(meds), max(g96) - min(g96), max(e48) - min(e48)

    real = rng_of(np.where(ok, cls, -1))
    rng = np.random.default_rng(seed)
    perm_r, shift_r = [], []
    for _ in range(draws):
        cp = np.full(len(cls), -1)
        cs = np.full(len(cls), -1)
        for gi in groups:
            cp[gi] = cls[gi][rng.permutation(len(gi))]
            cs[gi] = np.roll(cls[gi], int(rng.integers(1, max(2, len(gi)))))
        perm_r.append(rng_of(cp))
        shift_r.append(rng_of(cs))
    perm_r, shift_r = np.array(perm_r), np.array(shift_r)
    return {nm: (real[q], float(np.quantile(perm_r[:, q], .95)), float(np.quantile(shift_r[:, q], .95)))
            for q, nm in enumerate(("med", "ge96", "ex48"))}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="c_v2")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--draws", type=int, default=200)
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    od = os.path.join(OUT, a.out)
    os.makedirs(od, exist_ok=True)
    t0 = time.time()
    md: List[str] = [f"# V2.0 — тренд объёма за время формирования области → длительность флэта и импульс ({a.out})", "",
                     "Бриф §2.5 (гипотеза пользователя 26.10 ≈ 14:10 UTC). Длительность — часов от бара до первого закрытия ТФ за VAH + 0.5 ATR / VAL − 0.5 ATR (граница и ATR бара "
                     "заморожены; «≥ 336» — нет выхода за 14 дней); d10 — то же за 1.0 ATR. Классы — терцили метрики внутри пары-года. Контроль — размах между классами против p95 "
                     f"перемешивания класса внутри пары-года и циклического сдвига ({a.draws} розыгрышей). IS 2022–2025; 2026 — информация.", ""]
    summary: List[Dict] = []
    for carrier, (tf, ntag, nk, trades_ref) in CARRIERS.items():
        nd = gs.norm_node(json.load(open(os.path.join(BASE, f"nodes_{ntag}.json")))[nk])
        bpt = gs.mc.TF_HOURS[tf]
        jobs = [(p, carrier, tf, nd) for p in gs.PAIRS_ALL]
        res: List[Dict] = []
        with get_context("fork").Pool(a.workers) as pool:
            for r in pool.imap_unordered(pair_job, jobs):
                res.append(r)
        errs = [r["pair"] + ": " + r["error"] for r in res if "error" in r]
        D = pd.concat([r["bars"] for r in res if "bars" in r], ignore_index=True)
        full = {r["pair"]: r for r in res if "bars" in r}
        # сделки опоры — класс сигнального бара по порогам пары-года
        tag, node = trades_ref.split(":")
        tr = pd.read_feather(os.path.join(OUT, tag, "trades.feather"))
        tr = tr[(tr["node"] == int(node))].copy()
        md += [f"## {carrier} ({tf}, окно {int(nd['vp_n'])} баров; баров состояния {len(D)}, пар {D['pair'].nunique()}{'; ошибки ' + str(errs) if errs else ''}; сделок опоры {len(tr)})", ""]
        # корреляции
        cm = D[list(METRICS) + ["vol_rel30", "poc_drift", "va_w"]].corr(method="spearman")
        md += ["Спирмен (бары состояния): " + "; ".join(f"{m}: " + ", ".join(f"{x} {cm.loc[m, x]:+.2f}" for x in list(METRICS) + ["vol_rel30", "poc_drift", "va_w"] if x != m)
                                                    for m in METRICS), ""]
        for m in METRICS:
            cls, thr = classes(D, m)
            D[f"c_{m}"] = cls
            ctrl = control(D[D["year"].isin(IS)].reset_index(drop=True), cls[D["year"].isin(IS).values], bpt, a.draws, a.seed)
            md += [f"### {carrier} · {m}", "",
                   "| класс | год | баров | длительность медиана (p25 / p75), ч | d10 медиана | ≥ 48 / 96 / 168 ч | выход за 24 / 48 / 96 / 168 ч | вверх | импульс 48 ч: по выходу / против, ATR | |ΔSMA| / |ΔPOC| за 96 ч, ATR |",
                   "|---|---|---:|---|---:|---|---|---:|---|---|"]
            for q in range(3):
                for y in IS + ["IS"] + [2026]:
                    sel = (D[f"c_{m}"] == q) & (D["year"].isin(IS) if y == "IS" else (D["year"] == y))
                    s = stat_block(D[sel], bpt)
                    if y == "IS":
                        summary.append({"carrier": carrier, "metric": m, "class": CLS[q], **s})
                    md.append(f"| {CLS[q]} | {y} | {s['N']} | {s['med']:.0f} ({s['p25']:.0f} / {s['p75']:.0f}) | {s['med10']:.0f} | "
                              f"{100 * s['ge48']:.0f} / {100 * s['ge96']:.0f} / {100 * s['ge168']:.0f} % | {100 * s['ex24']:.0f} / {100 * s['ex48']:.0f} / {100 * s['ex96']:.0f} / "
                              f"{100 * s['ex168']:.0f} % | {100 * s['up']:.0f} % | {s['cont']:.2f} / {s['adv']:.2f} | {s['sma']:.2f} / {s['poc']:.2f} |")
            md += ["", "Контроль (IS): " + "; ".join(f"{nm}: размах {r_:.3g} · p95 перемешивания {p1:.3g} · p95 сдвига {p2:.3g} → "
                                                     f"{'выше обоих' if r_ > max(p1, p2) else ('выше перемешивания' if r_ > p1 else 'не выше')}"
                                                     for nm, (r_, p1, p2) in ctrl.items()), ""]
            summary[-1].update({f"ctrl_{k}": f"{v[0]:.3g}|{v[1]:.3g}|{v[2]:.3g}" for k, v in ctrl.items()})
            # абсолютные пороги
            ab = pd.cut(D[m], ABS_EDGES, labels=False)
            md += ["Абсолютные пороги (IS): " + "; ".join(
                f"{ABS_LAB[q]}: {int(((ab == q) & D['year'].isin(IS)).sum())} баров, медиана {stat_block(D[(ab == q) & D['year'].isin(IS)], bpt)['med']:.0f} ч, "
                f"≥ 96 ч {100 * stat_block(D[(ab == q) & D['year'].isin(IS)], bpt)['ge96']:.0f} %" for q in range(5) if ((ab == q) & D["year"].isin(IS)).any()), ""]
            # сделки опоры по классу сигнального бара
            rows = []
            for _, t in tr.iterrows():
                p, i = t["pair"], int(t["i"])
                if p not in full or i >= full[p]["n"]:
                    rows.append(-1)
                    continue
                y = int(full[p]["yrs"][i])
                v_ = full[p]["full"][m][i]
                if (p, y) not in thr or not np.isfinite(v_):
                    rows.append(-1)
                    continue
                q1, q2 = thr[(p, y)]
                rows.append(0 if v_ <= q1 else (1 if v_ <= q2 else 2))
            tr[f"c_{m}"] = rows
            md += [f"Сделки опоры ({trades_ref}) по классу сигнального бара — Σ · PF · N · стопов %, по годам 2022 / 2023 / 2024 / 2025 (IS ср.) и 2026:", "",
                   "| класс | сторона | 2022 | 2023 | 2024 | 2025 | IS: Σ · PF · N | 2026 |", "|---|---|---|---|---|---|---|---|"]
            for q in range(3):
                for sd, snm in ((None, "обе"), (1, "лонг"), (-1, "шорт")):
                    x = tr[(tr[f"c_{m}"] == q) & ((tr["side"] == sd) if sd else True)]
                    cells = []
                    for y in IS + [2026]:
                        z = x[x["year"] == y]
                        cells.append(f"{z['pnl'].sum():+.0f} · {pf(z['pnl'].values):.2f} · {len(z)} · {100 * (z['reason'] == 'stop').mean() if len(z) else float('nan'):.0f}")
                    zi = x[x["year"].isin(IS)]
                    md.append(f"| {CLS[q]} | {snm} | " + " | ".join(cells[:4]) + f" | {zi['pnl'].sum():+.0f} · {pf(zi['pnl'].values):.2f} · {len(zi)} | {cells[4]} |")
            md.append("")
        D.to_feather(os.path.join(od, f"bars_{tf}_{ntag}_{nk}.feather"))
        tr.to_feather(os.path.join(od, f"trades_{tf}_{ntag}_{nk}.feather"))
        print(f"  {carrier}: баров {len(D)}, сделок {len(tr)}, {time.time() - t0:.0f} с", flush=True)
    S = pd.DataFrame(summary)
    S.to_csv(os.path.join(od, "summary.csv"), index=False)
    open(os.path.join(od, "v2_facts.md"), "w").write("\n".join(md) + "\n")
    print(f"готово за {time.time() - t0:.0f} с → {od}", flush=True)


if __name__ == "__main__":
    main()
