"""
Парсер этапа V2 мульти-парного исследования MACross — свип метки на голом кресте.

Собирает из таймстемп-zip все прогоны `MACross-V2-*` + ячейку 1.5/3.0×24 из V1
(`MACross-V1-*` для прошедших пар) и по каждой (пара × крест × метка) считает
пер-годовые: N, PF, WR, профит, maxDD (по кумулятивной кривой сделок), толщину
правого хвоста (доля профита от топ-10% сделок, mean win/|mean loss|).

Критерий выбора метки (Ч2 §6, §4.13): стабильность структуры по годам,
не максимум среднего. Скрипт считает и ранжирует по (лет PF≥1, min-year PF,
медианный годовой профит); выбор фиксируется в журнале.

Запуск: python3 analytics/runs/_parse_pairs_v2.py [--csv out.csv]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

RES_DIR: Path = Path("/home/dev/trade/user-data-ai/backtest_results")
# ячейка V1 = метка sl1.5/tp3.0×24 для прошедших гейт пар (§5.0a)
V1_PASS: set[str] = {"AVAX-e5_20", "OP-e5_20", "XLM-e5_20", "XRP-e5_20", "TAO-e5_20",
                     "XRP-e10_50", "ATOM-e10_50", "BAND-e10_50", "DOGE-e10_50", "FIL-e10_50"}


def load_run(path: Path) -> tuple[str, str, pd.DataFrame] | None:
    """Вернуть (пара-крест, метка, сделки) для прогона линии V1/V2; None — чужой."""
    with zipfile.ZipFile(path) as z:
        cfg_names = [n for n in z.namelist() if n.endswith("_config.json")]
        res_names = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n]
        if not cfg_names or not res_names:
            return None
        cfg = json.loads(z.read(cfg_names[0]))
        bot = str(cfg.get("bot_name", ""))
        mc = cfg.get("macross", {})
        if bot.startswith("MACross-V2-"):
            key = bot[len("MACross-V2-"):].rsplit("-", 1)[0]
        elif bot.startswith("MACross-V1-") and bot[len("MACross-V1-"):] in V1_PASS:
            key = bot[len("MACross-V1-"):]
        else:
            return None
        label = f"sl{mc['sl_mult']:g}/tp{mc['tp_mult']:g}×{mc['max_bars']}"
        raw = json.loads(z.read(res_names[0]))
    data = next(iter(raw["strategy"].values()))
    df = pd.DataFrame(data.get("trades", []))
    if not df.empty:
        df["close_date"] = pd.to_datetime(df["close_date"], utc=True)
        df["year"] = df["close_date"].dt.year
    return key, label, df


def year_metrics(g: pd.DataFrame) -> dict:
    """Метрики одного года: N, PF, WR, профит, maxDD, правый хвост."""
    wins = g.loc[g["profit_abs"] > 0, "profit_abs"]
    losses = g.loc[g["profit_abs"] < 0, "profit_abs"]
    eq = g.sort_values("close_date")["profit_abs"].cumsum()
    dd = float((eq - eq.cummax()).min()) if len(eq) else 0.0
    top = g["profit_abs"].nlargest(max(1, int(np.ceil(len(g) * 0.1)))).sum()
    total = g["profit_abs"].sum()
    return {
        "n": len(g),
        "pf": round(wins.sum() / abs(losses.sum()), 2) if losses.sum() != 0 else float("inf"),
        "wr": round((g["profit_abs"] > 0).mean() * 100, 1),
        "profit": round(total, 1),
        "maxdd": round(dd, 1),
        "top10_share": round(top / total, 2) if total > 0 else np.nan,
        "w2l": round(wins.mean() / abs(losses.mean()), 2) if len(losses) and len(wins) else np.nan,
    }


def main() -> None:
    """Сводка V2 + ранжирование меток по стабильности."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=None)
    args = ap.parse_args()

    per_year_rows: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for f in sorted(RES_DIR.glob("backtest-result-*.zip")):
        try:
            run = load_run(f)
        except Exception as e:  # noqa: BLE001
            print(f"[warn] {f.name}: {e}")
            continue
        if run is None:
            continue
        key, label, df = run
        if (key, label) in seen:      # при дублях: последний (sorted) уже перезаписал
            continue
        seen.add((key, label))
        if df.empty:
            continue
        for year, g in df.groupby("year"):
            per_year_rows.append({"key": key, "label": label, "year": int(year),
                                  **year_metrics(g)})

    py = pd.DataFrame(per_year_rows)
    print(f"найдено (пара-крест × метка): {len(seen)} (ожидается 90 = 10×9)")
    if args.csv:
        py.to_csv(args.csv, index=False)
        print(f"CSV: {args.csv}")

    # ранжирование меток: по IS-годам (2026 OOS в выбор не входит)
    IS_MAX = 2025
    rows: list[dict] = []
    for (key, label), g in py[py.year <= IS_MAX].groupby(["key", "label"]):
        rows.append({
            "key": key, "label": label,
            "years_pf_ge1": int((g.pf >= 1.0).sum()),
            "min_pf": g.pf.min(),
            "med_profit": g.profit.median(),
            "worst_dd": g.maxdd.min(),
            "pf_seq": "/".join(f"{v:.2f}" for v in g.sort_values("year").pf),
            "n_yr": round(g.n.mean()),
        })
    rank = pd.DataFrame(rows).sort_values(
        ["key", "years_pf_ge1", "min_pf", "med_profit"], ascending=[True, False, False, False])
    pd.set_option("display.max_rows", None, "display.width", 250)
    print(rank.to_string(index=False))


if __name__ == "__main__":
    main()
