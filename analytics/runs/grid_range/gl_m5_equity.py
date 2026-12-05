"""
Grid-Range m5 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §13.1, блок N): две просадки единого прогона freqtrade — по закрытым сделкам (как m3) и по эквити
с открытыми позициями, — K2 и K2′, длительности, исход «бывших стопов» без стопа.

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m5_equity.py --spec analytics/runs/grid_range/out/m5/n_spec.json --out m5_N_table

spec — список {tag, zip, num | carrier, label, base (тег опоры со стопом для «бывших стопов»)}.
Эквити по часам = Σ закрытого P&L (profit_abs по часу закрытия) + Σ по открытым сделкам сторона × (объём × close 1h − стоимость ног) — ноги из исполненных ордеров
(частичные выходы уменьшают объём и стоимость пропорционально); комиссии и фандинг открытых сделок — в момент закрытия (в profit_abs). Окно IS 2022–2025.
maxDD эквити — от нуля, глубина / дата дна / длительность (от пика до восстановления или до конца окна); максимальный незафиксированный убыток одной сделки и портфеля.
K2 = пик маржи (по ордерам) + 2 × maxDD закрытых (дневной P&L); K2′ = пик маржи + 2 × maxDD эквити; доход — USDT/год ÷ K.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import IS_YEARS, T_IS0, T_IS1, daily, load_ft, max_dd, peaks, pf  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
D0, D1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-10-01", tz="UTC")
HOURS = pd.date_range(T_IS0, T_IS1 - pd.Timedelta(hours=1), freq="1h", tz="UTC")
_CLOSE: Dict[str, pd.Series] = {}


def close_1h(pb: str) -> pd.Series:
    """Закрытия 1h пары на сетке часов IS (метка — начало часа; значение — закрытие этого часа), пропуски — ffill."""
    if pb not in _CLOSE:
        df = pd.read_feather(os.path.join(DATA, f"{pb}_USDT_USDT-1h-futures.feather"))
        df["date"] = pd.to_datetime(df["date"], utc=True)
        _CLOSE[pb] = df.drop_duplicates("date").set_index("date")["close"].reindex(HOURS).ffill()
    return _CLOSE[pb]


def equity(tr: pd.DataFrame) -> Dict:
    """Эквити по часам IS, maxDD эквити, незафиксированные убытки."""
    n = len(HOURS)
    unreal = np.zeros(n)
    closed = np.zeros(n)
    worst_trade = 0.0
    worst_pair = ""
    h0 = HOURS[0].value
    step = 3600 * 10 ** 9
    for r in tr.itertuples(index=False):
        hc = int((r.close.value - h0) // step)
        if 0 <= hc < n:
            closed[hc] += float(r.profit_abs)
        orders = sorted([o for o in (r.orders or []) if o.get("order_filled_timestamp")], key=lambda o: o["order_filled_timestamp"])
        ho = int((r.open.value - h0) // step)
        a, b = max(ho, 0), min(hc, n)
        if b <= a:
            continue
        px = close_1h(r.pb).values[a:b]
        amt = np.zeros(b - a)
        cost = np.zeros(b - a)
        A = C = 0.0
        for o in orders:
            hf = int((int(o["order_filled_timestamp"]) * 10 ** 6 - h0) // step)
            q = float(o.get("filled") or o.get("amount") or 0.0)
            p = float(o.get("safe_price") or o.get("average") or o.get("price") or 0.0)
            if o.get("ft_is_entry"):
                A, C = A + q, C + q * p
            elif A > 0:
                f = min(1.0, q / A)
                A, C = A - q, C * (1.0 - f)
            k = max(hf - a, 0)
            if k < b - a:
                amt[k:] = A
                cost[k:] = C
        side = -1.0 if r.is_short else 1.0
        u = side * (amt * px - cost)
        u = np.where(np.isfinite(u), u, 0.0)
        unreal[a:b] += u
        if len(u) and u.min() < worst_trade:
            worst_trade, worst_pair = float(u.min()), f"{r.pb} {r.open:%Y-%m-%d}"
    eq = np.cumsum(closed) + unreal
    hi = np.maximum.accumulate(np.maximum(eq, 0.0))
    ddv = hi - eq
    k = int(ddv.argmax())
    dd = float(ddv[k])
    kp = int(np.argmax(eq[:k + 1])) if k > 0 and eq[:k + 1].max() > 0 else 0
    rec = np.where(eq[k:] >= hi[k])[0]
    dur_h = (int(rec[0]) + k - kp) if len(rec) else (n - kp)
    return {"DDeq": dd, "DDeq_lo": str(HOURS[k].date()), "DDeq_days": dur_h / 24.0, "unreal_port_min": float(unreal.min()),
            "unreal_trade_min": worst_trade, "unreal_trade_at": worst_pair}


def outcome_of_stops(tr: pd.DataFrame, base_zip: str) -> Dict:
    """Сделки, закрытые в опоре стопом, — их исход без стопа (по (пара, вход))."""
    b, _ = load_ft(base_zip)
    st = b[b["exit_reason"].isin(("stop_loss", "trailing_stop_loss"))]
    m = tr.set_index(["pair", "open"])
    out: Dict[str, List[float]] = {"средняя +": [], "средняя −": [], "барьер": [], "ликвидация": [], "иное": [], "нет сделки": []}
    for p, o in zip(st["pair"], st["open"]):
        if (p, o) not in m.index:
            out["нет сделки"].append(0.0)
            continue
        x = m.loc[(p, o)]
        x = x.iloc[0] if isinstance(x, pd.DataFrame) else x
        er, v = str(x["exit_reason"]), float(x["profit_abs"])
        key = ("средняя +" if v > 0 else "средняя −") if er == "mean" else ("барьер" if er == "time" else ("ликвидация" if er == "liquidation" else "иное"))
        out[key].append(v)
    return {"stops_base": len(st), "stops_base_S": float(st["profit_abs"].sum()),
            "stops_now": "; ".join(f"{k} {len(v)} ({sum(v):+.0f})" for k, v in out.items() if v)}


def row(spec: Dict, all_specs: Dict[str, Dict]) -> Dict:
    tr, _ = load_ft(spec["zip"])
    didx = pd.date_range(D0, D1 - pd.Timedelta(days=1), freq="D", tz="UTC")
    d = daily(tr, didx)
    ti = tr[tr["year"].isin(IS_YEARS)]
    dd, _, t_lo = max_dd(d[d.index < T_IS1])
    mpk, ppk = peaks(tr, T_IS0, T_IS1)
    pfs = [pf(ti.loc[ti["year"] == y, "profit_abs"]) for y in IS_YEARS]
    s_is = float(ti["profit_abs"].sum())
    usd = s_is / len(IS_YEARS)
    eq = equity(tr[(tr["close"] >= T_IS0) & (tr["open"] < T_IS1)])
    K2, K2e = mpk + 2.0 * dd, mpk + 2.0 * eq["DDeq"]
    dur = (tr["close"] - tr["open"]).dt.total_seconds() / 3600.0
    liq = tr[tr["exit_reason"] == "liquidation"]
    t26 = tr[tr["year"] == 2026]
    r = {"tag": spec["tag"], "label": spec["label"], "N_yr": len(ti) / 4, **{f"PF{y}": p for y, p in zip(IS_YEARS, pfs)}, "PFmin": min(pfs),
         "PFmean": float(np.mean(pfs)), "S_IS": s_is, "usd_yr": usd, "DD": dd, "DD_lo": str(t_lo.date()) if t_lo is not None else "", "mrg_pk": mpk, "pos_pk": ppk,
         "K2": K2, "roc": 100.0 * usd / K2 if K2 > 0 else float("nan"), **eq, "K2e": K2e, "roc_e": 100.0 * usd / K2e if K2e > 0 else float("nan"),
         "S_DDe": s_is / eq["DDeq"] if eq["DDeq"] > 0 else float("inf"), "S_DD": s_is / dd if dd > 0 else float("inf"),
         "liq_N": len(liq), "liq_S": float(liq["profit_abs"].sum()), "S2026": float(t26["profit_abs"].sum()), "N2026": len(t26),
         "dur_med": float(dur.median()), "dur_p90": float(dur.quantile(0.9)), "dur_max": float(dur.max()), "dur_gt96": float((dur > 96).mean()),
         "gateM": all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3,
         "reasons": ", ".join(f"{k} {v}" for k, v in ti["exit_reason"].value_counts().items())}
    if "enter_tag" in ti.columns:                                  # m5 R во freqtrade: перезаходы (метка входа re)
        re_ = ti[ti["enter_tag"] == "re"]
        r.update({"re_N": len(re_), "re_S": float(re_["profit_abs"].sum()), "re_PF": pf(re_["profit_abs"]) if len(re_) else float("nan")})
    if spec.get("base") and spec["base"] in all_specs:
        r.update(outcome_of_stops(tr, all_specs[spec["base"]]["zip"]))
    return r


def fmt(x: float, nd: int = 2) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", default="m5_N_table")
    a = ap.parse_args()
    specs = json.load(open(a.spec))
    by = {s["tag"]: s for s in specs}
    rows = []
    for s in specs:
        if not os.path.exists(s["zip"]):
            print(f"нет {s['zip']}")
            continue
        rows.append(row(s, by))
        r = rows[-1]
        print(f"{r['tag']}: Σ {r['S_IS']:+.0f} DD {r['DD']:.0f} / эквити {r['DDeq']:.0f}, K2 {r['K2']:.0f} / K2′ {r['K2e']:.0f}, доход {r['roc']:.1f} / {r['roc_e']:.1f}, "
              f"ликв. {r['liq_N']}", flush=True)
    df = pd.DataFrame(rows)
    os.makedirs(os.path.join(OUT, "m5"), exist_ok=True)
    df.to_csv(os.path.join(OUT, "m5", f"{a.out}.csv"), index=False)
    L = ["# Grid m5 §13.1 — без стопа (freqtrade, 36 пар одним ботом; isolated, стейк 100 на ногу = маржа; IS 2022–2025, 2026 — январь–сентябрь)", "",
         "Две просадки: по закрытым сделкам (дневной P&L, как m3) и по эквити с открытыми позициями (часовые закрытия, ноги из ордеров). K2 = пик маржи + 2 × DD закрытых; "
         "K2′ = пик маржи + 2 × DD эквити. Доход — USDT/год ÷ K. Незафиксированный убыток — минимум по часам (одна сделка / весь портфель).", "",
         "| вариант | сд./год | PF 22 / 23 / 24 / 25 | PF мин | Σ 22–25 | USDT/год | DD закр. | DD эквити (дно, дней) | пик маржи | K2 / K2′ | доход на K2 / K2′, %/год | "
         "Σ / DD эквити | незафикс. убыток: сделка / портфель | ликвидаций N / Σ | длит. ч: медиана / p90 / макс. (> 96 ч) | 2026 Σ (N) | гейт M | бывшие стопы опоры → исход |",
         "|---|---:|---|---:|---:|---:|---:|---|---:|---|---|---:|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['label']} | {r['N_yr']:.0f} | {' / '.join(fmt(r[f'PF{y}']) for y in IS_YEARS)} | {fmt(r['PFmin'])} | {r['S_IS']:+.0f} | {r['usd_yr']:+.0f} | "
                 f"{r['DD']:.0f} | {r['DDeq']:.0f} ({r['DDeq_lo']}, {r['DDeq_days']:.0f}) | {r['mrg_pk']:.0f} | {r['K2']:.0f} / {r['K2e']:.0f} | "
                 f"{fmt(r['roc'], 1)} / {fmt(r['roc_e'], 1)} | {fmt(r['S_DDe'], 1)} | {r['unreal_trade_min']:+.0f} ({r['unreal_trade_at']}) / {r['unreal_port_min']:+.0f} | "
                 f"{r['liq_N']} / {r['liq_S']:+.0f} | {r['dur_med']:.0f} / {r['dur_p90']:.0f} / {r['dur_max']:.0f} ({100 * r['dur_gt96']:.0f} %) | "
                 f"{r['S2026']:+.0f} ({r['N2026']}) | {'✓' if r['gateM'] else '✗'} | {r.get('stops_now', '—')} |"
                 + (f" перезаходов {r['re_N']} / {r['re_S']:+.0f} / PF {fmt(r['re_PF'])}" if r.get("re_N") else ""))
    md = "\n".join(L)
    open(os.path.join(OUT, "m5", f"{a.out}.md"), "w").write(md + "\n")
    print(md)
    print("M5_EQUITY_OK")


if __name__ == "__main__":
    main()
