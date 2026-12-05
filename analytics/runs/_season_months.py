#!/usr/bin/env python3
"""Календарная сезонность активности по МЕСЯЦАМ (гипотеза пользователя 21.09.2026): на биржах активность повышена
с февраля по май и с сентября до Рождества, летом и после Рождества — спад. Есть ли такой годовой цикл на криптовалютах,
и когда внутри осени начинается активность (сентябрь–октябрь против ноября–декабря).

Никаких предсказаний от текущего состояния рынка: только календарь. Вход — дневные свечи spot Binance (`data_season`,
с 08.2017) и сделки готовых бэктестов (`season/bt_trades_panel_base.csv`, `season/bt_trades_bots.csv`).

На месяц (пара × год × месяц, не меньше 25 дневных баров):
  rv    — реализованная волатильность: std дневных лог-доходностей × √365, %
  rng   — средний дневной размах high / low − 1, %
  turn  — средний дневной оборот, USDT (volume × close)
  ret   — ход месяца, %
Сезонный индекс = значение месяца / среднее 12 месяцев того же года той же пары (только полные годы) — убирает уровень
года и пары, остаётся форма года. Окна гипотезы: W0 январь, W1 февраль–май, W2 июнь–август, W3 сентябрь–декабрь;
сравнение окон — отношение средних внутри одного года одной пары (нормировка не нужна, 2026 входит там, где окна закрыты).

Запуск (VPS-2, docker):
  python3 /freqtrade/analytics/runs/_season_months.py --data /freqtrade/season_data/binance --dir /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

MIN_DAYS: int = 25
MONTHS: tuple[str, ...] = ("янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек")
WINDOWS: dict[str, tuple[int, ...]] = {"W0 янв": (1,), "W1 фев–май": (2, 3, 4, 5), "W2 июн–авг": (6, 7, 8), "W3 сен–дек": (9, 10, 11, 12),
                                       "сен–окт": (9, 10), "ноя–дек": (11, 12)}
RATIOS: tuple[tuple[str, str, str], ...] = (("W1 фев–май", "W2 июн–авг", "фев–май / июн–авг"), ("W3 сен–дек", "W2 июн–авг", "сен–дек / июн–авг"),
                                            ("W0 янв", "W2 июн–авг", "янв / июн–авг"), ("ноя–дек", "сен–окт", "ноя–дек / сен–окт"),
                                            ("сен–окт", "W2 июн–авг", "сен–окт / июн–авг"))
DRY_PAIRS: tuple[str, ...] = ("ADA", "AVAX", "DASH", "ATOM", "BNB", "IOTA", "XLM", "ETH", "LTC", "DOT", "SOL", "1INCH", "OP", "XRP")


def load_daily(path: Path) -> pd.DataFrame:
    """Дневные свечи из feather freqtrade."""
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date").sort_index()
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def build(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Таблица пара × год × месяц и дневная таблица для окна Рождества."""
    rows: list[dict] = []
    xmas: list[dict] = []
    for f in sorted(data_dir.glob("*_USDT-1d.feather")):
        pair = f.name.split("_")[0]
        pair = "1000SHIB" if pair == "SHIB" else pair
        df = load_daily(f)
        if df.empty:
            continue
        df["lr"] = np.log(df["close"]).diff()
        df["rng"] = (df["high"] / df["low"] - 1.0) * 100.0
        df["turn"] = df["volume"] * df["close"]
        for (y, m), g in df.groupby([df.index.year, df.index.month]):
            if len(g) < MIN_DAYS:
                continue
            rows.append({"pair": pair, "year": int(y), "month": int(m), "rv": float(g.lr.std(ddof=1) * np.sqrt(365.0) * 100.0),
                         "rng": float(g.rng.mean()), "turn": float(g.turn.mean()), "ret": float((g.close.iloc[-1] / g.open.iloc[0] - 1.0) * 100.0)})
        # Рождество: 1–24 декабря против 25 декабря – 5 января
        for y in sorted(set(df.index.year)):
            a = df[(df.index >= pd.Timestamp(y, 12, 1, tz="UTC")) & (df.index < pd.Timestamp(y, 12, 25, tz="UTC"))]
            b = df[(df.index >= pd.Timestamp(y, 12, 25, tz="UTC")) & (df.index < pd.Timestamp(y + 1, 1, 6, tz="UTC"))]
            if len(a) >= 20 and len(b) >= 10:
                xmas.append({"pair": pair, "year": int(y), "rng": float(b.rng.mean() / a.rng.mean()), "turn": float(b.turn.mean() / a.turn.mean())})
    return pd.DataFrame(rows), pd.DataFrame(xmas)


def md_table(df: pd.DataFrame, fmt: str = "{:.2f}") -> str:
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([df.index.name or ""] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        cells = [v if isinstance(v, str) else ("—" if v is None or not np.isfinite(v) else fmt.format(v)) for v in r]
        out.append("| " + " | ".join([str(idx)] + cells) + " |")
    return "\n".join(out)


def season_index(T: pd.DataFrame, m: str) -> pd.DataFrame:
    """Индекс месяца к среднему полного года той же пары."""
    full = T.groupby(["pair", "year"]).filter(lambda g: len(g) == 12).copy()
    full["idx"] = full[m] / full.groupby(["pair", "year"])[m].transform("mean")
    return full


def year_month_panel(I: pd.DataFrame, title: str) -> tuple[str, pd.DataFrame]:
    """Панель: медиана индекса по парам, год × месяц, + сводные строки."""
    p = I.pivot_table(index="year", columns="month", values="idx", aggfunc="median").reindex(columns=range(1, 13))
    body = p.copy()
    s = pd.DataFrame({"медиана по годам": body.median(), "лет с индексом > 1": (body > 1.0).sum().astype(float), "лет всего": body.notna().sum().astype(float)}).T
    out = pd.concat([body, s]); out.columns = list(MONTHS); out.index.name = title
    return md_table(out), body


def window_ratios(T: pd.DataFrame, m: str) -> pd.DataFrame:
    """Отношения окон внутри года пары (окно считается, если все его месяцы есть)."""
    rows: list[dict] = []
    for (pair, y), g in T.groupby(["pair", "year"]):
        v = g.set_index("month")[m]
        w = {k: float(v.reindex(list(ms)).mean()) if v.reindex(list(ms)).notna().all() else np.nan for k, ms in WINDOWS.items()}
        rows.append({"pair": pair, "year": int(y), **{name: (w[a] / w[b] if np.isfinite(w[a]) and np.isfinite(w[b]) and w[b] > 0 else np.nan) for a, b, name in RATIOS}})
    return pd.DataFrame(rows)


def friedman(body: pd.DataFrame) -> str:
    """Критерий Фридмана: годы — блоки, месяцы — обработки (панельная медиана индекса)."""
    try:
        from scipy.stats import friedmanchisquare
        x = body.dropna()
        st, p = friedmanchisquare(*[x[c].to_numpy(float) for c in x.columns])
        return f"Критерий Фридмана (годы — блоки, {len(x)} лет × 12 месяцев): χ² = {st:.1f}, p = {p:.3f}"
    except Exception as e:  # noqa: BLE001
        return f"Критерий Фридмана не посчитан: {e}"


def pnl_months(P: pd.DataFrame, title: str) -> list[str]:
    """PnL по месяцам закрытия сделки: год × месяц Σ и сводка."""
    md: list[str] = []
    t = P.pivot_table(index="year", columns="month", values="pnl", aggfunc="sum").reindex(columns=range(1, 13))
    n = P.pivot_table(index="year", columns="month", values="pnl", aggfunc="count").reindex(columns=range(1, 13))
    s = pd.DataFrame({"Σ все годы": t.sum(), "лет в плюсе": (t > 0).sum().astype(float), "лет всего": t.notna().sum().astype(float),
                      "сделок": n.sum(), "на сделку": t.sum() / n.sum()}).T
    out = pd.concat([t, s]); out.columns = list(MONTHS); out.index.name = title
    md.append(md_table(out, "{:+.0f}") + "\n")
    return md


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="/freqtrade/season_data/binance")
    ap.add_argument("--dir", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    d = Path(a.dir)
    T, X = build(Path(a.data))
    T = T[T.year >= 2018]
    T.to_csv(d / "market_months.csv", index=False)
    md: list[str] = ["# Календарная сезонность по месяцам: рынок (spot, дневки, 2018–2026) и бэктесты\n"]

    md.append(f"## S1. Сезонный индекс месяца (значение / среднее своего года), панель — медиана по парам (пар {T.pair.nunique()}, полные годы)\n")
    bodies: dict[str, pd.DataFrame] = {}
    for m, title in (("rv", "rv — волатильность"), ("rng", "rng — дневной размах"), ("turn", "turn — оборот в USDT")):
        txt, body = year_month_panel(season_index(T, m), title)
        bodies[m] = body
        md.append(txt + "\n\n" + friedman(body) + "\n")

    md.append("## S2. BTC отдельно: сезонный индекс по месяцам\n")
    for m, title in (("rv", "BTC · rv"), ("turn", "BTC · оборот")):
        txt, _ = year_month_panel(season_index(T[T.pair == "BTC"], m), title)
        md.append(txt + "\n")

    md.append("## S3. Окна гипотезы: отношение средних внутри года пары; панель — медиана по парам и доля пар с отношением > 1\n")
    W: dict[str, pd.DataFrame] = {}
    for m, title in (("rv", "волатильность"), ("turn", "оборот")):
        R = window_ratios(T, m); W[m] = R
        med = R.groupby("year")[[r[2] for r in RATIOS]].median()
        shr = R.groupby("year")[[r[2] for r in RATIOS]].agg(lambda s: 100.0 * (s.dropna() > 1.0).mean() if s.notna().any() else np.nan)
        cell = pd.DataFrame({c: [f"{med.loc[y, c]:.2f} · {shr.loc[y, c]:.0f} %" if np.isfinite(med.loc[y, c]) else "—" for y in med.index] for c in med.columns}, index=med.index)
        cell.loc["лет с медианой > 1"] = [f"{int((med[c] > 1.0).sum())} из {int(med[c].notna().sum())}" for c in med.columns]
        cell.index.name = f"{title}: медиана отношения · доля пар > 1"
        md.append(md_table(cell) + "\n")

    md.append("## S4. По парам: отношение окон, медиана по годам · лет с отношением > 1 (волатильность)\n")
    R = W["rv"]
    rows = {}
    for pair, g in R.groupby("pair"):
        rows[pair] = {name: (f"{g[name].median():.2f} · {int((g[name] > 1.0).sum())} из {int(g[name].notna().sum())}" if g[name].notna().any() else "—") for _, _, name in RATIOS}
        rows[pair]["dry"] = "да" if pair in DRY_PAIRS else ""
    t = pd.DataFrame(rows).T.sort_values("dry", ascending=False); t.index.name = "пара"
    md.append(md_table(t) + "\n")

    md.append("## S5. Рождество: 25 декабря – 5 января против 1–24 декабря (отношение, панель — медиана по парам)\n")
    x = X[X.year >= 2017].groupby("year").agg(размах=("rng", "median"), оборот=("turn", "median"), пар=("pair", "size"))
    x.index.name = "год (декабрь)"
    md.append(md_table(x) + "\n")

    md.append("## S6. Бэктесты: PnL по месяцу закрытия сделки, Σ USDT\n")
    B = pd.read_csv(d / "bt_trades_bots.csv")
    for bot, g in B.groupby("bot"):
        md += pnl_months(g, f"{bot}: год \\ месяц")
    P = pd.read_csv(d / "bt_trades_panel_base.csv")
    md += pnl_months(P, "панель 32 баз 2h: год \\ месяц")
    g = P.groupby(["pair", "year", "month"]).pnl.sum().reset_index()
    up = (g.assign(up=g.pnl > 0).pivot_table(index="year", columns="month", values="up", aggfunc="mean") * 100.0).reindex(columns=range(1, 13))
    s = pd.DataFrame({"медиана по годам": up.median(), "лет с долей > 50 %": (up > 50.0).sum().astype(float)}).T
    out = pd.concat([up, s]); out.columns = list(MONTHS); out.index.name = "панель: доля пар в плюсе за месяц, %"
    md.append(md_table(out, "{:.0f}") + "\n")
    # окна в деньгах: на сделку
    P["win"] = np.select([P.month == 1, P.month.between(2, 5), P.month.between(6, 8), P.month.between(9, 10), P.month.between(11, 12)],
                         ["янв", "фев–май", "июн–авг", "сен–окт", "ноя–дек"], default="?")
    w = P.groupby(["year", "win"]).pnl.agg(["sum", "size", "mean"]).reset_index()
    cell = w.pivot(index="year", columns="win", values="sum").reindex(columns=["янв", "фев–май", "июн–авг", "сен–окт", "ноя–дек"])
    per = w.pivot(index="year", columns="win", values="mean").reindex(columns=cell.columns)
    o = pd.DataFrame({c: [f"{cell.loc[y, c]:+.0f} · {per.loc[y, c]:+.2f}" if np.isfinite(cell.loc[y, c]) else "—" for y in cell.index] for c in cell.columns}, index=cell.index)
    o.loc["лет в плюсе"] = [f"{int((cell[c] > 0).sum())} из {int(cell[c].notna().sum())}" for c in cell.columns]
    tot = P.groupby("win").pnl.agg(["sum", "size", "mean"]).reindex(cell.columns)
    o.loc["все годы: на сделку"] = [f"{tot.loc[c, 'mean']:+.2f} (N {int(tot.loc[c, 'size'])})" for c in cell.columns]
    o.index.name = "панель баз: окно → Σ USDT · на сделку"
    md.append(md_table(o) + "\n")

    (d / "months.md").write_text("\n".join(md), encoding="utf-8")
    print(f"месяцев пара×год {len(T)}; → {d / 'months.md'}")


if __name__ == "__main__":
    main()
