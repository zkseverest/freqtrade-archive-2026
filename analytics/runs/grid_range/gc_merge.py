"""
Копия `gc_` (26.10.2026, фабрика Grid_1h4h_P5, блоки G / K4) от `gs_merge.py`: каталоги backtest_results/grid_1h4h_p5 → …/grid_1h4h_p5/merged, карта — out/c_ft/;
логика без изменений.
Копия `gs_` (26.10.2026, фабрика Grid_1h4h_P4, блок R) от `gv_merge.py` (не трогать): каталоги backtest_results/grid_1h4h_p4 → …/grid_1h4h_p4/merged, карта — out/s_9/;
логика без изменений.

Копия `gv_` (23.10.2026, фабрика Grid_1h4h_P3, блок F) от `gp_merge.py` (не трогать): каталоги backtest_results/grid_1h4h_p3 → …/grid_1h4h_p3/merged,
карта — out/v_F/merge_map.json; логика без изменений (части по парам или по времени — сделки частей вместе).

Копия `gh_` (16.10.2026, фабрика Grid_1h4h_P1, бриф `Grid_1h4h_Pairs26_2026-10.md` §2.4) от `gl_m3_merge.py` (оригинал линии 2H не трогать): каталоги
backtest_results/grid_1h4h (части) → backtest_results/grid_1h4h/merged (итог), карта — out/h_5/merge_map.json; свечи market_change — ТФ стратегии части
(timeframe из её конфига: 1h / 4h), а не 2h. Остальная логика — без изменений.
    bash runs/grid_1h4h/run_py.sh analytics/runs/grid_range/gh_merge.py --batch analytics/runs/grid_range/out/h_5/merge_spec.json
    bash runs/grid_1h4h/run_py.sh analytics/runs/grid_range/gh_merge.py --compare <zip единый> <zip слияния>

Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.1(а)): слияние частей прогона freqtrade (по 12 пар) в ОДИН валидный результат —
функциями самого freqtrade 2026.8 (`generate_backtest_stats` → `store_backtest_results`), как будто это одиночный прогон базового конфига на 36 пар
(`max_open_trades` 36, `dry_run_wallet` 30 000: части независимы — лимитов кошелька не было, порог по портфелю общий).

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_merge.py --batch analytics/runs/grid_range/out/m3/merge_spec.json
    spec: [{"tag": "m3_n01", "parts": ["m2_n01_p1.zip", "m2_n01_p2.zip", "m2_n01_p3.zip"], "notes": "…"}, …] (zip — в backtest_results/grid)

Состав результата: сделки трёх частей (кадр как `trade_list_to_dataframe`), статистика по парам / тегам / причинам / дням / периодам, кошелёк = 30 000 + Σ (кошелёк части − 30 000)
(ffill по общей сетке дат), market_change — `combined_dataframes_with_rel_mean` по свечам 2h всех 36 пар, сигналы / rejected / exited — объединение словарей пар, файл стратегии — из части 1.
Приёмка: N, Σ profit_abs, Σ и N по парам и по exit_reason, дневной P&L по дню закрытия — равны суммам частей (|Δ| ≤ 1e-6); итоговый zip читается `load_backtest_stats` /
`load_backtest_data`. Выход: backtest_results/m3/<backtest-result-…>.zip + .meta.json, `out/m3/merge_map.json` (тег → Filename, проверки) → MERGE_OK / MERGE_FAIL.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

import joblib
import numpy as np
import pandas as pd

from freqtrade.data.btanalysis import load_backtest_data, load_backtest_stats
from freqtrade.data.metrics import combined_dataframes_with_rel_mean
from freqtrade.enums import RunMode
from freqtrade.optimize.optimize_reports import generate_backtest_stats, store_backtest_results

BT_DIR = "/home/dev/trade/backtest_results/grid_1h4h_p5"                 # gc_: часть 5 (фабрика Grid_1h4h_P5, блоки G / K4)
OUT_ZIP = "/home/dev/trade/backtest_results/grid_1h4h_p5/merged"
OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out/c_ft"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
WALLET = 30000.0
STRAT_KEYS = ("stoploss", "minimal_roi", "use_exit_signal", "exit_profit_only", "exit_profit_offset", "ignore_roi_if_entry_signal", "trailing_stop",
              "trailing_stop_positive", "trailing_stop_positive_offset", "trailing_only_offset_is_reached", "use_custom_stoploss", "timeframe_detail", "timerange")


def read_part(path: str) -> Dict[str, Any]:
    """Часть: статистика стратегии, конфиг, кошелёк, сигналы, файл стратегии."""
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and n.startswith("backtest-result-")
                    and n.count("_") == 1)
        stem = main[:-5]
        stats = json.loads(zf.read(main))
        strat = next(iter(stats["strategy"]))
        cfg = json.loads(zf.read(f"{stem}_config.json"))
        wal = pd.read_feather(io.BytesIO(zf.read(f"{stem}_{strat}_wallet.feather"))) if f"{stem}_{strat}_wallet.feather" in names else None
        ana = {k: joblib.load(io.BytesIO(zf.read(f"{stem}_{k}.pkl"))) for k in ("signals", "rejected", "exited") if f"{stem}_{k}.pkl" in names}
        py = zf.read(f"{stem}_{strat}.py") if f"{stem}_{strat}.py" in names else None
    return {"path": path, "stem": stem, "strat": strat, "s": stats["strategy"][strat], "cfg": cfg, "wallet": wal, "ana": ana, "py": py}


def trades_frame(s: Dict) -> pd.DataFrame:
    """Сделки части → кадр как `trade_list_to_dataframe` бэктестера."""
    df = pd.DataFrame(s["trades"])
    if len(df):
        df["close_date"] = pd.to_datetime(df["close_date"], utc=True)
        df["open_date"] = pd.to_datetime(df["open_date"], utc=True)
        df["close_rate"] = df["close_rate"].astype("float64")
    return df


def pair_data(pairs: List[str], t0: datetime, t1: datetime, tf: str = "2h") -> Dict[str, pd.DataFrame]:
    """Свечи ТФ стратегии (date, close) пар окна — для market_change (gh_: ТФ — параметр, у оригинала 2h)."""
    out = {}
    for p in pairs:
        f = os.path.join(DATA, p.replace("/", "_").replace(":", "_") + f"-{tf}-futures.feather")
        if not os.path.exists(f):
            print(f"  ⚠️ нет данных {f}")
            continue
        d = pd.read_feather(f, columns=["date", "close"])
        d["date"] = pd.to_datetime(d["date"], utc=True)
        out[p] = d[(d["date"] >= t0) & (d["date"] <= t1)].reset_index(drop=True)
    return out


def merge_wallet(parts: List[Dict], strat: str) -> pd.DataFrame | None:
    """Кошелёк объединения: 30 000 + Σ (баланс части − старт части) по общей сетке дат (ffill)."""
    ws = [p["wallet"] for p in parts if p["wallet"] is not None]
    if len(ws) != len(parts):
        return None
    grid = sorted(set().union(*[set(w["date"]) for w in ws]))
    tot = pd.Series(WALLET, index=pd.DatetimeIndex(grid))
    for w in ws:
        b = w.groupby("date")["total_quote"].sum()
        tot = tot + (b.reindex(tot.index).ffill().fillna(b.iloc[0]) - float(b.iloc[0]))
    return pd.DataFrame({"date": tot.index, "currency": "USDT", "rate": 1, "balance": tot.values, "total_quote": tot.values})


def daily_sum(df: pd.DataFrame) -> pd.Series:
    return df.groupby(df["close_date"].dt.floor("D"))["profit_abs"].sum() if len(df) else pd.Series(dtype=float)


def check(parts_df: List[pd.DataFrame], merged: pd.DataFrame, s_m: Dict) -> Tuple[bool, Dict]:
    """Приёмка: суммы частей = объединение."""
    allp = pd.concat(parts_df, ignore_index=True)
    res: Dict[str, Any] = {}
    res["N_parts"], res["N_merged"], res["N_stats"] = len(allp), len(merged), int(s_m["total_trades"])
    res["S_parts"], res["S_merged"], res["S_stats"] = float(allp["profit_abs"].sum()), float(merged["profit_abs"].sum()), float(s_m["profit_total_abs"])
    pp = allp.groupby("pair")["profit_abs"].agg(["sum", "count"])
    pm = {r["key"]: (r["profit_total_abs"], r["trades"]) for r in s_m["results_per_pair"] if r["key"] != "TOTAL"}
    res["pairs_stats"] = len(pm)
    res["pairs_bad"] = [p for p in pp.index if p not in pm or abs(pm[p][0] - pp.loc[p, "sum"]) > 1e-6 or pm[p][1] != pp.loc[p, "count"]]
    er = allp.groupby("exit_reason")["profit_abs"].sum()
    em = {r["key"]: r["profit_total_abs"] for r in s_m["exit_reason_summary"] if r["key"] != "TOTAL"}
    res["reasons_bad"] = [k for k in er.index if k not in em or abs(em[k] - er[k]) > 1e-6]
    da, dm = daily_sum(allp), daily_sum(merged)
    res["daily_maxdiff"] = float((da - dm.reindex(da.index).fillna(0)).abs().max()) if len(da) else 0.0
    ok = (res["N_parts"] == res["N_merged"] == res["N_stats"] and abs(res["S_parts"] - res["S_stats"]) <= 1e-6 and not res["pairs_bad"]
          and not res["reasons_bad"] and res["daily_maxdiff"] <= 1e-6)
    return ok, res


def merge_one(spec: Dict, dt: str) -> Dict:
    parts = [read_part(os.path.join(BT_DIR, z) if not z.startswith("/") else z) for z in spec["parts"]]
    strat = parts[0]["strat"]
    if any(p["strat"] != strat for p in parts):
        raise ValueError(f"{spec['tag']}: разные стратегии частей")
    dfs = [trades_frame(p["s"]) for p in parts]
    res = pd.concat(dfs, ignore_index=True)
    res = res.sort_values(["close_date", "open_date", "pair"], kind="stable").reset_index(drop=True)
    pairs = []
    for p in parts:
        pairs += [x for x in p["s"]["pairlist"] if x not in pairs]
    t0 = min(datetime.strptime(p["s"]["backtest_start"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc) for p in parts)
    t1 = max(datetime.strptime(p["s"]["backtest_end"], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc) for p in parts)
    cfg = dict(parts[0]["cfg"])
    cfg["exchange"] = dict(cfg["exchange"])
    cfg["exchange"]["pair_whitelist"] = pairs
    cfg["max_open_trades"] = len(pairs)
    cfg["dry_run_wallet"] = WALLET
    for k in STRAT_KEYS:
        if k in parts[0]["s"]:
            cfg[k] = parts[0]["s"][k]
    orig = json.loads(json.dumps(cfg))
    cfg["original_config"] = orig
    cfg["exportdirectory"] = Path(OUT_ZIP)
    cfg["export"] = "signals"
    cfg["runmode"] = RunMode.BACKTEST
    cnt = {k: int(sum(p["s"].get(k, 0) or 0 for p in parts)) for k in ("rejected_signals", "timedout_entry_orders", "timedout_exit_orders",
                                                                      "canceled_trade_entries", "canceled_entry_orders", "replaced_entry_orders")}
    wallet = merge_wallet(parts, strat)
    content = {"results": res, "config": cfg, "locks": [], **cnt, "final_balance": WALLET + float(res["profit_abs"].sum()),
               "backtest_start_time": int(parts[0]["s"]["backtest_run_start_ts"]), "backtest_end_time": int(parts[-1]["s"]["backtest_run_end_ts"]),
               "run_id": hashlib.sha1(f"{spec['tag']}:{dt}".encode()).hexdigest()}
    if wallet is not None:
        content["wallet_summary"] = wallet
    data = pair_data(pairs, t0, t1, str(cfg.get("timeframe", "2h")))
    stats = generate_backtest_stats(data, {strat: content}, min_date=t0, max_date=t1, notes=spec.get("notes"))
    mc = combined_dataframes_with_rel_mean(data, t0, t1)
    ana: Dict[str, Dict] = {}
    for k in ("signals", "rejected", "exited"):
        d: Dict[str, Any] = {}
        for p in parts:
            for pr, v in p["ana"].get(k, {}).get(strat, {}).items():
                d[pr] = v
        ana[k] = {strat: d}
    sfile = os.path.join("/tmp", f"{strat}.py")
    if parts[0]["py"] is not None:
        open(sfile, "wb").write(parts[0]["py"])
    os.makedirs(OUT_ZIP, exist_ok=True)
    zpath = store_backtest_results(cfg, stats, dt, market_change_data=mc, analysis_results=ana,
                                   wallet_summary={strat: wallet} if wallet is not None else None,
                                   strategy_files={strat: sfile} if parts[0]["py"] is not None else None)
    # приёмка: чтение итогового zip штатными функциями и суммы
    st2 = load_backtest_stats(zpath)
    s_m = st2["strategy"][strat]
    df2 = load_backtest_data(zpath, strat)
    ok, chk = check(dfs, df2, s_m)
    chk.update({"tag": spec["tag"], "strategy": strat, "filename": Path(zpath).stem, "zip": str(zpath), "ok": ok, "notes": spec.get("notes", ""),
                "parts": [os.path.basename(p["path"]) for p in parts], "pairs": len(pairs), "start": str(t0), "end": str(t1),
                "max_drawdown_abs": float(s_m.get("max_drawdown_abs", 0.0)), "profit_factor": float(s_m.get("profit_factor", 0.0)),
                "wallet": wallet is not None})
    print(f"{spec['tag']}: {Path(zpath).stem} · {strat} · пар {len(pairs)} · N {chk['N_merged']} (части {chk['N_parts']}) · Σ {chk['S_stats']:+.2f} "
          f"(части {chk['S_parts']:+.2f}) · пары ✗ {len(chk['pairs_bad'])} · причины ✗ {len(chk['reasons_bad'])} · день Δ {chk['daily_maxdiff']:.2e} · {'OK' if ok else 'FAIL'}")
    return chk


def compare(za: str, zb: str) -> None:
    """Сверка «одиночный прогон 36 пар = слияние частей» по сделкам: (пара, сторона, вход, выход, причина, profit_abs до 1e-6) → SAME_OK / SAME_FAIL."""
    out = []
    for z in (za, zb):
        p = read_part(z)                                   # имя внутри zip — родное (переименованный zip читается по содержимому)
        df = trades_frame(p["s"])
        df = df.sort_values(["pair", "open_date", "is_short"]).reset_index(drop=True)
        df["p6"] = df["profit_abs"].round(6)
        out.append((df, p["s"]))
    (a, sa), (b, sb) = out
    cols = ["pair", "is_short", "open_date", "close_date", "exit_reason", "p6"]
    same = len(a) == len(b) and a[cols].equals(b[cols])
    ndiff = 0 if same else int((a[cols].reindex(range(max(len(a), len(b)))) != b[cols].reindex(range(max(len(a), len(b))))).any(axis=1).sum())
    print(f"A {os.path.basename(za)}: N {len(a)} Σ {a['profit_abs'].sum():+.4f} PF {sa.get('profit_factor', 0):.3f} maxDD {sa.get('max_drawdown_abs', 0):.2f}")
    print(f"B {os.path.basename(zb)}: N {len(b)} Σ {b['profit_abs'].sum():+.4f} PF {sb.get('profit_factor', 0):.3f} maxDD {sb.get('max_drawdown_abs', 0):.2f}")
    print(f"строк с различием {ndiff}")
    print("SAME_OK" if same else "SAME_FAIL")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default=None, help="JSON-спецификация слияний")
    ap.add_argument("--map", default="merge_map.json", help="файл карты результатов в out/m3")
    ap.add_argument("--compare", nargs=2, default=None, help="два zip: сверка сделок")
    a = ap.parse_args()
    if a.compare:
        compare(*a.compare)
        return
    specs = json.load(open(a.batch))
    os.makedirs(OUT_DIR, exist_ok=True)
    mp = os.path.join(OUT_DIR, a.map)
    done = {r["tag"]: r for r in json.load(open(mp))} if os.path.exists(mp) else {}
    base = datetime.now(timezone.utc).replace(microsecond=0)
    rows, ok_all = [], True
    for k, spec in enumerate(specs):
        if spec["tag"] in done and done[spec["tag"]].get("ok"):
            print(f"{spec['tag']}: уже слит → {done[spec['tag']]['filename']}")
            rows.append(done[spec["tag"]])
            continue
        dt = (base + timedelta(seconds=k)).strftime("%Y-%m-%d_%H-%M-%S")
        try:
            r = merge_one(spec, dt)
        except Exception as e:  # noqa: BLE001 — одна неудача не останавливает пачку
            import traceback
            traceback.print_exc()
            r = {"tag": spec["tag"], "ok": False, "error": repr(e)}
        ok_all &= bool(r.get("ok"))
        rows.append(r)
        done[spec["tag"]] = r
        json.dump(list(done.values()), open(mp, "w"), ensure_ascii=False, indent=1, default=str)
    print("MERGE_OK" if ok_all else "MERGE_FAIL")


if __name__ == "__main__":
    main()
