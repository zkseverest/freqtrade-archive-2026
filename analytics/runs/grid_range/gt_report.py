"""
Grid TF (фабрика Grid_TF_Compare, бриф §3 / §8): отчёт по прогонам стенда — портфель 10 пар по годам и таблица «пара × узел × год».

Метрики узла (портфель пар списка, IS 2022–2025, год сделки = год выхода, как у стенда):
  PF по годам, мин / ср; Σ и USDT/год (стейк 100 × плечо 3 на ногу); N/год; maxDD — дневной P&L по дню выхода (календарная сетка);
  Σ / DD; пик маржи — сумма маржи открытых ног всех пар по часам (интервалы ног legs_h, GRID_M5_COLS=1); K2 = пик маржи + 2 × DD; доход на K2 = USDT/год ÷ K2;
  доля стопов, ног на сделку (макс.), медиана часов в сделке; издержки — вход + выход каждой ноги × 300 USDT × (0.06 % + 0.02 %) и их доля от валового (net + издержки);
  ATR % сигнала и |ход| сделки (медианы) — «ход против издержек»; гейт M (PF ≥ 1.2 ∀ год и ≥ 1.5 в ≥ 3 из 4), класс A (PF ≥ 1.2 ∀ год).
    python analytics/runs/grid_range/gt_report.py --runs t_1_1a t_1_1b t_1_2 ... --out out/t_1/report [--pairs ...] [--bench-zip №1=runs/...zip №6=...]
  run = <тег out>[=<тег файла узлов>] (по умолчанию файл узлов nodes_<тег>_tags.json для подписей).
"""
from __future__ import annotations

import argparse
import json
import os
import zipfile
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
YEARS = [2022, 2023, 2024, 2025]
T0, T1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-01-01", tz="UTC")
COST_PER_LEG = 300.0 * 2 * (0.0006 + 0.0002)      # вход + выход ноги: комиссия 0.06 % и проскальзывание 0.02 % на сторону × нотионал 300


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def max_dd(close: pd.Series, pnl: pd.Series) -> float:
    """Максимальная просадка по дневному P&L (день выхода), календарная сетка IS; пик не ниже 0."""
    if len(pnl) == 0:
        return 0.0
    d = pnl.groupby(close.dt.floor("D")).sum()
    idx = pd.date_range(T0, T1 - pd.Timedelta(days=1), freq="D", tz="UTC")
    c = d.reindex(idx, fill_value=0.0).cumsum()
    return float((c.cummax().clip(lower=0) - c).max())


def margin_peak(tr: pd.DataFrame) -> float:
    """Пик суммарной маржи открытых ног (все пары) в окне IS по интервалам legs_h «откр:закр:стейк» (часы от входа)."""
    if "legs_h" not in tr.columns or tr.empty:
        return float("nan")
    ts, vs = [], []
    for o, lh in zip(tr["open"].values, tr["legs_h"].values):
        if not isinstance(lh, str) or not lh:
            continue
        t0 = pd.Timestamp(o).value
        for leg in lh.split(";"):
            a, b, s = leg.split(":")
            ts += [t0 + int(a) * 3_600_000_000_000, t0 + int(b) * 3_600_000_000_000]
            vs += [float(s), -float(s)]
    if not ts:
        return 0.0
    t = np.asarray(ts, dtype=np.int64)
    v = np.asarray(vs)
    order = np.lexsort((v, t))                     # в один момент сначала закрытия (−), потом открытия (+)
    t, v = t[order], v[order]
    m = np.cumsum(v)
    sel = (t >= T0.value) & (t < T1.value)
    return float(m[sel].max()) if sel.any() else 0.0


def node_metrics(t: pd.DataFrame) -> Dict:
    """Метрики портфеля одного узла по сделкам (уже отфильтрованным по парам и годам)."""
    out: Dict = {}
    for y in YEARS:
        ty = t[t["year"] == y]
        out[f"PF{y}"] = pf(ty["pnl"])
        out[f"S{y}"] = float(ty["pnl"].sum())
        out[f"N{y}"] = int(len(ty))
    pfs = [out[f"PF{y}"] for y in YEARS]
    fin = [p for p in pfs if np.isfinite(p)]
    out["PFmin"] = float(min(pfs)) if pfs else float("nan")
    out["PFavg"] = float(np.mean(fin)) if fin else float("nan")
    out["sum"] = float(t["pnl"].sum())
    out["usdt_y"] = out["sum"] / len(YEARS)
    out["N"] = int(len(t))
    out["N_y"] = len(t) / len(YEARS)
    close = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    out["DD"] = max_dd(close, t["pnl"])
    out["S_DD"] = out["sum"] / out["DD"] if out["DD"] > 0 else float("inf")
    out["mrg_pk"] = margin_peak(t)
    out["K2"] = out["mrg_pk"] + 2 * out["DD"] if np.isfinite(out["mrg_pk"]) else float("nan")
    out["ret_K2"] = 100 * out["usdt_y"] / out["K2"] if out["K2"] and np.isfinite(out["K2"]) and out["K2"] > 0 else float("nan")
    out["stop"] = 100 * float((t["reason"] == "stop").mean()) if len(t) else float("nan")
    out["legs"] = float(t["max_legs"].mean()) if len(t) else float("nan")
    out["hours"] = float(t["dur_h"].median()) if len(t) else float("nan")
    cost = float(t["entries"].sum()) * COST_PER_LEG
    out["cost"] = cost
    out["cost_share"] = 100 * cost / (out["sum"] + cost) if (out["sum"] + cost) > 0 else float("nan")
    out["atr_med"] = float(t["atr_pct"].median()) if len(t) else float("nan")
    out["move_med"] = float(t["move_pct"].abs().median()) if len(t) else float("nan")
    out["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
    out["classA"] = bool(all(p >= 1.2 for p in pfs))
    return out


def f2(x: float, nd: int = 2) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    if isinstance(x, float) and np.isinf(x):
        return "∞"
    return f"{x:.{nd}f}"


def load_run(spec: str, pairs: List[str]) -> List[Dict]:
    """Узлы прогона: (метка, сделки). spec = тег[=тег узлов]."""
    tag, ntag = (spec.split("=", 1) + [None])[:2] if "=" in spec else (spec, spec)
    tr_all = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    tr_all = tr_all[tr_all["pair"].isin(pairs)].copy()
    tr_all["open"] = pd.to_datetime(tr_all["open"], utc=True)
    tr = tr_all[tr_all["year"].isin(YEARS)]
    tpath = os.path.join(BASE, f"nodes_{ntag}_tags.json")
    tags = json.load(open(tpath)) if os.path.exists(tpath) else []
    nn = len(pd.read_csv(os.path.join(BASE, "out", tag, "nodes.csv")))
    rows = []
    for k in range(nn):
        rows.append({"run": tag, "node": k, "label": tags[k] if k < len(tags) else f"{tag}#{k}", "trades": tr[tr["node"] == k],
                     "trades_all": tr_all[tr_all["node"] == k]})
    return rows


def zip_trades(path: str, pairs: List[str]) -> pd.DataFrame:
    """Сделки freqtrade-zip в формате стенда (pnl, open, dur_h, year выхода, reason stop/…, max_legs, entries, atr_pct/move_pct — нет)."""
    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(z.read(name))
    rows = []
    for _, res in data["strategy"].items():
        for t in res["trades"]:
            p = t["pair"].split("/")[0]
            if p not in pairs:
                continue
            o = pd.Timestamp(t["open_date"]).tz_convert("UTC")
            c = pd.Timestamp(t["close_date"]).tz_convert("UTC")
            orders = t.get("orders") or []
            if orders:                                   # ноги = исполненные ордера входа (ft_is_entry; иначе сторона ордера = сторона входа)
                ent_side = "sell" if t.get("is_short") else "buy"
                n_ent = sum(1 for o_ in orders if (o_.get("ft_is_entry") if "ft_is_entry" in o_ else o_.get("ft_order_side") == ent_side))
            else:
                n_ent = int(t.get("nr_of_successful_entries") or 1)
            n_ent = max(1, n_ent)
            # интервалы ног для пика маржи: вход каждого исполненного ордера входа → закрытие сделки, маржа = стоимость ордера / плечо
            lev = float(t.get("leverage") or 3.0)
            legs = []
            for o_ in orders:
                is_ent = o_.get("ft_is_entry") if "ft_is_entry" in o_ else o_.get("ft_order_side") == ("sell" if t.get("is_short") else "buy")
                ts = o_.get("order_filled_timestamp")
                if not is_ent or not ts:
                    continue
                a_h = int(round((pd.Timestamp(int(ts), unit="ms", tz="UTC") - o).total_seconds() / 3600.0))
                b_h = int(round((c - o).total_seconds() / 3600.0))
                legs.append(f"{max(a_h, 0)}:{max(b_h, a_h, 0)}:{float(o_.get('cost') or 300.0) / lev:.6g}")
            rows.append({"pair": p, "open": o, "dur_h": (c - o).total_seconds() / 3600.0, "year": c.year, "pnl": float(t["profit_abs"]),
                         "side": -1 if t.get("is_short") else 1, "legs_h": ";".join(legs),
                         "reason": "stop" if "stop" in str(t.get("exit_reason")) else str(t.get("exit_reason")), "max_legs": n_ent,
                         "entries": n_ent, "atr_pct": np.nan, "move_pct": np.nan})
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True, help="префикс выходных файлов (относительно grid_range/)")
    ap.add_argument("--pairs", nargs="*", default=PAIRS)
    ap.add_argument("--bench-zip", nargs="*", default=[], help="метка=путь к zip freqtrade (строки-бенчмарки, пик маржи — нет)")
    ap.add_argument("--title", default="Grid TF — отчёт")
    ap.add_argument("--pair-table", action="store_true", help="таблица «пара × узел × год» (полная)")
    ap.add_argument("--sides", action="store_true", help="раздел «стороны» (лонг / шорт) для узлов с обеими сторонами")
    ap.add_argument("--axis-ref", action="store_true", help="колонка правила оси: лет с PF выше носителя (узел 0 прогона)")
    a = ap.parse_args()
    nodes: List[Dict] = []
    for spec in a.runs:
        nodes += load_run(spec, a.pairs)
    for b in a.bench_zip:
        lab, path = b.split("=", 1)
        zt = zip_trades(path, a.pairs)
        nodes.append({"run": "freqtrade", "node": -1, "label": f"freqtrade {lab}", "trades": zt[zt["year"].isin(YEARS)] if len(zt) else zt,
                      "trades_all": zt})
    recs = []
    for nd in nodes:
        m = node_metrics(nd["trades"])
        ta = nd.get("trades_all")
        t26 = ta[ta["year"] == 2026] if ta is not None and len(ta) else pd.DataFrame(columns=["pnl"])
        m26 = {"S2026": float(t26["pnl"].sum()), "PF2026": pf(t26["pnl"]) if len(t26) else float("nan"), "N2026": int(len(t26))}
        recs.append({"run": nd["run"], "node": nd["node"], "label": nd["label"], **m, **m26})
    R = pd.DataFrame(recs)
    if a.axis_ref:                                   # правило оси: PF выше носителя (узел 0 того же прогона) в ≥ 3 годах из 4
        beat = []
        for _, r in R.iterrows():
            b = R[(R["run"] == r["run"]) & (R["node"] == 0)]
            if r["node"] <= 0 or b.empty:
                beat.append(np.nan)
                continue
            b = b.iloc[0]
            beat.append(int(sum(r[f"PF{y}"] > b[f"PF{y}"] for y in YEARS)))
        R["beat"] = beat
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    R.to_csv(out + "_nodes.csv", index=False)
    L = [f"# {a.title}", "", f"Пары ({len(a.pairs)}): {' '.join(a.pairs)} · IS 2022–2025 · стенд slip 0.02 % × 2, комиссия 0.06 % × 2, фандинг · стейк 100 × плечо 3 на ногу.",
         "Гейт M: PF ≥ 1.2 каждый год и ≥ 1.5 в ≥ 3 из 4; класс A: PF ≥ 1.2 каждый год. K2 = пик маржи + 2 × maxDD; доход на K2 = USDT/год ÷ K2.", "",
         "| прогон | узел | PF 22 / 23 / 24 / 25 | мин / ср | гейт M | Σ | USDT/год | N/год | maxDD | Σ / DD | пик маржи | K2 | доход на K2, %/год | стопы % | ног | ч в сделке | издержки, % валового | ATR % / |ход| % | 2026: Σ / PF / N |",
         "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|"]
    for _, r in R.iterrows():
        pfs = " / ".join(f2(r[f"PF{y}"]) for y in YEARS)
        gm = "✓" if r["gateM"] else ("A" if r["classA"] else "✗")
        if a.axis_ref and np.isfinite(r.get("beat", np.nan)):
            gm += f" · ось {int(r['beat'])}/4{' ✓' if r['beat'] >= 3 else ''}"
        L.append(f"| {r['run']} | {r['label']} | {pfs} | {f2(r['PFmin'])} / {f2(r['PFavg'])} | {gm} | {r['sum']:+.0f} | {r['usdt_y']:+.0f} | {r['N_y']:.0f} | "
                 f"{r['DD']:.0f} | {f2(r['S_DD'], 1)} | {f2(r['mrg_pk'], 0)} | {f2(r['K2'], 0)} | {f2(r['ret_K2'], 1)} | {f2(r['stop'], 1)} | {f2(r['legs'])} | "
                 f"{f2(r['hours'], 0)} | {f2(r['cost_share'], 0)} | {f2(r['atr_med'])} / {f2(r['move_med'])} | "
                 + (f"{r['S2026']:+.0f} / {f2(r['PF2026'])} / {int(r['N2026'])} |" if r["N2026"] > 0 else "— |"))
    if a.sides:
        L += ["", "#### Стороны (узлы с обеими сторонами): USDT/год и PF по годам", "",
              "| узел | лонг USDT/год | лонг PF 22 / 23 / 24 / 25 | шорт USDT/год | шорт PF 22 / 23 / 24 / 25 | шорт N/год |", "|---|---:|---|---:|---|---:|"]
        for nd in nodes:
            t = nd["trades"]
            if t.empty or "side" not in t.columns or (t["side"] == -1).sum() == 0:
                continue
            cells = []
            for s in (1, -1):
                ts = t[t["side"] == s]
                cells.append((ts["pnl"].sum() / len(YEARS), " / ".join(f2(pf(ts[ts["year"] == y]["pnl"])) for y in YEARS), len(ts) / len(YEARS)))
            L.append(f"| {nd['label'].split(' — ')[0]} | {cells[0][0]:+.0f} | {cells[0][1]} | {cells[1][0]:+.0f} | {cells[1][1]} | {cells[1][2]:.0f} |")
    if a.pair_table:
        L += ["", "#### Пара × узел: USDT/год · мин. PF по годам · N/год · Σ по годам 2022 / 23 / 24 / 25", ""]
        prow = []
        for nd in nodes:
            t = nd["trades"]
            for p in a.pairs:
                tp = t[t["pair"] == p]
                pfy = [pf(tp[tp["year"] == y]["pnl"]) for y in YEARS]
                sy = [float(tp[tp["year"] == y]["pnl"].sum()) for y in YEARS]
                ny = [int((tp["year"] == y).sum()) for y in YEARS]
                close = tp["open"] + pd.to_timedelta(tp["dur_h"], unit="h")
                prow.append({"run": nd["run"], "node": nd["node"], "label": nd["label"], "pair": p, "usdt_y": sum(sy) / len(YEARS),
                             "PFmin": min(pfy) if len(tp) else float("nan"), "N_y": len(tp) / len(YEARS), "DD": max_dd(close, tp["pnl"]),
                             "pos_years": sum(s > 0 for s in sy), **{f"S{y}": s for y, s in zip(YEARS, sy)}, **{f"PF{y}": v for y, v in zip(YEARS, pfy)},
                             **{f"N{y}": n for y, n in zip(YEARS, ny)}})
        P = pd.DataFrame(prow)
        P.to_csv(out + "_pairs.csv", index=False)
        piv = P.pivot_table(index="pair", columns="label", values="usdt_y", sort=False)
        # USDT/год по паре: строки — узлы (короткая метка «ТФ-параметризация:носитель»), столбцы — пары (компактно для журнала)
        short = {lab: lab.split(" — ")[0] for lab in piv.columns}
        L += ["#### USDT/год по паре (строка — узел, столбец — пара)", "", "| узел | " + " | ".join(piv.index) + " | Σ/год | пар > 0 |",
              "|---|" + "---:|" * (len(piv.index) + 2)]
        for lab in piv.columns:
            col = piv[lab]
            L.append(f"| {short[lab]} | " + " | ".join(f"{v:+.0f}" for v in col.values) + f" | {col.sum():+.0f} | {int((col > 0).sum())} |")
        L += ["", "#### Пара × узел × год (Σ по годам; мин. PF; N/год; DD; лет в плюсе)", "", "| узел | пара | Σ 22 / 23 / 24 / 25 | мин. PF | N/год | DD | лет > 0 |", "|---|---|---|---:|---:|---:|---:|"]
        for _, r in P.iterrows():
            L.append(f"| {r['label'].split(' — ')[0]} | {r['pair']} | " + " / ".join(f"{r[f'S{y}']:+.0f}" for y in YEARS) +
                     f" | {f2(r['PFmin'])} | {r['N_y']:.1f} | {r['DD']:.0f} | {int(r['pos_years'])} |")
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:len(R) + 7]))
    print(f"\n→ {out}.md, {out}_nodes.csv" + (f", {out}_pairs.csv" if a.pair_table else ""))


if __name__ == "__main__":
    main()
