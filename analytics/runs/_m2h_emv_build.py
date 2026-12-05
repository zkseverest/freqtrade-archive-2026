"""
Фабрика MACross-2H v2 — E4: детекторы EmV (2h) для пар по сделкам базы-чемпиона.

Для каждой пары: zip стенда `<cfg>_<год>.zip` (2021–2026) → пул `analysis/emv2h/<PAIR>/trades.jsonl`
(формат emv_update.load_pool: kind=lite_ref, seed=42, open_date, close_date, profit_abs) →
`scripts/factory/emv_update.py --bars-per-day 12` → CSV `configs/regime2h/<PAIR>_2h_A_d30_Em_volrank.csv`
(+ model.json/meta). Разметка A_d30_pf, признак vol_rank (окно 365 д на 2h = 4380 свечей), XGBoost,
переобучение помесячно expanding — процедура §18.1 без изменений. `--check` сверяет с прежним CSV
(регрессия процедуры: для DASH/AVAX/SOL/XLM/ADA по тем же сделкам m2o_* должно быть 0 расхождений).

Печатает по паре: сделок в пуле, баров CSV, доля флагов при p 0.3/0.4/0.5/0.6 по годам 2022–2025
(калибровка порога — бриф v2 L2b).

ЗАПУСК (VPS-2, в docker с TRADE_ROOT=/freqtrade; /root/freqtrade-ai примонтирован как /freqtrade)
  TRADE_ROOT=/freqtrade python3 /freqtrade/analytics/runs/_m2h_emv_build.py --cfg-map "dash=v2b_dash_r1,..." [--check]
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pandas as pd

ROOT = Path(os.environ.get("TRADE_ROOT", "/freqtrade"))
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
THRESHOLDS: tuple[float, ...] = (0.3, 0.4, 0.5, 0.6)


def trades(z: Path) -> list[dict]:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    return list(d["strategy"].values())[0]["trades"]


def build_pool(zips: Path, cfg: str, pair: str, out: Path) -> int:
    """Пул сделок пары в формате emv_update.load_pool; возвращает число сделок."""
    rows = []
    for y in YEARS:
        z = zips / f"{cfg}_{y}.zip"
        if not z.exists():
            continue
        for t in trades(z):
            rows.append({"kind": "lite_ref", "cfg": cfg, "seed": 42, "ident": f"{cfg}_s42_{y}",
                         "bt_start": f"{y}-01-01 00:00:00", "bt_end": f"{y + 1}-01-01 00:00:00",
                         "open_date": t["open_date"], "close_date": t["close_date"],
                         "profit_abs": float(t["profit_abs"]), "profit_ratio": float(t.get("profit_ratio", 0.0)),
                         "is_short": bool(t.get("is_short", False)), "exit_reason": t.get("exit_reason", "")})
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    return len(rows)


def flag_shares(csv: Path) -> dict[str, str]:
    """Доля баров с regime_bad_prob > p по IS-годам, для калибровки порога."""
    d = pd.read_csv(csv)
    d["date"] = pd.to_datetime(d["date"], utc=True)
    d = d[d.date.dt.year.isin(IS_YEARS)]
    out = {}
    for p in THRESHOLDS:
        by_y = d.groupby(d.date.dt.year)["regime_bad_prob"].apply(lambda s: float((s > p).mean()))
        out[f"p{int(p * 100)}"] = "/".join(f"{by_y.get(y, float('nan')):.2f}" for y in IS_YEARS)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: детекторы EmV 2h по сделкам чемпионов")
    ap.add_argument("--zips", default=str(ROOT / "backtest_results/m2h/m2h"))
    ap.add_argument("--cfg-map", dest="cfg_map", required=True, help="пара=конфиг через запятую")
    ap.add_argument("--data-dir", dest="data_dir", default=str(ROOT / "data/binance/futures"))
    ap.add_argument("--pool-dir", dest="pool_dir", default=str(ROOT / "user-data-ai/analysis/emv2h"))
    ap.add_argument("--out-dir", dest="out_dir", default=str(ROOT / "configs/regime2h"))
    ap.add_argument("--year-min", dest="year_min", type=int, default=2021)
    ap.add_argument("--check", action="store_true", help="сверить с существующим CSV пары (регрессия процедуры)")
    ap.add_argument("--dry", action="store_true", help="только пулы и печать команд")
    args = ap.parse_args()
    zips, pool_dir, out_dir = Path(args.zips), Path(args.pool_dir), Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    summary = []
    for item in args.cfg_map.replace(" ", "").split(","):
        pair, cfg = item.split("=")
        pair = pair.upper()
        pool = pool_dir / pair / "trades.jsonl"
        n = build_pool(zips, cfg, pair, pool)
        csv = out_dir / f"{pair}_2h_A_d30_Em_volrank.csv"
        feather = Path(args.data_dir) / f"{pair}_USDT_USDT-2h-futures.feather"
        cmd = [sys.executable, str(ROOT / "scripts/factory/emv_update.py"), "--feather", str(feather),
               "--trades", str(pool), "--kind", "lite_ref", "--seed-trades", "42", "--bars-per-day", "12",
               "--year-min", str(args.year_min), "--out", str(csv)]
        if args.check and csv.exists():
            cmd += ["--check", str(csv)]
        print(f"== {pair}: пул {n} сделок ({cfg}); {'DRY ' if args.dry else ''}{' '.join(cmd[1:])}", flush=True)
        if args.dry:
            continue
        r = subprocess.run(cmd, capture_output=True, text=True, env={**os.environ, "TRADE_ROOT": str(ROOT)})
        tail = "\n".join(r.stdout.strip().splitlines()[-4:])
        print(tail)
        if r.returncode != 0:
            print("ОШИБКА:", r.stderr.strip().splitlines()[-3:], flush=True)
            summary.append({"pair": pair, "cfg": cfg, "n_pool": n, "status": "ошибка"})
            continue
        row = {"pair": pair, "cfg": cfg, "n_pool": n, "status": "ok", "bars": sum(1 for _ in open(csv)) - 1}
        row.update(flag_shares(csv))
        summary.append(row)
    s = pd.DataFrame(summary)
    pd.set_option("display.width", 250)
    print("\n=== детекторы EmV 2h: доля флагов (бары с p_bad > порога) по IS-годам 2022/23/24/25 ===")
    print(s.to_string(index=False))
    s.to_csv(out_dir / "_emv2h_build_summary.csv", index=False)


if __name__ == "__main__":
    main()
