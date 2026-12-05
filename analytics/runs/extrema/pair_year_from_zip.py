"""Таблица «пара × год» (Σ USDT, PF, N) из zip-результатов freqtrade (backtest_results/extrema/<tag>.zip).

Запуск (ВПС2, контейнер stable_freqai, python3):
    python3 analytics/runs/extrema/pair_year_from_zip.py --zips backtest_results/extrema/zf2l5.zip,... --out runs/extrema/ft/pair_year.md
Для каждого zip: по парам — Σ profit_abs, PF (Σ плюсов / |Σ минусов|), N по годам 2022–2026 (год — по дате закрытия сделки);
итог по паре за IS 2022–2025; список пар с минусом в ≥ 3 годах IS. Выходы — markdown, без вердиктов.
"""
from __future__ import annotations

import argparse
import io
import json
import zipfile
from pathlib import Path
from typing import Dict, List

import pandas as pd

YEARS: List[int] = [2022, 2023, 2024, 2025, 2026]


def load_trades(zip_path: Path) -> pd.DataFrame:
    """Сделки всех стратегий из zip freqtrade (один файл *.json внутри, без .meta)."""
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith(".json") and not n.endswith(".meta.json")]
        assert names, f"{zip_path}: нет json"
        data = json.load(io.TextIOWrapper(z.open(names[0]), encoding="utf-8"))
    rows: List[dict] = []
    for sname, s in data["strategy"].items():
        for t in s["trades"]:
            rows.append({"strategy": sname, "pair": t["pair"], "profit_abs": float(t["profit_abs"]),
                         "close_date": pd.Timestamp(t["close_date"]), "is_short": bool(t.get("is_short", False))})
    df = pd.DataFrame(rows)
    df["year"] = df["close_date"].dt.year
    return df


def pf(x: pd.Series) -> float:
    """Профит-фактор: Σ плюсов / |Σ минусов| (без минусов — inf)."""
    pos = x[x > 0].sum()
    neg = -x[x < 0].sum()
    return float("inf") if neg == 0 else float(pos / neg)


def cell(g: pd.DataFrame) -> str:
    """Ячейка таблицы: Σ / PF / N; пусто — «—»."""
    if g.empty:
        return "—"
    p = pf(g["profit_abs"])
    return f"{g['profit_abs'].sum():+.0f} / {('∞' if p == float('inf') else f'{p:.2f}')} / {len(g)}"


def table_for(df: pd.DataFrame, tag: str) -> str:
    """Markdown-таблица «пара × год» для одного прогона + итог IS и список стабильно убыточных пар."""
    lines = [f"### {tag} — шорт {int(df['is_short'].mean() * 100)} % сделок; пара × год: Σ USDT / PF / N (год — по дате закрытия)", "",
             "| пара | " + " | ".join(str(y) for y in YEARS) + " | IS 2022–2025 Σ / PF / N | лет IS в минусе |",
             "|---|" + "---|" * (len(YEARS) + 2)]
    losers: List[str] = []
    totals: Dict[str, float] = {}
    for pair, gp in sorted(df.groupby("pair"), key=lambda kv: kv[1][kv[1]["year"] <= 2025]["profit_abs"].sum()):
        cells = [cell(gp[gp["year"] == y]) for y in YEARS]
        is_ = gp[gp["year"] <= 2025]
        neg_years = sum(1 for y in YEARS[:4] if (gp[gp["year"] == y]["profit_abs"].sum() < 0))
        totals[pair] = float(is_["profit_abs"].sum())
        if neg_years >= 3:
            losers.append(pair)
        lines.append(f"| {pair.replace('/USDT:USDT', '')} | " + " | ".join(cells) + f" | {cell(is_)} | {neg_years} |")
    plus_by_year = {y: int((df[df['year'] == y].groupby('pair')['profit_abs'].sum() > 0).sum()) for y in YEARS}
    n_pairs = df["pair"].nunique()
    lines += ["", f"Пар в плюсе по годам (из {n_pairs}): " + ", ".join(f"{y}: {plus_by_year[y]}" for y in YEARS) + ".",
              f"Пар с минусом в ≥ 3 годах IS из 4: {len(losers)} — " + (", ".join(p.replace('/USDT:USDT', '') for p in losers) or "нет") + ".",
              f"Пар с минусом за IS в сумме: {sum(1 for v in totals.values() if v < 0)}.", ""]
    return "\n".join(lines)


def main() -> None:
    """CLI."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", required=True, help="zip-файлы через запятую")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    parts: List[str] = []
    for zp in a.zips.split(","):
        df = load_trades(Path(zp))
        parts.append(table_for(df, Path(zp).stem))
    Path(a.out).write_text("\n".join(parts), encoding="utf-8")
    print("\n".join(parts))


if __name__ == "__main__":
    main()
