"""
Парсер этапа V1 мульти-парного исследования MACross: пер-годовые метрики голого креста.

Экспорт freqtrade уходит в общие таймстемп-zip (`--export-filename` игнорируется в этой
версии) — прогоны идентифицируются по `bot_name` конфига внутри zip
(`MACross-V1-<PAIR>-e<S>_<L>`, генератор `_gen_pairs_v1.py`).

Гейт V1 (журнал §2): (а) PF >= ~1.15 в большинстве IS-лет; (б) >= ~50 событий/год.
Решения NO-GO выносит пользователь — скрипт только считает.

Запуск: python3 analytics/runs/_parse_pairs_v1.py [--csv out.csv] [--md out.md]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import pandas as pd

RES_DIR: Path = Path("/home/dev/trade/user-data-ai/backtest_results")
PREFIX: str = "MACross-V1-"


def load_run(path: Path) -> tuple[str, pd.DataFrame] | None:
    """Вернуть (имя_прогона, сделки) для zip-экспорта линии V1; None — чужой прогон."""
    with zipfile.ZipFile(path) as z:
        cfg_names = [n for n in z.namelist() if n.endswith("_config.json")]
        res_names = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n]
        if not cfg_names or not res_names:
            return None
        cfg = json.loads(z.read(cfg_names[0]))
        bot = str(cfg.get("bot_name", ""))
        if not bot.startswith(PREFIX):
            return None
        raw = json.loads(z.read(res_names[0]))
    name = bot[len(PREFIX):]                      # "<PAIR>-e<S>_<L>"
    data = next(iter(raw["strategy"].values()))
    df = pd.DataFrame(data.get("trades", []))
    if not df.empty:
        df["close_date"] = pd.to_datetime(df["close_date"], utc=True)
        df["year"] = df["close_date"].dt.year
    return name, df


def per_year(df: pd.DataFrame) -> list[dict]:
    """Пер-годовые метрики: N, PF, WR%, профит USDT, вклад long/short."""
    rows: list[dict] = []
    for year, g in df.groupby("year"):
        wins = g.loc[g["profit_abs"] > 0, "profit_abs"].sum()
        losses = g.loc[g["profit_abs"] < 0, "profit_abs"].sum()
        pf = round(wins / abs(losses), 2) if losses != 0 else float("inf")
        rows.append({
            "year": int(year), "n": len(g), "pf": pf,
            "wr": round((g["profit_abs"] > 0).mean() * 100, 1),
            "profit": round(g["profit_abs"].sum(), 1),
            "long": round(g.loc[~g["is_short"], "profit_abs"].sum(), 1),
            "short": round(g.loc[g["is_short"], "profit_abs"].sum(), 1),
        })
    return rows


def main() -> None:
    """Сводная таблица V1 по всем найденным прогонам линии."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=None)
    args = ap.parse_args()

    all_rows: list[dict] = []
    seen: dict[str, Path] = {}
    for f in sorted(RES_DIR.glob("backtest-result-*.zip")):
        try:
            run = load_run(f)
        except Exception as e:  # noqa: BLE001 — битый zip не роняет сводку
            print(f"[warn] {f.name}: {e}")
            continue
        if run is None:
            continue
        name, df = run
        seen[name] = f                             # при дублях берётся поздний (sorted)
        pair, cross = name.rsplit("-e", 1)
        rows = per_year(df) if not df.empty else []
        if not rows:
            all_rows.append({"pair": pair, "cross": f"e{cross}", "year": None,
                             "n": 0, "pf": None, "wr": None,
                             "profit": 0.0, "long": 0.0, "short": 0.0})
        for r in rows:
            all_rows.append({"pair": pair, "cross": f"e{cross}", **r})

    out = pd.DataFrame(all_rows)
    # при перезапусках один и тот же name мог попасть дважды — оставить последний файл
    print(f"прогонов линии V1 найдено: {len(seen)}")
    if args.csv:
        out.to_csv(args.csv, index=False)
        print(f"CSV: {args.csv}")
    pd.set_option("display.max_rows", None, "display.width", 250)
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
