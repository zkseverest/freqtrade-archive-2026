"""
Grid-Range m4 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §12.5): таблица пользователя «плечо от волатильности × меньше ног» (как `out/m3/lev_table.md` + Σ / DD,
распределение назначенного плеча, нарушения приёмки A0).

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_table.py --nums 1 6 9 [--out m4_table]

Источники: единые прогоны m4 `backtest_results/grid/m4_n<№>_<ноги>_<плечо>.zip` (ноги: база — без метки, B1 / B2 / B3; плечо: A1 / A2 — от ATR с потолком 10 / 15,
A3 — фикс = медиана A1, A4s42 / A4s44 — плацебо, F5 / F10 — фикс), лог движка `runs_bt/<тег>.txt` (LEV — назначения, LIQX — каждое исполнение);
опорные строки m3 (полная решётка, фикс 3 / 5 / 10): `out/m3/merge_map.json`, `out/m3/merge_map_lev.json`.
Доход — USDT/год ÷ K2, K2 = пик маржи (по ордерам) + 2 × просадка IS. Гейт M — PF ≥ 1.2 каждый год IS и ≥ 1.5 в 3 из 4.
Нарушение A0 — исполнение, после которого расстояние от средней до ликвидации < расстояния до стопа + резерв (1 % цены). Стоп за ликвидацией — стоп исполнен дальше цены
ликвидации последнего исполнения сделки (свеча прошла обе цены; freqtrade проверяет стоп первым).
Выход: out/m4/<out>.md / .csv; вердикты A и B по узлам (правила §12.2 / §12.3) — в конце .md.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import IS_YEARS, T_IS0, T_IS1, daily, load_ft, max_dd, peaks, pf  # noqa: E402
from gl_m2_nodes import TOP15  # noqa: E402
from gl_nodes import CARRIER_NODES  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
BT = "/home/dev/trade/backtest_results/grid"
BT_LOG = "/home/dev/trade/runs_bt"
D0, D1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-10-01", tz="UTC")
RES = 0.01
LEGS = {"B1": (2, 0.75), "B2": (1, 0.75), "B3": (2, 1.125)}            # база 3 × 0.75
LEGS_K3 = {"B1": (1, 1.25), "B3": (1, 2.5)}                             # база К3 2 × 1.25
LEV_ORDER = ["F3", "F5", "F10", "A3", "A1", "A2", "A4s42", "A4s44"]
LEV_WORDS = {"F3": "фикс 3", "F5": "фикс 5", "F10": "фикс 10", "A1": "от ATR ≤ 10", "A2": "от ATR ≤ 15", "A3": "фикс = медиана A1",
             "A4s42": "плацебо A1 сид 42", "A4s44": "плацебо A1 сид 44"}


def log_lines(tag: str, kind: str) -> List[List[str]]:
    f = os.path.join(BT_LOG, f"{tag}.txt")
    if not os.path.exists(f):
        return []
    out = []
    for line in open(f, errors="ignore"):
        k = line.find(kind + "|")
        if k >= 0:
            out.append(line[k:].strip().split("|"))
    return out


def gate_m(pfs: List[float]) -> bool:
    return all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3


def legs_label(num: int, legs: str) -> str:
    base = CARRIER_NODES[next(t for t in TOP15 if t[0] == num)[1]]
    if legs == "G":
        return f"{int(base['max_adds'])} × {float(base['step']):g}"
    k3 = int(base["max_adds"]) == 2 and abs(float(base["step"]) - 1.25) < 1e-9
    ma, st = (LEGS_K3 if k3 else LEGS)[legs]
    return f"{ma} × {st:g}"


def row(num: int, legs: str, lev: str, zp: str, tag: str, m4: bool) -> Dict:
    tr, _ = load_ft(zp)
    t = next(x for x in TOP15 if x[0] == num)
    sides = {"both": "обе", "long": "лонг", "short": "шорт"}[CARRIER_NODES[t[1]].get("sides", "both")]
    didx = pd.date_range(D0, D1 - pd.Timedelta(days=1), freq="D", tz="UTC")
    d = daily(tr, didx)
    ti = tr[tr["year"].isin(IS_YEARS)]
    dd, _, t_lo = max_dd(d[d.index < T_IS1])
    mpk, ppk = peaks(tr, T_IS0, T_IS1)
    pfs = [pf(ti.loc[ti["year"] == y, "profit_abs"]) for y in IS_YEARS]
    s_is = float(ti["profit_abs"].sum())
    usd = s_is / len(IS_YEARS)
    K = mpk + 2.0 * dd
    liq = tr[tr["exit_reason"] == "liquidation"]
    t26 = tr[tr["year"] == 2026]
    lv = tr["leverage"].astype(float)
    r: Dict = {"num": num, "words": f"{t[3]} [{t[1]} · {t[2]}]", "sides": sides, "legs": legs, "legs_lbl": legs_label(num, legs), "lev": lev,
               "tag": tag, "zip": zp, "N_yr": len(ti) / len(IS_YEARS), **{f"PF{y}": p for y, p in zip(IS_YEARS, pfs)}, "PFmin": min(pfs),
               "PFmean": float(np.mean(pfs)), "S_IS": s_is, "usd_yr": usd, "DD": dd, "DD_lo": str(t_lo.date()) if t_lo is not None else "", "mrg_pk": mpk,
               "pos_pk": ppk, "K": K, "roc": 100.0 * usd / K if K > 0 else float("nan"), "S_DD": s_is / dd if dd > 0 else float("inf"),
               "S2026": float(t26["profit_abs"].sum()), "N2026": len(t26), "PF2026": pf(t26["profit_abs"]), "liq_N": len(liq), "liq_S": float(liq["profit_abs"].sum()),
               "gateM": gate_m(pfs), "lev_med": float(lv.median()), "lev_p10": float(lv.quantile(0.1)), "lev_p90": float(lv.quantile(0.9)),
               "lev_mean": float(lv.mean()), "lev_hist": {(str(int(k)) if float(k).is_integer() else str(k)): int(v) for k, v in lv.value_counts().sort_index().items()}}
    cap = 10 if lev in ("A1", "A4s42", "A4s44") else (15 if lev == "A2" else None)
    r["lev_cap_share"] = float((lv >= cap).mean()) if cap else float("nan")
    r["lev_floor_share"] = float((lv <= 3).mean()) if lev.startswith("A") and lev != "A3" else float("nan")
    # лог движка (только прогоны m4): назначения и каждое исполнение
    r.update({"A0_viol": None, "A0_viol1": None, "liqx_N": None, "orders_N": None, "stop_beyond_N": None, "stop_beyond_S": None, "flags": ""})
    r.update({"atr_pct_med": float("nan"), "stop_pct_med": float("nan"), "floor": []})
    if m4:
        lev_l = log_lines(tag, "LEV")
        fl = pd.Series([p[10] for p in lev_l]).value_counts().to_dict() if lev_l else {}
        fb = sum(1 for p in lev_l if len(p) > 11 and p[11] == "1")
        r["flags"] = ", ".join(f"{k} {v}" for k, v in fl.items() if k != "ok") + (f", запасная формула {fb}" if fb else "")
        if lev_l:
            g = pd.DataFrame([{"pair": p[1], "time": p[2], "a": float(p[5]), "p0": float(p[6]), "s": float(p[7]), "flag": p[10]} for p in lev_l])
            g = g.drop_duplicates(["pair", "time"], keep="last")
            j = tr.assign(time=[t.isoformat() for t in tr["open"]]).merge(g, on=["pair", "time"], how="inner")
            r["atr_pct_med"] = float((100.0 * j["a"] / j["p0"]).median()) if len(j) else float("nan")
            r["stop_pct_med"] = float(100.0 * j["s"].median()) if len(j) else float("nan")
            r["floor"] = [{"pair": x.pair, "open": x.time, "side": "шорт" if x.is_short else "лонг", "stop_pct": 100.0 * x.s, "exit": x.exit_reason,
                           "pnl": float(x.profit_abs)} for x in j[j["flag"] == "floor"].itertuples(index=False)]
            r["floor_share"] = len(r["floor"]) / max(1, len(tr))
        lx = log_lines(tag, "LIQX")
        if lx:
            x = pd.DataFrame([{"pair": p[1], "open": p[2], "legs": int(p[4]), "n_ord": int(p[5]), "liq": float(p[8]), "stop": float(p[9]), "d_liq": float(p[10]),
                               "d_stop": float(p[11]), "time": p[12]} for p in lx])
            v = x["d_liq"] < x["d_stop"] + RES - 2e-6
            r["A0_viol"], r["A0_viol1"] = int(v.sum()), int((v & (x["legs"] == 1)).sum())
            r["liqx_N"] = len(x)
            r["orders_N"] = int(sum(len([o for o in (os_ or []) if o.get("order_filled_timestamp")]) for os_ in tr["orders"])) - int(len(tr))
            last = x.sort_values("n_ord").drop_duplicates(["pair", "open"], keep="last")
            lp = dict(zip(zip(last["pair"], last["open"]), last["liq"]))
            st = tr[tr["exit_reason"].isin(("stop_loss", "trailing_stop_loss"))].copy()
            st["liq_px"] = [lp.get((p, o.isoformat()), np.nan) for p, o in zip(st["pair"], st["open"])]
            st = st[st["liq_px"].notna()]
            b = st[np.where(st["is_short"], st["close_rate"] > st["liq_px"], st["close_rate"] < st["liq_px"])]
            r["stop_beyond_N"], r["stop_beyond_S"] = len(b), float(b["profit_abs"].sum())
    if not m4:
        TR_CACHE[tag] = {(p, o.isoformat()): (e, float(v)) for p, o, e, v in zip(tr["pair"], tr["open"], tr["exit_reason"], tr["profit_abs"])}
    return r


TR_CACHE: Dict[str, Dict] = {}                                          # опорные строки m3: (пара, вход) → (причина выхода, P&L)


def fmt(x: Optional[float], nd: int = 2) -> str:
    if x is None:
        return "—"
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def collect(nums: List[int]) -> List[Dict]:
    m3 = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map.json")))}
    ml = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map_lev.json")))}
    pub = {}
    pp = os.path.join(OUT, "m4", "publish_map.json")
    if os.path.exists(pp):
        pub = {r["tag"]: r.get("filename", "") for r in json.load(open(pp))}
    rows: List[Dict] = []
    for n in nums:
        for L, tag, src in ((3, f"m3_n{n:02d}", m3), (5, f"m3_l05_n{n:02d}", ml), (10, f"m3_l10_n{n:02d}", ml)):
            if tag in src and src[tag].get("ok"):
                rows.append(row(n, "G", f"F{L}", src[tag]["zip"], tag, False))
                rows[-1]["filename"] = os.path.basename(src[tag]["zip"])[:-4]
        for zp in sorted(glob.glob(os.path.join(BT, f"m4_n{n:02d}_*.zip"))):
            tag = os.path.basename(zp)[:-4]
            m = re.match(rf"m4_n{n:02d}_(?:(B\d)_)?(A1|A2|A3|A4s42|A4s44|F5|F10)$", tag)
            if not m:
                continue
            rows.append(row(n, m.group(1) or "G", m.group(2), zp, tag, True))
            rows[-1]["filename"] = pub.get(tag, "(не опубликован)")
        # A2 не считался (runs/m4_a2.sh): потолок 15 ничего не меняет — строка A1 с пометкой
        for mk in sorted(glob.glob(os.path.join(BT_LOG, f"m4_n{n:02d}_*A2.same"))):
            tag = os.path.basename(mk)[:-5]
            twin = next((r for r in rows if r["tag"] == tag[:-2] + "A1"), None)
            if twin is not None and not any(r["tag"] == tag for r in rows):
                c = dict(twin)
                c.update({"lev": "A2", "tag": tag, "same_as_A1": True, "filename": f"= {twin['filename']} (A1)"})
                rows.append(c)
        for r in rows:
            if r["num"] == n and r["lev"] == "A3":
                med = json.load(open(os.path.join(OUT, "m4", "lev_assign.json"))).get(str(n), {}).get("median")
                r["a3_L"] = med
        print(f"№ {n}: строк {sum(1 for r in rows if r['num'] == n)}", flush=True)
    return rows


def lev_cell(r: Dict) -> str:
    if r["lev"].startswith("F"):
        return r["lev"][1:]
    if r["lev"] == "A3":
        return f"{fmt(r.get('a3_L'), 1)} (медиана A1)"
    if r.get("same_as_A1"):
        return "от ATR ≤ 15 = A1 (выше 10× не проходит ни одна сделка; не считался)"
    s = f"{LEV_WORDS[r['lev']]}: {fmt(r['lev_med'], 0)} / {fmt(r['lev_p10'], 0)}–{fmt(r['lev_p90'], 0)}"
    if r["lev_cap_share"] == r["lev_cap_share"]:
        s += f" / потолок {100 * r['lev_cap_share']:.0f} %"
    if r["lev_floor_share"] == r["lev_floor_share"]:
        s += f", 3× {100 * r['lev_floor_share']:.0f} %"
    return s


def decompose(n: int, rows: List[Dict]) -> List[str]:
    """Почему A1 ниже A3 / A4 (feedback_worse_than_random_is_defect): сделки A1 по третям стопа (s из LEV) — плечо, Σ, Σ на 1×; те же сделки в A3 и A4."""
    by = {r["lev"]: r for r in rows if r["num"] == n and r["legs"] == "G"}
    if not all(k in by for k in ("A1", "A3", "A4s42", "A4s44")):
        return []
    lev_l = log_lines(by["A1"]["tag"], "LEV")
    g = pd.DataFrame([{"pair": p[1], "time": p[2], "s": float(p[7])} for p in lev_l]).drop_duplicates(["pair", "time"], keep="last")
    t1, _ = load_ft(by["A1"]["zip"])
    t1["time"] = [t.isoformat() for t in t1["open"]]
    t1 = t1.merge(g, on=["pair", "time"], how="inner")
    t1["q"] = pd.qcut(t1["s"], 3, labels=["узкий", "средний", "широкий"])
    other = {}
    for k in ("A3", "A4s42", "A4s44"):
        tk, _ = load_ft(by[k]["zip"])
        tk["time"] = [t.isoformat() for t in tk["open"]]
        other[k] = tk.set_index(["pair", "time"])
    out = []
    for q, d in t1.groupby("q", observed=True):
        idx = list(zip(d["pair"], d["time"]))
        cells = []
        liq = []
        for k in ("A3", "A4s42", "A4s44"):
            sub = other[k].reindex(idx)
            cells.append(f"{sub['profit_abs'].sum():+.0f}")
            liq.append(str(int((sub["exit_reason"] == "liquidation").sum())))
        out.append(f"| {n} | {q} | {100 * d['s'].median():.1f} | {len(d)} | {d['leverage'].mean():.1f} | {d['profit_abs'].sum():+.0f} | "
                   f"{(d['profit_abs'] / d['leverage']).sum():+.0f} | {' | '.join(cells)} | {' / '.join(liq)} |")
    return out


def verdicts(rows: List[Dict]) -> List[str]:
    """Правила §12.2 / §12.3 (пре-регистрация) по узлам."""
    L: List[str] = []
    by = {(r["num"], r["legs"], r["lev"]): r for r in rows}
    for n in sorted({r["num"] for r in rows}):
        ref5 = by.get((n, "G", "F5"))
        out = [f"**№ {n}**"]
        for a in ("A1", "A2"):
            r = by.get((n, "G", a))
            if r is None or ref5 is None:
                continue
            ok = r["roc"] > ref5["roc"] and r["S_DD"] >= ref5["S_DD"] and r["gateM"] and r["liq_N"] == 0
            out.append(f"{a} против фикс 5: доход {r['roc']:.1f} против {ref5['roc']:.1f} %, Σ / DD {r['S_DD']:.1f} против {ref5['S_DD']:.1f}, гейт M "
                       f"{'✓' if r['gateM'] else '✗'}, ликвидаций {r['liq_N']} → {'A лучше опорных ✓' if ok else 'не лучше ✗'}")
        a1, a3 = by.get((n, "G", "A1")), by.get((n, "G", "A3"))
        a4 = [by.get((n, "G", s)) for s in ("A4s42", "A4s44")]
        if a1 and a3 and all(a4):
            ok = all(a1["roc"] > x["roc"] and a1["S_DD"] > x["S_DD"] for x in [a3, *a4])
            out.append(f"связь с волатильностью: A1 {a1['roc']:.1f} % / {a1['S_DD']:.1f}; A3 {a3['roc']:.1f} % / {a3['S_DD']:.1f}; A4 сиды {a4[0]['roc']:.1f} % / "
                       f"{a4[0]['S_DD']:.1f} и {a4[1]['roc']:.1f} % / {a4[1]['S_DD']:.1f} → {'платит ✓' if ok else 'работает уровень плеча, не связь с ATR'}")
        for b in ("B1", "B2", "B3"):
            for lv in ("F5", "F10", "A1", "A2"):
                r, ref = by.get((n, b, lv)), by.get((n, "G", lv))
                if r is None or ref is None:
                    continue
                ok = r["roc"] > ref["roc"] and r["S_DD"] >= ref["S_DD"] and r["gateM"] and r["liq_N"] <= ref["liq_N"]
                out.append(f"{b} ({r['legs_lbl']}) × {lv}: доход {r['roc']:.1f} против {ref['roc']:.1f} %, Σ / DD {r['S_DD']:.1f} против {ref['S_DD']:.1f}, гейт M "
                           f"{'✓' if r['gateM'] else '✗'}, ликвидаций {r['liq_N']} (опора {ref['liq_N']}), пик маржи {r['mrg_pk']:.0f} (опора {ref['mrg_pk']:.0f}) → "
                           f"{'B лучше ✓' if ok else '✗'}")
        L.append("\n- ".join(out))
    return L


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nums", nargs="+", type=int, default=[1, 6, 9])
    ap.add_argument("--out", default="m4_table")
    a = ap.parse_args()
    os.makedirs(os.path.join(OUT, "m4"), exist_ok=True)
    rows = collect(a.nums)
    df = pd.DataFrame(rows)
    df.drop(columns=["lev_hist"]).to_csv(os.path.join(OUT, "m4", f"{a.out}.csv"), index=False)
    json.dump({r["tag"]: r["lev_hist"] for r in rows}, open(os.path.join(OUT, "m4", f"{a.out}_lev_hist.json"), "w"), ensure_ascii=False, indent=0)
    L = ["# Grid m4 §12.5 — плечо от волатильности сделки × меньше ног (freqtrade, 36 пар одним ботом; isolated, стейк 100 на ногу = маржа; IS 2022–2025, 2026 — январь–сентябрь)", "",
         "Доход — USDT/год ÷ K2, K2 = пик маржи (по ордерам) + 2 × просадка IS. Плечо: фикс L | от ATR: медиана / p10–p90 / доля на потолке, доля 3×. Нарушений A0 — исполнения, "
         "после которых расстояние от средней до ликвидации < расстояния до стопа + 1 % (в скобках — на первом входе). Стоп за ликвидацией — стоп исполнен дальше цены ликвидации. "
         "Опорные строки фикс 3 / 5 / 10 полной решётки — единые результаты m3 (лога LIQX нет: «—»). Внутри узла — по доходу на K2.", "",
         "| № | узел | стороны | ног | плечо | сд./год | PF 22 / 23 / 24 / 25 | PF мин / ср | Σ 22–25 | USDT/год | просадка | пик маржи | K2 | доход %/год | Σ / DD | "
         "2026 Σ (N, PF) | ликвидаций N / Σ | стоп за ликвидацией N / Σ | нарушений A0 | гейт M | Filename FreqUI |",
         "|---|---|---|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|"]
    for n in a.nums:
        for r in sorted([r for r in rows if r["num"] == n], key=lambda r: -r["roc"]):
            sb = f"{r['stop_beyond_N']} / {r['stop_beyond_S']:+.0f}" if r["stop_beyond_N"] is not None else "—"
            av = f"{r['A0_viol']} ({r['A0_viol1']})" if r["A0_viol"] is not None else "—"
            L.append(f"| {n} | {r['words']} | {r['sides']} | {r['legs_lbl']}{'' if r['legs'] == 'G' else ' ' + r['legs']} | {lev_cell(r)} | {r['N_yr']:.0f} | "
                     f"{' / '.join(fmt(r[f'PF{y}']) for y in IS_YEARS)} | {fmt(r['PFmin'])} / {fmt(r['PFmean'])} | {r['S_IS']:+.0f} | {r['usd_yr']:+.0f} | {r['DD']:.0f} | "
                     f"{r['mrg_pk']:.0f} | {r['K']:.0f} | {fmt(r['roc'], 1)} | {fmt(r['S_DD'], 1)} | {r['S2026']:+.0f} ({r['N2026']}, {fmt(r['PF2026'])}) | "
                     f"{r['liq_N']} / {r['liq_S']:+.0f} | {sb} | {av} | {'✓' if r['gateM'] else '✗'} | {r['filename']} |")
    L += ["", "## Распределение назначенного плеча (сделки; плечо: число сделок)", ""]
    for r in rows:
        if r["lev"] in ("A1", "A2", "A4s42", "A4s44"):
            L.append(f"- № {r['num']} {r['legs_lbl']} {LEV_WORDS[r['lev']]}: {r['lev_hist']}; среднее {r['lev_mean']:.2f}; floor {len(r['floor'])} "
                     f"({100 * r.get('floor_share', 0.0):.1f} %); медиана ATR % входа {fmt(r['atr_pct_med'])}, стопа % цены {fmt(r['stop_pct_med'])}"
                     + (f"; флаги LEV: {r['flags']}" if r["flags"] else "") + f"; исполнений LIQX {r['liqx_N']} / исполненных ордеров без закрывающего {r['orders_N']}")
    L += ["", "## Floor-сделки (правило не нашло L в [3, cap] — стоп дальше ликвидации даже при 3×; назначено 3×) и те же сделки при фикс 3 / 5 / 10 (m3)", "",
          "| № | ноги / плечо | пара | сторона | вход UTC | стоп, % цены | исход (m4) | фикс 3 | фикс 5 | фикс 10 |", "|---|---|---|---|---|---:|---|---|---|---|"]
    for r in rows:
        for f in r["floor"]:
            refs = []
            for t in (f"m3_n{r['num']:02d}", f"m3_l05_n{r['num']:02d}", f"m3_l10_n{r['num']:02d}"):
                h = TR_CACHE.get(t, {}).get((f["pair"], f["open"]))
                refs.append(f"{h[0]} {h[1]:+.1f}" if h else "нет сделки")
            L.append(f"| {r['num']} | {r['legs_lbl']} / {r['lev']} | {f['pair'].split('/')[0]} | {f['side']} | {f['open'][:16].replace('T', ' ')} | {f['stop_pct']:.1f} | "
                     f"{f['exit']} {f['pnl']:+.1f} | {' | '.join(refs)} |")
    L += ["", "## Разложение A1 против A3 / A4 по третям стопа первого входа (% цены; сделки A1, те же (пара, вход) в A3 / A4; P&L 2022–2026)", "",
          "| № | треть стопа | стоп, % (медиана) | сделок | плечо A1 (ср.) | Σ A1 | Σ A1 на 1× (P&L ÷ плечо) | Σ A3 | Σ A4 s42 | Σ A4 s44 | ликвидаций A3 / A4 s42 / A4 s44 |",
          "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for n in a.nums:
        L += decompose(n, rows)
    L += ["", "## Вердикты по правилам §12.2 / §12.3", ""] + [f"- {v}" for v in verdicts(rows)]
    md = "\n".join(L)
    open(os.path.join(OUT, "m4", f"{a.out}.md"), "w").write(md + "\n")
    # метки FreqUI (бриф §12.5): «Grid m4 №k ноги X плечо Y единый · <узел словами>» — только прогоны m4
    pl = {"F5": "фикс 5", "F10": "фикс 10", "A1": "ATR≤10", "A2": "ATR≤15", "A4s42": "плацебо ATR≤10 s42", "A4s44": "плацебо ATR≤10 s44"}
    with open(os.path.join(OUT, "m4", f"{a.out}_publish.tsv"), "w") as fh:
        for r in rows:
            if r["tag"].startswith("m4_") and not r.get("same_as_A1"):
                lv = f"фикс {fmt(r.get('a3_L'), 0)} (медиана A1)" if r["lev"] == "A3" else pl[r["lev"]]
                words = next(t[3] for t in TOP15 if t[0] == r["num"])
                fh.write(f"{r['tag']}\tGrid m4 №{r['num']} ноги {r['legs_lbl'].replace(' ', '')} плечо {lv} единый · {words}\n")
    print(md)
    print("M4_TABLE_OK")


if __name__ == "__main__":
    main()
