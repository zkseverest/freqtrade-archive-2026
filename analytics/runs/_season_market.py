#!/usr/bin/env python3
"""Сезонность рынка по кварталам (запрос пользователя 21.09.2026): есть ли в 3-м и 4-м кварталах исторически сильные
волатильные и/или направленные движения — на парах dry-run ботов линии MACross (2h/4h) и на панели 32 пар стенда.

Вход: дневные свечи spot Binance (`data_season/binance/*-1d.feather`, с 08.2017 — история длиннее фьючерсной).
На квартал (пара × год × квартал, не меньше 60 дневных баров):
  ret      — ход квартала close/open − 1, %                       (направление)
  rv       — реализованная волатильность: std дневных лог-доходностей × √365, %
  natr     — средний ATR(14) дневной / close, %
  ampl     — размах квартала maxHigh / minLow − 1, %
  swing    — крупнейшее направленное движение внутри квартала: max(макс. рост от минимума, макс. падение от максимума), %
  er       — коэффициент эффективности Кауфмана по дневным close: |close_end − close_start| / Σ|Δclose| (0 — пила, 1 — прямая)
  vr7      — отношение дисперсий: Var(7-дн. лог-доходность, с перекрытием) / (7 × Var(1-дн.)); > 1 — трендовость на недельном
             горизонте, < 1 — возврат к среднему
Выход: CSV + markdown-таблицы (пара × год × квартал; сводки по панели — медианы по парам, без усреднения денег).

Запуск (VPS-2, docker):
  python3 /freqtrade/analytics/runs/_season_market.py --data /freqtrade/season_data/binance --out /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

# пары dry-run ботов линии MACross 2h/4h (реестр agent/portfolio/registry.yaml на 21.09.2026)
DRY_PAIRS: tuple[str, ...] = ("ADA", "AVAX", "DASH", "ATOM", "BNB", "IOTA", "XLM", "ETH", "LTC", "DOT", "SOL", "1INCH", "OP", "XRP")
MIN_DAYS: int = 60
METRICS: tuple[str, ...] = ("ret", "rv", "natr", "ampl", "swing", "er", "vr7")


def load_daily(path: Path) -> pd.DataFrame:
    """Дневные свечи из feather freqtrade."""
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date").sort_index()
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def atr_pct(df: pd.DataFrame, n: int = 14) -> pd.Series:
    """ATR(n) Уайлдера в процентах от close."""
    pc = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean() / df["close"] * 100.0


def quarter_metrics(q: pd.DataFrame, natr: pd.Series) -> dict[str, float]:
    """Метрики одного квартала по дневным барам."""
    c = q["close"].to_numpy(float)
    lr = np.diff(np.log(c))
    ret = (c[-1] / q["open"].iloc[0] - 1.0) * 100.0
    rv = float(np.std(lr, ddof=1) * np.sqrt(365.0) * 100.0)
    ampl = (q["high"].max() / q["low"].min() - 1.0) * 100.0
    run_min = np.minimum.accumulate(c)
    run_max = np.maximum.accumulate(c)
    up = float((c / run_min - 1.0).max() * 100.0)
    dn = float((1.0 - c / run_max).max() * 100.0)
    path = float(np.abs(np.diff(c)).sum())
    er = float(abs(c[-1] - c[0]) / path) if path > 0 else np.nan
    lc = np.log(c)
    r7 = lc[7:] - lc[:-7]
    v1 = float(np.var(lr, ddof=1))
    vr7 = float(np.var(r7, ddof=1) / (7.0 * v1)) if v1 > 0 and len(r7) > 10 else np.nan
    return {"ret": ret, "rv": rv, "natr": float(natr.reindex(q.index).mean()), "ampl": float(ampl),
            "swing": max(up, dn), "swing_dir": 1.0 if up >= dn else -1.0, "er": er, "vr7": vr7, "days": float(len(q))}


def build(data_dir: Path) -> pd.DataFrame:
    """Таблица пара × год × квартал."""
    rows: list[dict] = []
    for f in sorted(data_dir.glob("*_USDT-1d.feather")):
        pair = f.name.split("_")[0]
        pair = "1000SHIB" if pair == "SHIB" else pair
        df = load_daily(f)
        if df.empty:
            continue
        natr = atr_pct(df)
        for (y, qn), q in df.groupby([df.index.year, df.index.quarter]):
            if len(q) < MIN_DAYS:
                continue
            rows.append({"pair": pair, "year": int(y), "q": int(qn), **quarter_metrics(q, natr)})
    return pd.DataFrame(rows)


def md_table(df: pd.DataFrame, fmt: str = "{:.1f}") -> str:
    """DataFrame → markdown (индекс — первая колонка)."""
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([df.index.name or ""] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        cells = [fmt.format(v) if isinstance(v, (int, float, np.floating)) and np.isfinite(v) else ("—" if isinstance(v, (float, np.floating)) else str(v)) for v in r]
        out.append("| " + " | ".join([str(idx)] + cells) + " |")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="/freqtrade/season_data/binance")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    T = build(Path(a.data))
    T.to_csv(out / "market_quarters.csv", index=False)
    T = T[T.year >= 2018]
    md: list[str] = []

    # 1. Панель: медиана по парам, год × квартал
    md.append("## M1. Панель: медиана по парам, год × квартал\n")
    for m, title in (("rv", "реализованная волатильность, % годовых"), ("swing", "крупнейшее направленное движение внутри квартала, %"),
                     ("ret", "ход квартала, %"), ("er", "коэффициент эффективности (×100)"), ("vr7", "отношение дисперсий 7 дн. (×100)")):
        k = 100.0 if m in ("er", "vr7") else 1.0
        p = (T.pivot_table(index="year", columns="q", values=m, aggfunc="median") * k).rename(columns=lambda c: f"Q{c}")
        p["N пар Q4"] = T[T.q == 4].groupby("year").pair.nunique().reindex(p.index)
        md.append(f"**{m} — {title}**\n\n" + md_table(p) + "\n")
    # доля пар с ret > 0 и доля «квартал — самый волатильный в году»
    share_up = (T.assign(up=T.ret > 0).pivot_table(index="year", columns="q", values="up", aggfunc="mean") * 100).rename(columns=lambda c: f"Q{c}")
    md.append("**Доля пар с ростом за квартал, %**\n\n" + md_table(share_up, "{:.0f}") + "\n")

    # 2. Ранг квартала внутри года (по паре): как часто квартал — максимум года по rv / swing / |ret|
    md.append("## M2. Как часто квартал — первый в своём году (по паре; только годы с 4 кварталами)\n")
    full = T.groupby(["pair", "year"]).filter(lambda g: len(g) == 4).copy()
    full["absret"] = full.ret.abs()
    rows = []
    for m in ("rv", "swing", "absret", "er", "vr7"):
        full[f"rk_{m}"] = full.groupby(["pair", "year"])[m].rank(ascending=False, method="min")
        rows.append(pd.Series({f"Q{qn}": float((full[full.q == qn][f"rk_{m}"] == 1).mean() * 100) for qn in (1, 2, 3, 4)}, name=m))
    top = pd.DataFrame(rows); top.index.name = "метрика (доля пар×лет, где квартал — максимум года, %; случайно = 25)"
    md.append(md_table(top, "{:.0f}") + f"\n\nпар×лет в расчёте: {len(full) // 4}\n")
    # то же по годам для Q3 и Q4 (rv и swing)
    for qn in (3, 4):
        r = pd.DataFrame({m: full[full.q == qn].groupby("year")[f"rk_{m}"].apply(lambda s: float((s == 1).mean() * 100)) for m in ("rv", "swing", "absret")})
        r.index.name = f"Q{qn}: доля пар, у которых квартал — максимум года, %"
        md.append(md_table(r, "{:.0f}") + "\n")

    # 3. По парам: медиана по годам на квартал (rv, swing, |ret|, er) + число лет
    md.append("## M3. По парам: медиана по годам на квартал\n")
    T["absret"] = T.ret.abs()
    for m, title in (("rv", "волатильность, % годовых"), ("swing", "крупнейшее направленное движение, %"), ("absret", "|ход квартала|, %"), ("er", "коэффициент эффективности ×100")):
        k = 100.0 if m == "er" else 1.0
        p = (T.pivot_table(index="pair", columns="q", values=m, aggfunc="median") * k).rename(columns=lambda c: f"Q{c}")
        p["лет Q4"] = T[T.q == 4].groupby("pair").year.nunique().reindex(p.index)
        p["dry"] = ["да" if x in DRY_PAIRS else "" for x in p.index]
        p = p.sort_values(["dry", "Q4"], ascending=[False, False])
        md.append(f"**{m} — {title}**\n\n" + md_table(p) + "\n")

    # 4. Пары dry-run: полная таблица Q3 и Q4 по годам (ret / rv / swing со знаком)
    md.append("## M4. Пары dry-run: Q3 и Q4 по годам\n")
    T["swing_s"] = T.swing * T.swing_dir
    for qn in (3, 4):
        for m, title in (("ret", "ход квартала, %"), ("rv", "волатильность, % годовых"), ("swing_s", "крупнейшее движение внутри квартала, % (знак — направление)"), ("er", "коэффициент эффективности ×100")):
            k = 100.0 if m == "er" else 1.0
            p = T[(T.q == qn) & T.pair.isin(DRY_PAIRS)].pivot_table(index="pair", columns="year", values=m) * k
            p = p.reindex([x for x in DRY_PAIRS if x in p.index])
            md.append(f"**Q{qn} · {m} — {title}**\n\n" + md_table(p) + "\n")
    # 5. Панель 32 пар: Q4 по годам (ret, rv, swing)
    md.append("## M5. Вся панель: Q3 и Q4 по годам\n")
    for qn in (3, 4):
        for m, title in (("ret", "ход квартала, %"), ("rv", "волатильность, % годовых"), ("swing_s", "крупнейшее движение, % со знаком")):
            p = T[T.q == qn].pivot_table(index="pair", columns="year", values=m)
            md.append(f"**Q{qn} · {m} — {title}**\n\n" + md_table(p) + "\n")
    (out / "market_quarters.md").write_text("\n".join(md), encoding="utf-8")
    print(f"пар {T.pair.nunique()}, строк {len(T)}, годы {T.year.min()}–{T.year.max()} → {out}")


if __name__ == "__main__":
    main()
