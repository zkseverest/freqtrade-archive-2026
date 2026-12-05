#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §15.1 — метрики v4 «вариант × плечо» для OP (docker VPS-2: pandas; пути /freqtrade/...).

Плечо 5 / 10 — zip `t4v4L{5,10}_<конфиг>_<год>.zip` (2026 = январь–сентябрь). Плечо 3 — zip v1 / v2 как есть: ключевые — регрессии v2 (`t4v2r_op_*`, 2026 = янв–сен),
варианты v2 / v3 / v3.2 и сиды `t4v2s_*` — свои zip (янв–сен), остальной пул — zip v1 `<конфиг>_<год>.zip` (2026 = **январь–август**, колонка `w2026`).
Годы: без ML 2023–2026 (IS 2023–2025), ML 2024–2026 (IS 2024–2025).
На строку: годы Σ / PF / N / ликвидаций (причина выхода содержит «liquidat»); факт USDT/год = Σ IS ÷ лет IS; экв. = 100 · Σ IS ÷ Σ стейков × сделок/год (§1);
PF ср / мин по годам IS; DD закрытых — по последовательности сделок IS от 0; пик маржи — по исполненным ордерам IS (нога: стоимость ÷ плечо; частичный выход —
пропорционально; метод `grid_range/gl_m3_common.margin_events`); DD эквити — по часовым закрытиям OP 1h с открытыми ногами (метод `grid_range/gl_m5_equity.equity`);
**K2 = факт ÷ (пик маржи + DD закрытых)**, **K2′ = факт ÷ (пик маржи + 2 × DD эквити)** — дословно бриф §15.1; максимум маржи за все годы; 2026.
Контроль (бриф §15.1 п. 1): при 0 ликвидаций Σ IS и DD закрытых при плече L против плеча 3 ≈ ×(L ÷ 3) — колонки `kS`, `kDD`, флаг `scale_ok` (|k ÷ (L/3) − 1| ≤ 5 %).
Непрерывные (`--cont`): zip `<конфиг>_cont.zip`, год — по дате входа (как таблица v2-3), окно IS — по классу.
Выход: `analytics/runs/m2h/t4v4/metrics.csv` (и `metrics_cont.csv`).
Запуск: python /freqtrade/analytics/runs/_m2h_t4v4_metrics.py [--levs 3,5,10] [--grp key|rest|all] [--cont]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZD = Path("/freqtrade/backtest_results/m2h/m2h")
DATA = Path("/freqtrade/user_data/data/binance/futures")
L = Path("/freqtrade/analytics/runs/m2h/t4v4")
L3_MAP = {"t4p1_op_e10_40_s3t6_h48": "t4v2r_op_base", "t4ix_op_k0.35_m3_sz05": "t4v2r_op_k3", "t4p3_op_tp24_c25": "t4v2r_op_tp24",
          "t4p4c_op_tp24_c25_em60_C1": "t4v2r_op_C1"}
JS = ("t4v2", "t4v3", "t4v32")      # семейства с 2026 = янв–сен при плече 3
CONT = {"base": ("t4p1_op_e10_40_s3t6_h48", "base", "t4v2c_op_base"), "k3": ("t4ix_op_k0.35_m3_sz05", "base", "t4v2c_op_k3"),
        "C1": ("t4p4c_op_tp24_c25_em60_C1", "ml", "t4v2c_op_C1")}
_CLOSE: dict = {}


def close_1h() -> pd.Series:
    if "OP" not in _CLOSE:
        d = pd.read_feather(DATA / "OP_USDT_USDT-1h-futures.feather")
        d["date"] = pd.to_datetime(d["date"], utc=True)
        _CLOSE["OP"] = d.drop_duplicates("date").set_index("date")["close"].sort_index()
    return _CLOSE["OP"]


def load(z: Path) -> list[dict] | None:
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [t for s in d["strategy"].values() for t in s["trades"]]


def pf(x: np.ndarray) -> float:
    g, l = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l if l > 0 else (float("inf") if g > 0 else float("nan"))


def entries(t: dict) -> list[tuple[int, float, float, bool]]:
    """Исполненные ордера сделки: (мс, объём, цена, вход?) по времени."""
    out = []
    for o in t.get("orders") or []:
        if not o.get("order_filled_timestamp"):
            continue
        a = float(o.get("filled") or o.get("amount") or 0.0)
        px = float(o.get("safe_price") or o.get("average") or o.get("price") or 0.0)
        out.append((int(o["order_filled_timestamp"]), a, px, bool(o.get("ft_is_entry"))))
    return sorted(out)


def peak_margin(T: list[dict]) -> float:
    """Пик занятой маржи по ордерам (нога: + стоимость ÷ плечо; частичный выход: − маржа × доля объёма; закрытие — остаток в 0)."""
    ev: list[tuple[int, int, float]] = []
    for t in T:
        lev = float(t.get("leverage") or 1.0)
        stake = amt = 0.0
        for ts, a, px, ent in entries(t):
            if ent:
                d = a * px / lev
                stake += d
                amt += a
            elif amt > 0:
                d = -stake * min(1.0, a / amt)
                stake += d
                amt -= a
            else:
                continue
            ev.append((ts, 1 if d > 0 else 0, d))
        if abs(stake) > 1e-12:
            ev.append((int(t["close_timestamp"]), 0, -stake))
    if not ev:
        return 0.0
    ev.sort()                                         # в один момент — сначала уменьшения (0), потом входы (1)
    m = np.cumsum([e[2] for e in ev])
    return float(m.max())


def dd_closed(T: list[dict]) -> float:
    p = np.array([float(t["profit_abs"]) for t in sorted(T, key=lambda x: x["close_timestamp"])])
    if not len(p):
        return 0.0
    c = np.cumsum(p)
    return float((np.maximum.accumulate(np.maximum(c, 0.0)) - c).max())


def dd_equity(T: list[dict], t0: pd.Timestamp, t1: pd.Timestamp) -> float:
    """Просадка эквити по часам [t0, t1): закрытый P&L по часу закрытия + открытые ноги по закрытию 1h (сторона × (объём × close − стоимость))."""
    hours = pd.date_range(t0, t1 - pd.Timedelta(hours=1), freq="1h", tz="UTC")
    n = len(hours)
    px_all = close_1h().reindex(hours).ffill().to_numpy(float)
    closed, unreal = np.zeros(n), np.zeros(n)
    h0, step = hours[0].value, 3_600 * 10 ** 9
    for t in T:
        o_ns, c_ns = int(t["open_timestamp"]) * 10 ** 6, int(t["close_timestamp"]) * 10 ** 6
        hc = (c_ns - h0) // step
        if 0 <= hc < n:
            closed[hc] += float(t["profit_abs"])
        a, b = max((o_ns - h0) // step, 0), min(hc, n)
        if b <= a:
            continue
        amt, cost = np.zeros(b - a), np.zeros(b - a)
        A = C = 0.0
        for ts, q, p, ent in entries(t):
            if ent:
                A, C = A + q, C + q * p
            elif A > 0:
                f = min(1.0, q / A)
                A, C = A - q, C * (1.0 - f)
            k = max((ts * 10 ** 6 - h0) // step - a, 0)
            if k < b - a:
                amt[k:], cost[k:] = A, C
        side = -1.0 if t["is_short"] else 1.0
        u = side * (amt * px_all[a:b] - cost)
        unreal[a:b] += np.where(np.isfinite(u), u, 0.0)
    eq = np.cumsum(closed) + unreal
    return float((np.maximum.accumulate(np.maximum(eq, 0.0)) - eq).max())


def metrics(by_year: dict[int, list[dict]], is_years: tuple[int, ...]) -> dict:
    r: dict = {}
    for y, T in by_year.items():
        p = np.array([float(t["profit_abs"]) for t in T])
        r[f"S{y}"], r[f"PF{y}"], r[f"N{y}"] = round(float(p.sum()), 2), round(pf(p), 3), len(T)
        r[f"liq{y}"] = sum(1 for t in T if "liquidat" in str(t.get("exit_reason", "")).lower())
    T_is = [t for y in is_years for t in by_year.get(y, [])]
    T_all = [t for T in by_year.values() for t in T]
    s_is = float(sum(float(t["profit_abs"]) for t in T_is))
    st_is = float(sum(float(t["stake_amount"]) for t in T_is))
    ny = len(is_years)
    r["fact"] = round(s_is / ny, 2)
    r["eq"] = round(100 * s_is / st_is * (len(T_is) / ny), 2) if st_is else float("nan")
    pfs = [r.get(f"PF{y}", float("nan")) for y in is_years]
    r["PF_avg"], r["PF_min"] = round(float(np.nanmean(pfs)), 3), round(float(np.nanmin(pfs)), 3)
    r["N_yr"] = round(len(T_is) / ny, 1)
    r["DD"] = round(dd_closed(T_is), 2)
    r["peak_margin"] = round(peak_margin(T_is), 2)
    r["DDeq"] = round(dd_equity(T_is, pd.Timestamp(f"{is_years[0]}-01-01", tz="UTC"), pd.Timestamp(f"{is_years[-1] + 1}-01-01", tz="UTC")), 2)
    r["K2"] = round(r["fact"] / (r["peak_margin"] + r["DD"]), 4) if (r["peak_margin"] + r["DD"]) > 0 else float("nan")
    r["K2p"] = round(r["fact"] / (r["peak_margin"] + 2 * r["DDeq"]), 4) if (r["peak_margin"] + 2 * r["DDeq"]) > 0 else float("nan")
    r["max_margin_all"] = round(peak_margin(T_all), 2)
    r["liq"] = sum(r.get(f"liq{y}", 0) for y in by_year)
    return r


def l3_name(cfg: str) -> tuple[str, str]:
    if cfg in L3_MAP:
        return L3_MAP[cfg], "янв–сен"
    return cfg, ("янв–сен" if cfg.startswith(JS) else "янв–авг")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--levs", default="3,5,10")
    ap.add_argument("--grp", default="all")
    ap.add_argument("--cont", action="store_true")
    a = ap.parse_args()
    levs = [int(x) for x in a.levs.split(",")]
    if a.cont:
        rows = []
        for k, (src, cls, ref3) in CONT.items():
            for lev in levs:
                name = ref3 if lev == 3 else f"t4v4cL{lev}_op_{k}"
                T = load(ZD / f"{name}_cont.zip")
                if T is None:
                    rows.append({"obj": k, "lev": lev, "name": name, "status": "нет zip"})
                    continue
                by: dict[int, list[dict]] = {}
                for t in T:
                    by.setdefault(pd.Timestamp(int(t["open_timestamp"]), unit="ms", tz="UTC").year, []).append(t)
                is_y = (2023, 2024, 2025) if cls == "base" else (2024, 2025)
                rows.append({"obj": k, "lev": lev, "name": name, "status": "ok", **metrics(dict(sorted(by.items())), is_y)})
        pd.DataFrame(rows).to_csv(L / "metrics_cont.csv", index=False)
        print(pd.DataFrame(rows)[["obj", "lev", "fact", "eq", "PF_avg", "PF_min", "DD", "peak_margin", "DDeq", "K2", "K2p", "liq"]].to_string(index=False))
        return
    lst = pd.read_csv(L / "list_all.tsv", sep="\t")
    if a.grp != "all":
        lst = lst[lst.grp == a.grp]
    rows = []
    for r0 in lst.itertuples(index=False):
        years = (2023, 2024, 2025, 2026) if r0.ml == "base" else (2024, 2025, 2026)
        is_y = years[:-1]
        base3 = None
        for lev in sorted(levs):
            if lev == 3:
                name, w26 = l3_name(r0.cfg)
            else:
                name, w26 = f"t4v4L{lev}_{r0.cfg}", "янв–сен"
            by = {y: load(ZD / f"{name}_{y}.zip") for y in years}
            miss = [y for y, T in by.items() if T is None]
            row = {"cfg": r0.cfg, "ml": r0.ml, "eng": r0.eng, "grp": r0.grp, "lev": lev, "name": name, "w2026": w26}
            if miss:
                rows.append({**row, "status": f"нет zip {miss}"})
                continue
            m = metrics(by, is_y)
            row.update({"status": "ok", **m})
            if lev == 3:
                base3 = m
            elif base3 is not None:
                k = lev / 3
                kS = m["fact"] / base3["fact"] if base3["fact"] else float("nan")
                kDD = m["DD"] / base3["DD"] if base3["DD"] else float("nan")
                row.update({"kS": round(kS, 3), "kDD": round(kDD, 3),
                            "scale_ok": bool(m["liq"] == 0 and abs(kS / k - 1) <= 0.05 and abs(kDD / k - 1) <= 0.05) if m["liq"] == 0 else "ликвидации"})
            rows.append(row)
    out = pd.DataFrame(rows)
    fn = L / ("metrics.csv" if a.grp == "all" else f"metrics_{a.grp}.csv")
    out.to_csv(fn, index=False)
    ok = out[out.status == "ok"]
    print(f"строк {len(out)}, ok {len(ok)}, без zip {int((out.status != 'ok').sum())}; ликвидаций всего {int(ok['liq'].sum())}; → {fn}")
    if "scale_ok" in ok:
        sc = ok[ok.lev != 3]
        print("контроль масштаба (L5/L10, 0 ликвидаций): в пределах 5 % —", int((sc.scale_ok == True).sum()), "из", len(sc))  # noqa: E712


if __name__ == "__main__":
    main()
