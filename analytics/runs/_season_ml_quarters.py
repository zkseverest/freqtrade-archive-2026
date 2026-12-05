#!/usr/bin/env python3
"""Сезонность ML-ботов MACross 4h по кварталам (запрос пользователя 21.09.2026, продолжение `_season_bt_quarters.py`).

Вход: НЕПРЕРЫВНЫЕ прогоны живых конфигов bot25/27/28/29/30/31/32 (копии из контейнеров от 04.09.2026, батч
`run_season_ml.sh`, VPS-2), timerange 20210101–20260904, один zip на бота в `backtest_results/season_ml/botN/`.
Непрерывный протокол выбран вместо годовых zip исследований: в годовом прогоне окно порога-перцентиля в начале каждого
года пустое, а сетка переобучений привязана к 1 января — годовые цифры смещены относительно живого режима
(журнал `MACrossFreqAI_4h_ETH_Part2.md` §4.17-д/е).
Годы отбора конструкций у всех семи ботов — 2023–2025; 2021 и 2022 — вне отбора.

Запуск (VPS-2, docker): python3 /freqtrade/analytics/runs/_season_ml_quarters.py --out /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, "/freqtrade/analytics/runs")
from _season_bt_quarters import md_table, pf, report_bot, trades  # noqa: E402

ZDIR = Path("/freqtrade/user_data/backtest_results/season_ml")
BOTS: dict[int, tuple[str, str]] = {
    25: ("ETH", "EMA 10/50, SL 2 / TP 6 × 24, гейт score λ1.0 q0.30, ретрейн 7 д"),
    27: ("ETH", "EMA 10/50, гейт score λ2.0, runner both + трейл 3 ATR, ретрейн 14 д"),
    28: ("XLM", "EMA 5/20, SL 1.5 / TP 3 × 24, slveto q0.80, trailc 1 ATR; startup 250 (как в живом боте)"),
    29: ("XRP", "EMA 10/50, SL 1 / TP 2 × 36, гейт score λ0.5 q0.25"),
    30: ("XLM", "EMA 5/20, score λ1 q0.40 + гейт EmV"),
    31: ("XLM", "EMA 5/20, slveto S_sl(b) q0.80 + гейт EmV"),
    32: ("XLM", "как bot31 + добавочные входы intra 0.5 / 2 ATR"),
}


def load_bot(n: int, pair: str) -> pd.DataFrame:
    """Сделки непрерывного прогона бота (последний zip каталога)."""
    zs = sorted((ZDIR / f"bot{n}").glob("*.zip"))
    if not zs:
        return pd.DataFrame()
    t = trades(zs[-1])
    if t.empty:
        return t
    t = t[["open", "close", "profit_abs", "profit_ratio", "is_short", "exit_reason", "bt_end"]].copy()
    t["pair"], t["w"], t["pnl"] = pair, 1.0, t.profit_abs
    t["year"] = t.close.dt.year.astype("int64")
    t["q"] = t.close.dt.quarter.astype("int64")
    t["month"] = t.close.dt.month.astype("int64")
    t["forced"] = t.exit_reason.astype(str).str.contains("force")
    return t


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    md: list[str] = []
    allT: list[pd.DataFrame] = []
    summ: dict[str, dict[str, str]] = {}
    for n, (pair, desc) in BOTS.items():
        T = load_bot(n, pair)
        if T.empty:
            md.append(f"## bot{n} — нет сделок / нет zip\n"); continue
        T["bot"] = f"bot{n}"
        allT.append(T)
        first = T.open.min()
        note = (f"{pair} 4h, ×3, стейк 100. {desc}. Непрерывный прогон 01.01.2021–04.09.2026, первая сделка {first:%d.%m.%Y}. "
                f"Годы отбора 2023–2025; 2021–2022 — вне отбора.")
        md += report_bot(f"bot{n} — MACross-4h ML, {pair}", T, note)
        by = T.groupby(["year", "q"]).pnl.sum()
        row = {}
        for y in range(2021, 2026):
            row[f"Q4 {y}"] = f"{by.get((y, 4)):+.0f}" if (y, 4) in by.index else "—"
        q4 = T[T.q == 4]; rest = T[T.q != 4]
        q4y = q4.groupby("year").pnl.sum()
        row["Q4 лет в плюсе"] = f"{int((q4y > 0).sum())} из {len(q4y)}"
        row["Q4: N · PF"] = f"{len(q4)} · {pf(q4.pnl.to_numpy(float)):.2f}"
        row["на сделку Q4 / Q1–Q3"] = f"{q4.pnl.mean():+.2f} / {rest.pnl.mean():+.2f}"
        row["Σ все годы"] = f"{T.pnl.sum():+.0f}"
        summ[f"bot{n} {pair}"] = row
        print(f"bot{n} {pair}: сделок {len(T)}, первая {first:%Y-%m-%d}, Σ {T.pnl.sum():+.1f}, по годам {T.groupby('year').pnl.sum().round(1).to_dict()}")
    S = pd.DataFrame(summ).T; S.index.name = "бот"
    head = ["## Сводка ML-ботов 4h: 4-й квартал по годам, Σ USDT (непрерывный прогон)\n", md_table(S) + "\n"]
    # Q3 сводка
    rows3 = {}
    for T in allT:
        by = T.groupby(["year", "q"]).pnl.sum()
        r = {f"Q3 {y}": (f"{by.get((y, 3)):+.0f}" if (y, 3) in by.index else "—") for y in range(2021, 2027)}
        q3y = T[T.q == 3].groupby("year").pnl.sum()
        r["Q3 лет в плюсе"] = f"{int((q3y > 0).sum())} из {len(q3y)}"
        rows3[f"{T.bot.iloc[0]} {T.pair.iloc[0]}"] = r
    S3 = pd.DataFrame(rows3).T; S3.index.name = "бот"
    head += ["## Сводка ML-ботов 4h: 3-й квартал по годам, Σ USDT (2026 — до 03.09)\n", md_table(S3) + "\n"]
    # сверка с длинными сверочными прогонами 04.09 (отчёт 2026-09-04_portfolio.md §5.4): тот же период 01.08.2025–04.09.2026
    audit = {"bot25": "30 / +21.08 / 1.13", "bot27": "29 / −38.61 / 0.79", "bot28": "63 / +66.68 / 1.18", "bot29": "49 / +75.17 / 1.43",
             "bot30": "43 / +106.18 / 1.53", "bot31": "54 / +153.61 / 1.54", "bot32": "61 / +189.70 / 1.45"}
    rowsA = {}
    for T in allT:
        w = T[T.open >= pd.Timestamp("2025-08-01", tz="UTC")]
        b = T.bot.iloc[0]
        rowsA[b] = {"этот прогон, 08.2025–09.2026: N / PnL / PF": f"{len(w)} / {w.pnl.sum():+.2f} / {pf(w.pnl.to_numpy(float)):.2f}",
                    "сверочный прогон 04.09 (старт 01.08.2025): N / PnL / PF": audit.get(b, "—")}
    SA = pd.DataFrame(rowsA).T; SA.index.name = "бот"
    head += ["## Сверка с длинными прогонами 04.09 на общем периоде\n",
             "Прогоны различаются привязкой сетки переобучений (01.01.2021 против 01.08.2025) и прогревом порога; у bot25/27/29 — ещё и "
             "`startup_candle_count` (2300 против 250). Совпадение ожидается по порядку величин, не по сделкам.\n", md_table(SA) + "\n"]
    (out / "bt_quarters_ml.md").write_text("\n".join(head + md), encoding="utf-8")
    if allT:
        pd.concat(allT, ignore_index=True).drop(columns=["bt_end"]).to_csv(out / "bt_trades_ml_bots.csv", index=False)
    print(f"→ {out / 'bt_quarters_ml.md'}")


if __name__ == "__main__":
    main()
