"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.1): проверки и сводка freqtrade-подтверждения.

    regress --a <zip> --b <zip>                  регрессия «гейт выкл = база бит-в-бит»: списки сделок (пара, сторона, время входа / выхода, ставки, объём, стейк,
                                                 profit_abs, причина, ордера) идентичны → REGRESS_OK / REGRESS_FAIL
    recon --stand <tag> --nums 1 8 9 14 12 --fmt m2_rc{num:02d} [--pairs BTC ZEC]
                                                 сверка стенд (slip 0) ↔ freqtrade по узлам (ΔN ≤ 3 %, при N < 70 — ≤ 2 сделки) → RECON_OK / RECON_FAIL
    report --stand <tag> --nums 1 … 15 --fmt m2_n{num:02d}
                                                 36 пар (части p1–p3): годы 2022–2025 (год — по закрытию), 2026, maxDD, капитал (`capital_from_bt`), стенд ↔ freqtrade
Запуск — в контейнере: bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_ftcheck.py <режим> …
Окно сравнения со стендом: вход в [2022-01-01, 2026-09-26) — конец прогона freqtrade 2026-10-01 (барьер 96 ч).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import zipfile
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mr_range"))
import capital_from_bt as cap  # noqa: E402
from gl_digest import pf  # noqa: E402

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
BT_DIR = "/home/dev/trade/backtest_results/grid"
IS_YEARS = [2022, 2023, 2024, 2025]
T0 = pd.Timestamp("2022-01-01", tz="UTC")
T1 = pd.Timestamp("2026-09-26", tz="UTC")
N_PAIRS = 36


def load_ft(paths: List[str]) -> pd.DataFrame:
    """Сделки freqtrade из одного или нескольких zip (части по парам)."""
    parts = []
    for path in paths:
        with zipfile.ZipFile(path) as zf:
            names = zf.namelist()
            main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
            stats = json.loads(zf.read(main))
        s = stats["strategy"][next(iter(stats["strategy"]))]
        parts.append(pd.DataFrame(s["trades"]))
    tr = pd.concat(parts, ignore_index=True)
    if tr.empty:
        return tr
    tr["open"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    tr["year"] = tr["close"].dt.year
    tr["side"] = np.where(tr["is_short"], -1, 1)
    tr["pb"] = tr["pair"].str.split("/").str[0]
    tr["reason"] = tr["exit_reason"].replace({"trailing_stop_loss": "stop", "stop_loss": "stop"})
    return tr


def _orders_sig(orders: List[Dict]) -> str:
    return json.dumps([(o.get("ft_order_side"), o.get("order_filled_timestamp"), o.get("safe_price"), o.get("amount"), o.get("cost"))
                       for o in orders], default=str)


def mode_regress(a: argparse.Namespace) -> None:
    cols = ["pair", "is_short", "open_timestamp", "close_timestamp", "open_rate", "close_rate", "amount", "stake_amount", "profit_abs", "exit_reason"]
    res = []
    for z in (a.a, a.b):
        t = load_ft([z])
        t = t.sort_values(["pair", "open_timestamp"]).reset_index(drop=True)
        t["orders_sig"] = [_orders_sig(o) for o in t["orders"]]
        res.append(t[cols + ["orders_sig"]])
    ta, tb = res
    same = len(ta) == len(tb) and ta.equals(tb)
    diff_rows = 0 if same else int((ta.reindex(range(max(len(ta), len(tb)))) != tb.reindex(range(max(len(ta), len(tb))))).any(axis=1).sum())
    print(f"A {os.path.basename(a.a)}: {len(ta)} сделок, Σ {ta['profit_abs'].sum():.4f}; B {os.path.basename(a.b)}: {len(tb)} сделок, Σ {tb['profit_abs'].sum():.4f}; "
          f"строк с различием {diff_rows}")
    print("REGRESS_OK" if same else "REGRESS_FAIL")


def _stand(tag: str, node: int, pairs: List[str] = None) -> pd.DataFrame:
    st = pd.read_feather(os.path.join(OUT_DIR, tag, "trades.feather"))
    st = st[st["node"] == node].copy()
    st["open"] = pd.to_datetime(st["open"], utc=True)
    if pairs:
        st = st[st["pair"].isin(pairs)]
    return st


def compare(st: pd.DataFrame, ft: pd.DataFrame) -> Dict:
    """Окно [T0, T1) по входу: N, Σ, Δ, совпадение по (пара, сторона, бар входа), совпадение причин выхода."""
    s = st[(st["open"] >= T0) & (st["open"] < T1)]
    f = ft[(ft["open"] >= T0) & (ft["open"] < T1)] if not ft.empty else ft
    ks = pd.MultiIndex.from_arrays([s["pair"], s["side"], s["open"]])
    kf = pd.MultiIndex.from_arrays([f["pb"], f["side"], f["open"]]) if not f.empty else pd.MultiIndex.from_arrays([[], [], []])
    common = ks.intersection(kf)
    rs = pd.Series(s["reason"].values, index=ks)
    rf = pd.Series(f["reason"].values, index=kf) if not f.empty else pd.Series(dtype=object)
    rsn = float((rs.loc[common].values == rf.loc[common].values).mean()) if len(common) else float("nan")
    n_s, n_f = len(s), len(f)
    sum_s, sum_f = float(s["pnl"].sum()), float(f["profit_abs"].sum()) if n_f else 0.0
    return {"N_st": n_s, "N_ft": n_f, "dN": n_f - n_s, "dN_pct": (n_f - n_s) / n_s if n_s else float("nan"),
            "S_st": sum_s, "S_ft": sum_f, "dS_pct": (sum_f - sum_s) / abs(sum_s) if sum_s else float("nan"),
            "matched": len(common), "reason_eq": rsn}


def mode_recon(a: argparse.Namespace) -> None:
    ok_all = True
    lines = ["| № | стенд N | freqtrade N | ΔN | Σ стенд | Σ freqtrade | ΔΣ | совпало | причины | ✓ |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for num in a.nums:
        st = _stand(a.stand, num - 1, a.pairs)
        z = os.path.join(BT_DIR, a.fmt.format(num=num) + "_p1.zip")
        ft = load_ft([z])
        c = compare(st, ft)
        ok = abs(c["dN"]) <= 2 if c["N_st"] < 70 else abs(c["dN_pct"]) <= 0.03
        ok_all &= ok
        lines.append(f"| {num} | {c['N_st']} | {c['N_ft']} | {c['dN']:+d} ({c['dN_pct']:+.1%}) | {c['S_st']:+.0f} | {c['S_ft']:+.0f} | {c['dS_pct']:+.1%} | "
                     f"{c['matched']} | {c['reason_eq']:.0%} | {'✓' if ok else '✗'} |")
    md = "\n".join(lines)
    os.makedirs(os.path.join(OUT_DIR, "m2"), exist_ok=True)
    open(os.path.join(OUT_DIR, "m2", f"recon_{a.stand}.md"), "w").write(md)
    print(md)
    print("RECON_OK" if ok_all else "RECON_FAIL")


def _dd(t: pd.DataFrame, tcol: str, pcol: str) -> float:
    if t.empty:
        return 0.0
    d = t.groupby(t[tcol].dt.floor("D"))[pcol].sum().sort_index().cumsum()
    return float((d.cummax().clip(lower=0) - d).max())


def mode_report(a: argparse.Namespace) -> None:
    rows = []
    nodes = {r["num"]: r for r in json.load(open(os.path.join(OUT_DIR, "m2", "m2_ft_nodes.json")))}
    for num in a.nums:
        zips = [os.path.join(BT_DIR, a.fmt.format(num=num) + f"_p{k}.zip") for k in (1, 2, 3)]
        if not all(os.path.exists(z) for z in zips):
            print(f"№ {num}: нет всех частей {zips}")
            continue
        ft = load_ft(zips)
        st = _stand(a.stand, num - 1)
        r: Dict = {"num": num, "node": nodes[num]["tag"], "words": nodes[num]["words"]}
        fi = ft[ft["year"].isin(IS_YEARS)]
        pfs = []
        for y in IS_YEARS:
            ty = fi[fi["year"] == y]
            r[f"N{y}"], r[f"S{y}"], r[f"PF{y}"] = len(ty), round(float(ty["profit_abs"].sum()), 0), round(pf(ty["profit_abs"]), 2)
            pfs.append(r[f"PF{y}"])
        r["PFmin"], r["PFmean"] = min(pfs), round(float(np.mean(pfs)), 2)
        r["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
        r["N_yr"] = round(len(fi) / len(IS_YEARS), 0)
        r["S_IS"] = round(float(fi["profit_abs"].sum()), 0)
        r["usd_yr"] = round(r["S_IS"] / len(IS_YEARS), 0)
        r["DD_IS"] = round(_dd(fi, "close", "profit_abs"), 0)
        t26 = ft[ft["year"] == 2026]
        r["N2026"], r["S2026"], r["PF2026"] = len(t26), round(float(t26["profit_abs"].sum()), 0), round(pf(t26["profit_abs"]), 2) if len(t26) else float("nan")
        trc, wallet, meta = cap.load_zip("+".join(zips))
        cnt, mrg = cap.concurrency(trc, 100.0)
        dd_w, dd_days = cap.max_dd(wallet)
        r["DD_wallet"], r["under_days"] = round(dd_w, 0), dd_days
        r["pos_max"], r["pos_p95"], r["margin_max"] = int(cnt.max()), round(float(np.percentile(cnt.values, 95)), 0), round(float(mrg.max()), 0)
        # формулы capital_from_bt (стейк × позиций) рассчитаны на одну ногу — у решётки до 4 ног на позицию → капитал Grid = пик маржи (Σ стейка открытых сделок
        # с докупками, как стенд / сводка пользователя) + 2 × maxDD IS; справочно — то же с maxDD кошелька (вся история, mark-to-market) и формула capital_from_bt
        r["K_cfb_suf"] = round(100.0 * r["pos_max"] + 2.0 * dd_w, 0)
        r["K_suf"] = round(r["margin_max"] + 2.0 * r["DD_IS"], 0)
        r["K_wallet"] = round(r["margin_max"] + 2.0 * dd_w, 0)
        r["roc_suf"] = round(100.0 * r["usd_yr"] / r["K_suf"], 1) if r["K_suf"] > 0 else float("nan")
        r["roc_wallet"] = round(100.0 * r["usd_yr"] / r["K_wallet"], 1) if r["K_wallet"] > 0 else float("nan")
        c = compare(st, ft)
        r.update({k: (round(v, 4) if isinstance(v, float) else v) for k, v in c.items()})
        sti = st[st["year"].isin(IS_YEARS)]
        r["S_IS_st"], r["N_IS_st"] = round(float(sti["pnl"].sum()), 0), len(sti)
        r["confirmed"] = bool(abs(c["dN_pct"]) <= 0.03 and abs(c["dS_pct"]) <= 0.05)
        rows.append(r)
    df = pd.DataFrame(rows)
    os.makedirs(os.path.join(OUT_DIR, "m2"), exist_ok=True)
    df.to_csv(os.path.join(OUT_DIR, "m2", "ft_report.csv"), index=False)
    lines = ["| № | узел | N/год | PF 22 / 23 / 24 / 25 | PF мин / ср | гейт M | Σ IS | USDT/год | maxDD IS (сделки) | maxDD кошелька | пик позиций / маржи | "
             "K = маржа + 2·DD IS | доход %/год | 2026 Σ (N, PF) | стенд N / Σ | ΔN / ΔΣ | совпало | ✓ |",
             "|---|---|---:|---|---|---|---:|---:|---:|---:|---|---:|---:|---|---|---|---:|---|"]
    for _, r in df.iterrows():
        lines.append(f"| {r['num']} | {r['words']} | {r['N_yr']:.0f} | {r['PF2022']:.2f} / {r['PF2023']:.2f} / {r['PF2024']:.2f} / {r['PF2025']:.2f} | "
                     f"{r['PFmin']:.2f} / {r['PFmean']:.2f} | {'✓' if r['gateM'] else '✗'} | {r['S_IS']:+.0f} | {r['usd_yr']:+.0f} | {r['DD_IS']:.0f} | {r['DD_wallet']:.0f} | "
                     f"{r['pos_max']} / {r['margin_max']:.0f} | {r['K_suf']:.0f} | {r['roc_suf']:.1f} | {r['S2026']:+.0f} ({r['N2026']}, {r['PF2026']:.2f}) | {r['N_st']} / {r['S_st']:+.0f} | "
                     f"{r['dN_pct']:+.1%} / {r['dS_pct']:+.1%} | {r['matched']} | {'✓' if r['confirmed'] else '✗'} |")
    md = "\n".join(lines)
    open(os.path.join(OUT_DIR, "m2", "ft_report.md"), "w").write(md)
    print(md)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["regress", "recon", "report"])
    ap.add_argument("--a")
    ap.add_argument("--b")
    ap.add_argument("--stand", default="m2_s0")
    ap.add_argument("--nums", nargs="*", type=int, default=list(range(1, 16)))
    ap.add_argument("--fmt", default="m2_n{num:02d}")
    ap.add_argument("--pairs", nargs="*", default=None)
    a = ap.parse_args()
    {"regress": mode_regress, "recon": mode_recon, "report": mode_report}[a.mode](a)


if __name__ == "__main__":
    main()
