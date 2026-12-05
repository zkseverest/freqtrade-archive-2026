"""
Grid 1h / 4h, часть 2, блок C (бриф `agent/factory/briefs/Grid_1h4h_P2_2026-10.md` §2.1): одновременность сделок 1h / 2h / 4h — факты, без оптимизации.

Ряды (--series «метка=источник»): stand:<тег out>:<узел> — сделки стенда (цепочка 2022–2026 одним прогоном, slip 0.02 %); zip:<путь>[@от@до][+<путь>@от@до…] —
сделки freqtrade (функция gt_report.zip_trades; части по времени — входы в [от, до)). Окно: входы 2022-01-01 → 2026-10-13, молодые пары — с FIRST_YEAR стенда.
Объединения (--unions «A+B+…») — сделки рядов вместе (общий счёт, каждая нога со своей маржой; блок 5 снят — только информация).

C1 загрузка по часам: число открытых сделок (интервал [час входа, час выхода)) и занятая маржа (ноги legs_h «откр:закр:стейк»); по годам — медиана / p90 / p95 / p99 / макс,
  доля часов с ≥ 1 / ≥ 5 / ≥ 10 позиций, доля часов простоя (0 позиций).
C2 разнесение: (а) по паре — доля сделок X, окно которых пересекается со сделкой Y той же пары, сдвиг входов Y − X (ч) у пересекающихся (ближайший), доля сделок X со входом Y
  в пределах ±4 ч («один сетап»), Σ / PF пересекающихся и нет; (б) корреляция дневного и недельного P&L (закрытые по дню выхода) и дневного прироста эквити по годам;
  (в) входы по часу суток и дню недели; (г) дни стоп-кластеров (≥ 3 разных пар со стопом за сутки по дню выхода) — число по годам и совпадение между рядами.
C3 общий счёт: эквити по часам с открытыми ногами (как gl_m7_pf.equity: закрытый P&L по часу выхода + Σ количество × (закрытие 1h − цена ноги) × сторона, цена ноги = open
  1h-бара исполнения, количество = стейк × 3 / цена); USDT/год, PF по годам, DD закрытых (дневной, gt_report.max_dd) и DD эквити (часовой), пик маржи (gt_report.margin_peak),
  K2 = пик + 2 × DD, K2′ = пик + 2 × DD эквити, доход на K2 / K2′; 2026 отдельно; «лимит N связывает» — доля входов IS при ≥ N уже открытых позиций объединения и их Σ / PF
  (верхняя оценка, без выбора N).
Выход: out/<out>/concur.md + CSV (c1_load.csv, c2_overlap.csv, c2_corr.csv, c2_hours.csv, c2_clusters.csv, c3_account.csv).
    python analytics/runs/grid_range/gp_concur.py --out p_1 --series "F1а=stand:h_6m1:0" "F4в=stand:h_6m4:1" ... --unions "F1а+F4в" ...
"""
from __future__ import annotations

import argparse
import heapq
import itertools
import os
import sys
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range.gt_report import margin_peak, max_dd, pf, zip_trades  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
ROOT = "/home/dev/trade"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26: List[str] = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL "
                  "ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
ALL36: List[str] = P10 + P26
FIRST_YEAR: Dict[str, int] = {"ARPA": 2023, "OP": 2023, "SUI": 2024, "TAO": 2025, "POL": 2025}   # = стенд
YEARS: List[int] = [2022, 2023, 2024, 2025]
YEARS_ALL: List[int] = YEARS + [2026]
T0 = pd.Timestamp("2022-01-01", tz="UTC")
T1 = pd.Timestamp("2026-01-01", tz="UTC")
TE = pd.Timestamp("2026-10-14", tz="UTC")              # входы до 13.10.2026 включительно
H_NS = 3600 * 10 ** 9
NH = int((TE + pd.Timedelta(days=8) - T0).value // H_NS)
H_IS1 = int((T1 - T0).value // H_NS)
LEV = 3.0
HOURS = pd.date_range(T0, periods=NH, freq="h", tz="UTC")


def load_series(spec: str) -> Tuple[str, pd.DataFrame]:
    """Ряд «метка=источник» → сделки (pair, side, open, close, dur_h, year, pnl, reason, legs_h, a, b)."""
    label, src = spec.split("=", 1)
    kind, rest = src.split(":", 1)
    if kind == "stand":
        tag, node = rest.rsplit(":", 1)
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[t["node"] == int(node)].copy()
        t["open"] = pd.to_datetime(t["open"], utc=True)
    elif kind == "zip":
        frames = []
        for part in rest.split("+"):
            path, *rng = part.split("@")
            z = zip_trades(path if os.path.isabs(path) else os.path.join(ROOT, path), ALL36)
            if rng:
                f, u = pd.Timestamp(rng[0], tz="UTC"), pd.Timestamp(rng[1], tz="UTC")
                z = z[(z["open"] >= f) & (z["open"] < u)]
            frames.append(z)
        t = pd.concat(frames, ignore_index=True)
    else:
        raise SystemExit(f"неизвестный источник {src}")
    t = t[t["pair"].isin(ALL36) & (t["open"] >= T0) & (t["open"] < TE)].copy()
    fy = t["pair"].map(FIRST_YEAR).fillna(2022).astype(int)
    t = t[t["open"].dt.year >= fy].copy()
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"].astype(float), unit="h")
    t["a"] = ((t["open"] - T0).dt.total_seconds() // 3600).astype(int)
    t["b"] = ((t["close"] - T0).dt.total_seconds() // 3600).astype(int).clip(upper=NH - 1)
    t["legs_h"] = t["legs_h"].fillna("") if "legs_h" in t.columns else ""
    t["src"] = label
    cols = ["src", "pair", "side", "open", "close", "dur_h", "year", "pnl", "reason", "legs_h", "a", "b"] + (["entries"] if "entries" in t.columns else [])
    return label, t[cols].sort_values(["open", "pair"], kind="mergesort").reset_index(drop=True)


def hourly(t: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    """Часовые ряды: число открытых сделок и занятая маржа (ноги)."""
    d = np.zeros(NH + 1)
    np.add.at(d, t["a"].values, 1.0)
    np.add.at(d, np.maximum(t["b"].values, t["a"].values + 1).clip(max=NH), -1.0)
    cnt = np.cumsum(d)[:NH]
    dm = np.zeros(NH + 1)
    for a, lh in zip(t["a"].values, t["legs_h"].values):
        if not lh:
            continue
        for leg in lh.split(";"):
            x, y, s = leg.split(":")
            s0, s1 = a + int(x), a + int(y)
            s1 = max(s1, s0 + 1)
            if s0 >= NH:
                continue
            dm[s0] += float(s)
            dm[min(s1, NH)] -= float(s)
    mrg = np.cumsum(dm)[:NH]
    return cnt, mrg


_CL: Dict[str, Tuple[np.ndarray, np.ndarray]] = {}


def closes(pair: str) -> Tuple[np.ndarray, np.ndarray]:
    """Open / close 1h на сетке часов окна (пропуски — протяжка)."""
    if pair not in _CL:
        df = pd.read_feather(os.path.join(DATA, f"{pair}_USDT_USDT-1h-futures.feather"), columns=["date", "open", "close"])
        df["date"] = pd.to_datetime(df["date"], utc=True)
        df = df.set_index("date").reindex(HOURS).ffill()
        _CL[pair] = (df["open"].values.astype(float), df["close"].values.astype(float))
    return _CL[pair]


def equity(t: pd.DataFrame) -> np.ndarray:
    """Часовая эквити с открытыми ногами (закрытый P&L по часу выхода + нереализованный P&L ног по закрытию часа)."""
    realized = np.zeros(NH)
    unreal = np.zeros(NH)
    np.add.at(realized, t["b"].values, t["pnl"].values.astype(float))
    for pair, a, lh, sd in zip(t["pair"].values, t["a"].values, t["legs_h"].values, t["side"].values):
        if not lh:
            continue
        op, cl = closes(pair)
        for leg in lh.split(";"):
            x, y, s = leg.split(":")
            s0, s1 = a + int(x), min(a + int(y), NH)
            if s1 <= s0 or s0 >= NH:
                continue
            px = op[s0]
            if not np.isfinite(px) or px <= 0:
                continue
            amt = float(s) * LEV / px
            unreal[s0:s1] += np.nan_to_num(amt * (cl[s0:s1] - px) * sd)
    return np.cumsum(realized) + unreal


def dd_level(x: np.ndarray, base: float = 0.0) -> float:
    if len(x) == 0:
        return 0.0
    peak = np.maximum.accumulate(np.concatenate([[base], x]))[1:]
    return float((peak - x).max())


def year_slices() -> Dict[int, slice]:
    out = {}
    for y in YEARS_ALL:
        a = int((pd.Timestamp(f"{y}-01-01", tz="UTC") - T0).value // H_NS)
        b = int((min(pd.Timestamp(f"{y + 1}-01-01", tz="UTC"), TE) - T0).value // H_NS)
        out[y] = slice(a, b)
    return out


YS = year_slices()


def q(x: np.ndarray, p: float) -> float:
    return float(np.quantile(x, p)) if len(x) else float("nan")


def c1_rows(name: str, cnt: np.ndarray, mrg: np.ndarray) -> List[Dict]:
    rows = []
    for y in YEARS_ALL + ["IS"]:
        sl = slice(0, H_IS1) if y == "IS" else YS[y]
        c, m = cnt[sl], mrg[sl]
        rows.append({"ряд": name, "год": y, "поз_мед": q(c, .5), "поз_p90": q(c, .9), "поз_p95": q(c, .95), "поз_p99": q(c, .99), "поз_макс": float(c.max()),
                     "маржа_мед": q(m, .5), "маржа_p95": q(m, .95), "маржа_p99": q(m, .99), "маржа_макс": float(m.max()),
                     "доля_≥1": float((c >= 1).mean()), "доля_≥5": float((c >= 5).mean()), "доля_≥10": float((c >= 10).mean()), "простой": float((c == 0).mean())})
    return rows


def ns(s: pd.Series) -> np.ndarray:
    """Время в наносекундах (единица колонки бывает ms — feather стенда)."""
    return s.values.astype("datetime64[ns]").astype("int64")


def overlap(x: pd.DataFrame, y: pd.DataFrame, nx: str, ny: str) -> List[Dict]:
    """По паре: пересечение окон сделок X со сделками Y той же пары, сдвиг входов, «один сетап» (вход Y в ±4 ч от входа X)."""
    inter = np.zeros(len(x), dtype=bool)
    near4 = np.zeros(len(x), dtype=bool)
    shift = np.full(len(x), np.nan)
    gy = {p: g for p, g in y.groupby("pair")}
    for p, gx in x.groupby("pair"):
        g = gy.get(p)
        if g is None or g.empty:
            continue
        xo, xc = ns(gx["open"]), ns(gx["close"])
        yo, yc = ns(g["open"]), ns(g["close"])
        m = (yo[None, :] < np.maximum(xc, xo + H_NS)[:, None]) & (np.maximum(yc, yo + H_NS)[None, :] > xo[:, None])
        dif = (yo[None, :] - xo[:, None]) / H_NS
        idx = gx.index.values
        inter[idx] = m.any(axis=1)
        near4[idx] = (np.abs(dif) <= 4.0).any(axis=1)
        dm = np.where(m, np.abs(dif), np.inf)
        j = dm.argmin(axis=1)
        sh = dif[np.arange(len(gx)), j]
        shift[idx] = np.where(m.any(axis=1), sh, np.nan)
    rows = []
    for yr in YEARS_ALL + ["IS", "все"]:
        if yr == "IS":
            s = x["year"].isin(YEARS).values
        elif yr == "все":
            s = np.ones(len(x), dtype=bool)
        else:
            s = (x["year"] == yr).values
        if not s.any():
            continue
        sh = shift[s & inter]
        pi, pn = x["pnl"].values[s & inter], x["pnl"].values[s & ~inter]
        rows.append({"X": nx, "Y": ny, "год": yr, "N_X": int(s.sum()), "доля_пересеч": float(inter[s].mean()), "доля_±4ч": float(near4[s].mean()),
                     "сдвиг_p10": q(sh, .1), "сдвиг_p25": q(sh, .25), "сдвиг_p50": q(sh, .5), "сдвиг_p75": q(sh, .75), "сдвиг_p90": q(sh, .9),
                     "Σ_пересеч": float(pi.sum()), "PF_пересеч": pf(pd.Series(pi)), "Σ_нет": float(pn.sum()), "PF_нет": pf(pd.Series(pn))})
    return rows


def daily_closed(t: pd.DataFrame) -> pd.Series:
    idx = pd.date_range(T0, TE - pd.Timedelta(days=1), freq="D", tz="UTC")
    return t["pnl"].groupby(t["close"].dt.floor("D")).sum().reindex(idx, fill_value=0.0)


def daily_eq(eq: np.ndarray) -> pd.Series:
    s = pd.Series(eq, index=HOURS)
    d = s.resample("D").last()
    d = d[(d.index >= T0) & (d.index < TE)]
    return d.diff().fillna(d.iloc[0])


def clusters(t: pd.DataFrame) -> pd.Series:
    """Дни (по дню выхода), где стопом закрылись сделки ≥ 3 разных пар; значение — число пар."""
    s = t[t["reason"].astype(str).str.contains("stop")]
    n = s.groupby(s["close"].dt.floor("D"))["pair"].nunique()
    return n[n >= 3]


def account(name: str, t: pd.DataFrame, eq: np.ndarray, cnt_by_trade: np.ndarray) -> Dict:
    ti = t[t["year"].isin(YEARS)]
    r: Dict = {"ряд": name, "N/год": len(ti) / 4}
    for y in YEARS:
        r[f"PF{y}"] = pf(ti.loc[ti["year"] == y, "pnl"])
    pfs = [r[f"PF{y}"] for y in YEARS]
    r["PFmin"] = float(np.nanmin(pfs)) if pfs else float("nan")
    r["PFavg"] = float(np.nanmean([p for p in pfs if np.isfinite(p)])) if pfs else float("nan")
    r["usd_y"] = float(ti["pnl"].sum()) / 4
    r["DD"] = max_dd(ti["close"], ti["pnl"])
    r["DDe"] = dd_level(eq[:H_IS1])
    r["mrg_pk"] = margin_peak(t.rename(columns={}))
    r["K2"] = r["mrg_pk"] + 2 * r["DD"]
    r["K2e"] = r["mrg_pk"] + 2 * r["DDe"]
    r["ret_K2"] = 100 * r["usd_y"] / r["K2"] if r["K2"] > 0 else float("nan")
    r["ret_K2e"] = 100 * r["usd_y"] / r["K2e"] if r["K2e"] > 0 else float("nan")
    t6 = t[t["year"] == 2026]
    r["S2026"] = float(t6["pnl"].sum())
    r["PF2026"] = pf(t6["pnl"])
    s26 = YS[2026]
    r["DDe2026"] = dd_level(eq[s26], base=float(eq[s26.start - 1]))
    ent = t["year"].isin(YEARS).values
    for n in (6, 10, 15):
        m = ent & (cnt_by_trade >= n)
        r[f"lim{n}_доля"] = float(m.sum() / ent.sum()) if ent.sum() else float("nan")
        r[f"lim{n}_Σ"] = float(t["pnl"].values[m].sum())
        r[f"lim{n}_PF"] = pf(pd.Series(t["pnl"].values[m]))
    r["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
    return r


def open_before(t: pd.DataFrame) -> np.ndarray:
    """Число сделок объединения, открытых на момент входа (вход раньше, выход позже входа; равный час входа — по порядку строк)."""
    o = t["a"].values
    c = np.maximum(t["b"].values, o + 1)
    order = np.lexsort((np.arange(len(t)), o))
    res = np.zeros(len(t), dtype=int)
    heap: List[int] = []
    for k in order:
        while heap and heap[0] <= o[k]:
            heapq.heappop(heap)
        res[k] = len(heap)
        heapq.heappush(heap, c[k])
    return res


def fnum(x: float, nd: int = 2) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    if isinstance(x, float) and np.isinf(x):
        return "∞"
    return f"{x:.{nd}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--series", nargs="+", required=True)
    ap.add_argument("--unions", nargs="*", default=[])
    ap.add_argument("--pairs-overlap", nargs="*", default=[], help="пары рядов для C2а «X:Y» (по умолчанию все пары рядов stand)")
    ap.add_argument("--corr", nargs="*", default=[], help="пары рядов для корреляций «X:Y»")
    a = ap.parse_args()
    od = os.path.join(BASE, "out", a.out)
    os.makedirs(od, exist_ok=True)
    S: Dict[str, pd.DataFrame] = {}
    for sp in a.series:
        k, t = load_series(sp)
        S[k] = t
        print(f"ряд {k}: сделок {len(t)}, IS {int(t['year'].isin(YEARS).sum())}, 2026 {int((t['year'] == 2026).sum())}, Σ IS {t.loc[t['year'].isin(YEARS), 'pnl'].sum():.1f}")
    U: Dict[str, pd.DataFrame] = dict(S)
    for u in a.unions:
        U[u] = pd.concat([S[x] for x in u.split("+")], ignore_index=True).sort_values(["open", "pair"], kind="mergesort").reset_index(drop=True)
    # C1 и C3
    c1, c3, EQ = [], [], {}
    for k, t in U.items():
        cnt, mrg = hourly(t)
        c1 += c1_rows(k, cnt, mrg)
        eq = equity(t)
        EQ[k] = eq
        c3.append(account(k, t, eq, open_before(t)))
        print(f"  {k}: C1 / C3 готово")
    C1 = pd.DataFrame(c1)
    C3 = pd.DataFrame(c3)
    C1.to_csv(os.path.join(od, "c1_load.csv"), index=False)
    C3.to_csv(os.path.join(od, "c3_account.csv"), index=False)
    # C2а
    pairs_ov = [tuple(x.split(":")) for x in a.pairs_overlap] or list(itertools.permutations(list(S.keys())[:4], 2))
    c2 = []
    for x, y in pairs_ov:
        c2 += overlap(S[x], S[y], x, y)
    C2 = pd.DataFrame(c2)
    C2.to_csv(os.path.join(od, "c2_overlap.csv"), index=False)
    # C2б корреляции
    corr_pairs = [tuple(x.split(":")) for x in a.corr] or list(itertools.combinations(list(S.keys())[:4], 2))
    cr = []
    for x, y in corr_pairs:
        dx, dy = daily_closed(S[x]), daily_closed(S[y])
        ex, ey = daily_eq(EQ[x]), daily_eq(EQ[y])
        for yr in YEARS_ALL + ["IS"]:
            if yr == "IS":
                m = (dx.index >= T0) & (dx.index < T1)
            else:
                m = dx.index.year == yr
            wx, wy = dx[m].resample("W").sum(), dy[m].resample("W").sum()
            cr.append({"X": x, "Y": y, "год": yr, "ρ_день_закр": float(dx[m].corr(dy[m])), "ρ_неделя_закр": float(wx.corr(wy)),
                       "ρ_день_эквити": float(ex[m].corr(ey[m])), "ρ_неделя_эквити": float(ex[m].resample("W").sum().corr(ey[m].resample("W").sum()))})
    CR = pd.DataFrame(cr)
    CR.to_csv(os.path.join(od, "c2_corr.csv"), index=False)
    # C2в часы и дни недели
    hrs = {}
    for k, t in S.items():
        hrs[k] = t["open"].dt.hour.value_counts(normalize=True).reindex(range(24), fill_value=0.0)
    HR = pd.DataFrame(hrs)
    dows = {k: t["open"].dt.dayofweek.value_counts(normalize=True).reindex(range(7), fill_value=0.0) for k, t in S.items()}
    DW = pd.DataFrame(dows)
    pnl_h = {k: t.groupby(t["open"].dt.hour)["pnl"].sum().reindex(range(24), fill_value=0.0) for k, t in S.items()}
    HR.to_csv(os.path.join(od, "c2_hours.csv"))
    DW.to_csv(os.path.join(od, "c2_dow.csv"))
    # C2г кластеры
    CL = {k: clusters(t) for k, t in S.items()}
    cl_rows = []
    for k, s in CL.items():
        row = {"ряд": k}
        for y in YEARS_ALL:
            row[str(y)] = int((s.index.year == y).sum())
        cl_rows.append(row)
    CLD = pd.DataFrame(cl_rows)
    CLD.to_csv(os.path.join(od, "c2_clusters.csv"), index=False)
    ov_cl = []
    keys = list(S.keys())
    for x, y in itertools.combinations(keys, 2):
        A, B = set(CL[x].index), set(CL[y].index)
        A1 = {d for d in A for e in (-1, 0, 1) if d + pd.Timedelta(days=e) in B}
        ov_cl.append({"X": x, "Y": y, "дней_X": len(A), "дней_Y": len(B), "общих": len(A & B), "X в ±1 дн от Y": len(A1),
                      "доля_X": len(A & B) / len(A) if A else float("nan"), "доля_Y": len(A & B) / len(B) if B else float("nan")})
    OVC = pd.DataFrame(ov_cl)
    OVC.to_csv(os.path.join(od, "c2_clusters_overlap.csv"), index=False)
    # отчёт
    L: List[str] = [f"# Блок C — одновременность сделок 1h / 2h / 4h ({a.out})", "",
                    "Ряды: " + "; ".join(a.series), "", "Объединения: " + "; ".join(a.unions), "",
                    "Стейк 100 × плечо 3 на ногу; окно входов 2022-01-01 → 2026-10-13; IS 2022–2025, 2026 отдельно; год сделки = год выхода (как стенд).", "",
                    "## C1. Загрузка по часам (позиции / маржа; IS и по годам)", "",
                    "| ряд | год | позиций мед / p90 / p95 / p99 / макс | маржа мед / p95 / p99 / макс | часов ≥ 1 / ≥ 5 / ≥ 10 поз. | простой |", "|---|---|---|---|---|---:|"]
    for _, r in C1.iterrows():
        L.append(f"| {r['ряд']} | {r['год']} | {r['поз_мед']:.0f} / {r['поз_p90']:.0f} / {r['поз_p95']:.0f} / {r['поз_p99']:.0f} / {r['поз_макс']:.0f} | "
                 f"{r['маржа_мед']:.0f} / {r['маржа_p95']:.0f} / {r['маржа_p99']:.0f} / {r['маржа_макс']:.0f} | "
                 f"{100 * r['доля_≥1']:.1f} / {100 * r['доля_≥5']:.1f} / {100 * r['доля_≥10']:.1f} % | {100 * r['простой']:.1f} % |")
    L += ["", "## C2а. Пересечения сделок по паре (X против Y той же пары)", "",
          "| X | Y | год | N X | доля X, пересекающихся с Y | доля X со входом Y в ±4 ч | сдвиг входа Y − X, ч (p10 / p25 / p50 / p75 / p90) | Σ / PF пересекающихся | Σ / PF остальных |",
          "|---|---|---|---:|---:|---:|---|---|---|"]
    for _, r in C2.iterrows():
        L.append(f"| {r['X']} | {r['Y']} | {r['год']} | {r['N_X']} | {100 * r['доля_пересеч']:.1f} % | {100 * r['доля_±4ч']:.1f} % | "
                 f"{fnum(r['сдвиг_p10'], 0)} / {fnum(r['сдвиг_p25'], 0)} / {fnum(r['сдвиг_p50'], 0)} / {fnum(r['сдвиг_p75'], 0)} / {fnum(r['сдвиг_p90'], 0)} | "
                 f"{r['Σ_пересеч']:.0f} / {fnum(r['PF_пересеч'])} | {r['Σ_нет']:.0f} / {fnum(r['PF_нет'])} |")
    L += ["", "## C2б. Корреляция P&L между рядами (Пирсон; закрытые сделки по дню выхода и прирост эквити с открытыми ногами)", "",
          "| X | Y | год | ρ день (закр.) | ρ неделя (закр.) | ρ день (эквити) | ρ неделя (эквити) |", "|---|---|---|---:|---:|---:|---:|"]
    for _, r in CR.iterrows():
        L.append(f"| {r['X']} | {r['Y']} | {r['год']} | {fnum(r['ρ_день_закр'])} | {fnum(r['ρ_неделя_закр'])} | {fnum(r['ρ_день_эквити'])} | {fnum(r['ρ_неделя_эквити'])} |")
    L += ["", "## C2в. Входы по часу суток UTC (доля входов ряда, %) и Σ P&L по часу входа", "",
          "| час | " + " | ".join(HR.columns) + " | " + " | ".join(f"Σ {c}" for c in HR.columns) + " |", "|---|" + "---:|" * (2 * len(HR.columns))]
    for h in range(24):
        L.append(f"| {h:02d} | " + " | ".join(f"{100 * HR.loc[h, c]:.1f}" for c in HR.columns) + " | " +
                 " | ".join(f"{pnl_h[c].loc[h]:.0f}" for c in HR.columns) + " |")
    L += ["", "Дни недели (доля входов, %; 0 — понедельник):", "", "| день | " + " | ".join(DW.columns) + " |", "|---|" + "---:|" * len(DW.columns)]
    for d in range(7):
        L.append(f"| {d} | " + " | ".join(f"{100 * DW.loc[d, c]:.1f}" for c in DW.columns) + " |")
    L += ["", "## C2г. Дни стоп-кластеров (≥ 3 разных пар со стопом за сутки, день выхода)", "", "| ряд | " + " | ".join(str(y) for y in YEARS_ALL) + " | дни 2026 |",
          "|---|" + "---:|" * len(YEARS_ALL) + "---|"]
    for k, s in CL.items():
        d26 = ", ".join(f"{d.strftime('%m-%d')} ({n})" for d, n in s[s.index.year == 2026].items())
        L.append(f"| {k} | " + " | ".join(str(int((s.index.year == y).sum())) for y in YEARS_ALL) + f" | {d26 or '—'} |")
    L += ["", "| X | Y | дней X | дней Y | общих | дней X в ±1 дн от дня Y |", "|---|---|---:|---:|---:|---:|"]
    for _, r in OVC.iterrows():
        L.append(f"| {r['X']} | {r['Y']} | {r['дней_X']} | {r['дней_Y']} | {r['общих']} | {r['X в ±1 дн от Y']} |")
    L += ["", "## C3. Общий счёт как информация (эквити по часам с открытыми ногами; блок 5 снят — без выбора плеча и лимита)", "",
          "| ряд / объединение | N/год | PF 22 / 23 / 24 / 25 | ср / мин | гейт M | USDT/год | DD закр. | DD эквити | пик маржи | K2 | K2′ | доход на K2 | доход на K2′ | 2026 Σ / PF / DD эквити |",
          "|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for _, r in C3.iterrows():
        L.append(f"| {r['ряд']} | {r['N/год']:.0f} | {fnum(r['PF2022'])} / {fnum(r['PF2023'])} / {fnum(r['PF2024'])} / {fnum(r['PF2025'])} | {fnum(r['PFavg'])} / {fnum(r['PFmin'])} | "
                 f"{'✓' if r['gateM'] else '✗'} | {r['usd_y']:+.0f} | {r['DD']:.0f} | {r['DDe']:.0f} | {r['mrg_pk']:.0f} | {r['K2']:.0f} | {r['K2e']:.0f} | "
                 f"{r['ret_K2']:.1f} % | {r['ret_K2e']:.1f} % | {r['S2026']:+.0f} / {fnum(r['PF2026'])} / {r['DDe2026']:.0f} |")
    L += ["", "«Лимит N связывает» (IS): доля входов, при которых уже открыто ≥ N позиций того же ряда / объединения, и их Σ / PF — верхняя оценка эффекта лимита, без выбора N.", "",
          "| ряд / объединение | ≥ 6: доля / Σ / PF | ≥ 10: доля / Σ / PF | ≥ 15: доля / Σ / PF |", "|---|---|---|---|"]
    for _, r in C3.iterrows():
        L.append(f"| {r['ряд']} | " + " | ".join(f"{100 * r[f'lim{n}_доля']:.1f} % / {r[f'lim{n}_Σ']:+.0f} / {fnum(r[f'lim{n}_PF'])}" for n in (6, 10, 15)) + " |")
    with open(os.path.join(od, "concur.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {od}/concur.md")


if __name__ == "__main__":
    main()
