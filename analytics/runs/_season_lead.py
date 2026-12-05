#!/usr/bin/env python3
"""Опережающая проверка: предсказывают ли метрики «активности», известные НА ДАТУ НАЧАЛА квартала, (1) активность рынка
в наступающем квартале и (2) квартальный PnL трендследящей базы 2h (запрос пользователя 21.09.2026).

Отличие от `_season_link.py`: там метрика рынка и PnL — одного и того же квартала (связь одновременная); здесь все
предикторы считаются по дневным свечам СТРОГО ДО первого дня квартала (последний бар — день накануне), цель — квартал после.

Предикторы (дневки spot Binance, `data_season`):
  rv30, rv90, rv365 — реализованная волатильность за 30 / 90 / 365 дней, % годовых
  vreg              — режим волатильности rv30 / rv365            (флаг ①: ≥ 1.0)
  volr              — оборот в USDT: среднее 30 дн / среднее 365 дн (флаг ②: ≥ 1.0)
  er30, er90        — коэффициент эффективности Кауфмана за 30 / 90 дней
  absret30, absret90 — |ход| за 30 / 90 дней, %
  r2btc90           — R² дневных лог-доходностей к BTC за 90 дней
Флаг ③ (ΔOI за 30 дней) не проверяется: Binance отдаёт историю открытого интереса только за 30 дней.

Цели: рынок следующего квартала (rv, swing, absret из `market_quarters.csv`) и PnL базы пары (`bt_trades_panel_base.csv`).
Три среза ранговой связи: все наблюдения; внутри пары («когда этой паре лучше»); внутри квартала между парами
(«какую пару выбрать в этом квартале» — медиана ρ по кварталам и доля кварталов с ρ > 0).

Запуск (VPS-2, docker):
  python3 /freqtrade/analytics/runs/_season_lead.py --data /freqtrade/season_data/binance --dir /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

PRED: tuple[tuple[str, str], ...] = (
    ("rv30", "волатильность 30 дн"), ("rv90", "волатильность 90 дн"), ("rv365", "волатильность 365 дн"),
    ("vreg", "режим rv30 / rv365"), ("volr", "оборот 30 / 365 дн"), ("er30", "эффективность 30 дн"), ("er90", "эффективность 90 дн"),
    ("absret30", "|ход| 30 дн"), ("absret90", "|ход| 90 дн"), ("r2btc90", "R² к BTC 90 дн"))
MIN_HIST: int = 120          # минимум дневных баров до начала квартала
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)


def load_daily(path: Path) -> pd.DataFrame:
    """Дневные свечи из feather freqtrade."""
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date").sort_index()
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def rv(lr: np.ndarray) -> float:
    """Реализованная волатильность, % годовых."""
    return float(np.std(lr, ddof=1) * np.sqrt(365.0) * 100.0) if len(lr) > 5 else np.nan


def er(c: np.ndarray) -> float:
    """Коэффициент эффективности Кауфмана."""
    path = float(np.abs(np.diff(c)).sum())
    return float(abs(c[-1] - c[0]) / path) if path > 0 else np.nan


def predictors(df: pd.DataFrame, btc_lr: pd.Series, start: pd.Timestamp) -> dict[str, float] | None:
    """Метрики по барам строго до `start` (первый день квартала)."""
    h = df[df.index < start]
    if len(h) < MIN_HIST:
        return None
    c = h["close"].to_numpy(float)
    lr = np.diff(np.log(c))
    qv = (h["volume"] * h["close"]).to_numpy(float)
    r365 = rv(lr[-365:])
    own = pd.Series(lr[-90:], index=h.index[-90:])
    j = pd.concat([own, btc_lr.reindex(own.index)], axis=1).dropna()
    rho = float(j.iloc[:, 0].corr(j.iloc[:, 1])) if len(j) >= 60 else np.nan
    v365 = float(np.mean(qv[-365:]))
    return {"rv30": rv(lr[-30:]), "rv90": rv(lr[-90:]), "rv365": r365,
            "vreg": rv(lr[-30:]) / r365 if r365 and np.isfinite(r365) else np.nan,
            "volr": float(np.mean(qv[-30:]) / v365) if v365 > 0 else np.nan,
            "er30": er(c[-31:]), "er90": er(c[-91:]),
            "absret30": float(abs(c[-1] / c[-31] - 1.0) * 100.0), "absret90": float(abs(c[-1] / c[-91] - 1.0) * 100.0),
            "r2btc90": rho * rho if np.isfinite(rho) else np.nan, "hist_days": float(len(h))}


def build_pred(data_dir: Path) -> pd.DataFrame:
    """Таблица пара × год × квартал с предикторами на дату начала квартала."""
    btc = load_daily(data_dir / "BTC_USDT-1d.feather")
    btc_lr = np.log(btc["close"]).diff()
    rows: list[dict] = []
    for f in sorted(data_dir.glob("*_USDT-1d.feather")):
        pair = f.name.split("_")[0]
        pair = "1000SHIB" if pair == "SHIB" else pair
        df = load_daily(f)
        if df.empty:
            continue
        for y in range(2018, 2027):
            for qn in (1, 2, 3, 4):
                start = pd.Timestamp(year=y, month=3 * qn - 2, day=1, tz="UTC")
                if start > df.index[-1]:
                    continue
                p = predictors(df, btc_lr, start)
                if p is not None:
                    rows.append({"pair": pair, "year": y, "q": qn, **p})
    return pd.DataFrame(rows)


def md_table(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([df.index.name or ""] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        out.append("| " + " | ".join([str(idx)] + [str(v) for v in r]) + " |")
    return "\n".join(out)


def spearman(a: pd.Series, b: pd.Series) -> float:
    return float(a.rank().corr(b.rank()))


def three_cuts(J: pd.DataFrame, m: str, tgt: str) -> dict[str, str]:
    """Ранговая связь предиктора с целью: все наблюдения / внутри пары / внутри квартала между парами."""
    x = J[[m, tgt, "pair", "year", "q"]].dropna()
    rk = x.assign(a=x.groupby("pair")[m].rank(pct=True), b=x.groupby("pair")[tgt].rank(pct=True))
    per_pair = x.groupby("pair").apply(lambda t: spearman(t[m], t[tgt]) if len(t) >= 8 else np.nan).dropna()
    per_q = x.groupby(["year", "q"]).apply(lambda t: spearman(t[m], t[tgt]) if len(t) >= 10 else np.nan).dropna()
    return {"N": str(len(x)), "все": f"{spearman(x[m], x[tgt]):+.2f}", "внутри пары": f"{float(rk.a.corr(rk.b)):+.2f}",
            "пар с ρ > 0": f"{int((per_pair > 0).sum())} из {len(per_pair)}",
            "между парами: медиана ρ по кварталам": f"{per_q.median():+.2f}",
            "кварталов с ρ > 0": f"{int((per_q > 0).sum())} из {len(per_q)}"}


def terciles(J: pd.DataFrame, m: str, tgt: str, how: str) -> pd.DataFrame:
    """Терцили предиктора (внутри пары либо внутри квартала) → цель следующего квартала."""
    x = J[[m, tgt, "pair", "year", "q"]].dropna().copy()
    key = ["pair"] if how == "pair" else ["year", "q"]
    x = x.groupby(key).filter(lambda t: len(t) >= 6)
    x["terc"] = x.groupby(key)[m].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["низкий", "средний", "высокий"]))
    r = x.groupby("terc", observed=True).agg(наблюдений=(tgt, "size"), среднее=(tgt, "mean"), медиана=(tgt, "median"),
                                             доля_в_плюсе=(tgt, lambda s: 100 * (s > 0).mean())).round(1)
    return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="/freqtrade/season_data/binance")
    ap.add_argument("--dir", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    d = Path(a.dir)
    X = build_pred(Path(a.data))
    X["f1"] = (X.vreg >= 1.0).astype(int)
    X["f2"] = (X.volr >= 1.0).astype(int)
    X["nflags"] = X.f1 + X.f2
    X["dir"] = (X.er30 >= 0.30).astype(int)
    X.to_csv(d / "lead_predictors.csv", index=False)

    M = pd.read_csv(d / "market_quarters.csv")
    M["absret"] = M.ret.abs()
    P = pd.read_csv(d / "bt_trades_panel_base.csv")
    G = P.groupby(["pair", "year", "q"]).agg(pnl=("pnl", "sum"), n=("pnl", "size")).reset_index()
    JM = X.merge(M[["pair", "year", "q", "rv", "swing", "absret", "er"]], on=["pair", "year", "q"], how="inner")
    JP = X.merge(G, on=["pair", "year", "q"], how="inner")
    md: list[str] = ["# Опережающая проверка метрик активности (предикторы — на дату начала квартала)\n"]

    # --- уровень 1: активность рынка в наступающем квартале
    md.append(f"## A1. Предиктор → рынок следующего квартала (пар {JM.pair.nunique()}, наблюдений {len(JM)}, 2018–2026)\n")
    for tgt, title in (("rv", "волатильность квартала"), ("swing", "крупнейшее направленное движение квартала"), ("absret", "|ход квартала|")):
        t = pd.DataFrame({f"{m} — {name}": three_cuts(JM, m, tgt) for m, name in PRED}).T
        t.index.name = f"цель: {tgt} — {title}"
        md.append(md_table(t) + "\n")

    # --- уровень 2: PnL базы в наступающем квартале
    md.append(f"## A2. Предиктор → PnL базы 2h в следующем квартале (пар {JP.pair.nunique()}, наблюдений {len(JP)}, 2021–2026)\n")
    t = pd.DataFrame({f"{m} — {name}": three_cuts(JP, m, "pnl") for m, name in PRED}).T
    t.index.name = "цель: PnL квартала, USDT"
    md.append(md_table(t) + "\n")
    for label, sub in (("годы отбора баз 2022–2025", JP[JP.year.isin(IS_YEARS)]), ("вне отбора: 2021 и 2026", JP[~JP.year.isin(IS_YEARS)])):
        t = pd.DataFrame({f"{m} — {name}": three_cuts(sub, m, "pnl") for m, name in PRED}).T
        t.index.name = f"цель: PnL квартала · {label}"
        md.append(md_table(t) + "\n")

    md.append("## A3. Терцили предиктора → PnL следующего квартала\n")
    for m, name in (("rv30", "волатильность 30 дн"), ("rv90", "волатильность 90 дн"), ("vreg", "режим rv30 / rv365"), ("volr", "оборот 30 / 365 дн"), ("er30", "эффективность 30 дн")):
        for how, hname in (("pair", "терцили внутри пары"), ("quarter", "терцили внутри квартала между парами")):
            r = terciles(JP, m, "pnl", how); r.index.name = f"{m} — {name} · {hname}"
            md.append(md_table(r) + "\n")

    # --- флаги и сетка 2 × 2
    md.append("## A4. Флаги активности ① vreg ≥ 1, ② volr ≥ 1 и направленность er30 ≥ 0.30 → следующий квартал\n")
    for J, tgts, title in ((JM, ("rv", "swing"), "рынок"), (JP, ("pnl",), "PnL базы")):
        for tgt in tgts:
            r = J.groupby("nflags").agg(наблюдений=(tgt, "size"), среднее=(tgt, "mean"), медиана=(tgt, "median"), доля_в_плюсе=(tgt, lambda s: 100 * (s > 0).mean())).round(1)
            r.index.name = f"{title}: {tgt} по числу флагов (0–2)"
            md.append(md_table(r) + "\n")
    g = JP.assign(act=np.where(JP.nflags == 2, "активна", "не активна"), dr=np.where(JP.dir == 1, "направлена", "без направления"))
    r = g.groupby(["act", "dr"]).agg(наблюдений=("pnl", "size"), средний_PnL=("pnl", "mean"), медиана_PnL=("pnl", "median"),
                                     доля_в_плюсе=("pnl", lambda s: 100 * (s > 0).mean()), сделок=("n", "mean")).round(1)
    r.index = [f"{i[0]} · {i[1]}" for i in r.index]; r.index.name = "сетка 2 × 2 → PnL следующего квартала"
    md.append(md_table(r) + "\n")

    # --- по парам: кварталы «оба флага» против остальных
    md.append("## A5. По парам: PnL квартала после «оба флага» против остальных кварталов (USDT)\n")
    rows = {}
    for pair, t in JP.groupby("pair"):
        on, off = t[t.nflags == 2], t[t.nflags < 2]
        hi, lo = t[t.rv30 >= t.rv30.median()], t[t.rv30 < t.rv30.median()]
        rows[pair] = {"кварталов": len(t), "оба флага: N": len(on), "Σ": f"{on.pnl.sum():+.0f}", "на квартал": f"{on.pnl.mean():+.0f}" if len(on) else "—",
                      "остальные: N": len(off), "Σ ": f"{off.pnl.sum():+.0f}", "на квартал ": f"{off.pnl.mean():+.0f}" if len(off) else "—",
                      "Δ на квартал": f"{on.pnl.mean() - off.pnl.mean():+.0f}" if len(on) and len(off) else "—",
                      "rv30 выше медианы пары: на квартал": f"{hi.pnl.mean():+.0f}", "rv30 ниже: на квартал": f"{lo.pnl.mean():+.0f}",
                      "Δ rv30": f"{hi.pnl.mean() - lo.pnl.mean():+.0f}"}
    t = pd.DataFrame(rows).T; t.index.name = "пара"
    md.append(md_table(t) + "\n")
    dl = pd.Series({k: float(v["Δ rv30"]) for k, v in rows.items()})
    md.append(f"Δ rv30 > 0 у {int((dl > 0).sum())} пар из {len(dl)}.\n")

    (d / "lead.md").write_text("\n".join(md), encoding="utf-8")
    print(f"предикторов строк {len(X)}; рынок {len(JM)}; PnL {len(JP)} → {d / 'lead.md'}")


if __name__ == "__main__":
    main()
