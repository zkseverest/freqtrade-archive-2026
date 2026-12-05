"""
Глубокий разбор сырых сделок из экспорта бэктеста (Ч2 §4.8, пункт 2 задания 2026-08-17).

Что считает по каждому результату:
  • серии: P(убыток | предыдущая убыточна) против безусловной, длины серий, макс. серия
  • длительность: победители против проигравших (часы), по причинам выхода
  • календарь: день недели входа × WR/PnL (диагностика; время ЗАПРЕЩЕНО как признак модели)
  • помесячно: PnL, худшие месяцы, подряд идущие убыточные месяцы
  • long/short по годам · паузы между сделками

Запуск: python3 analytics/runs/_trades_deep.py <результат1> [<результат2> ...]
где <результат> — basename zip в user-data-ai/backtest_results (без .zip)
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

BTDIR = Path("/home/dev/trade/user-data-ai/backtest_results")
DOW = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def load(name: str) -> pd.DataFrame:
    """Сделки одного результата → DataFrame, отсортированный по времени входа."""
    with zipfile.ZipFile(BTDIR / f"{name}.zip") as z:
        inner = [n for n in z.namelist() if n.endswith(".json") and "config" not in n]
        data = json.loads(z.read(inner[0]))
    strat = next(iter(data["strategy"].values()))
    t = pd.DataFrame(strat["trades"])
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    t["close_date"] = pd.to_datetime(t["close_date"], utc=True)
    t["win"] = t["profit_abs"] > 0
    t["dur_h"] = (t["close_date"] - t["open_date"]).dt.total_seconds() / 3600
    return t.sort_values("open_date").reset_index(drop=True)


def streaks(w: np.ndarray) -> dict:
    """Серии убытков: условная вероятность и длины."""
    loss = ~w
    p_loss = loss.mean()
    after_loss = loss[1:][loss[:-1]]
    p_ll = after_loss.mean() if len(after_loss) else float("nan")
    runs, cur = [], 0
    for x in loss:
        cur = cur + 1 if x else 0
        if cur:
            runs.append(cur)
    max_streak = max(runs) if runs else 0
    # перестановочный тест на кластеризацию: p_ll в 2000 перемешиваниях
    rng = np.random.default_rng(0)
    null = []
    for _ in range(2000):
        s = rng.permutation(loss)
        a = s[1:][s[:-1]]
        null.append(a.mean() if len(a) else np.nan)
    p_val = float(np.mean(np.asarray(null) >= p_ll))
    return dict(p_loss=p_loss, p_ll=p_ll, max_streak=max_streak, p_perm=p_val)


def report(name: str, label: str) -> None:
    t = load(name)
    n = len(t)
    print(f"\n{'='*98}\n{label}  ·  {name}  ·  сделок {n}, "
          f"{t.open_date.min().date()} → {t.close_date.max().date()}")
    s = streaks(t.win.to_numpy())
    print(f"\nСЕРИИ: P(убыток)={s['p_loss']:.2f} · P(убыток|убыток)={s['p_ll']:.2f} · "
          f"макс серия {s['max_streak']} · перм. p-value кластеризации {s['p_perm']:.3f}"
          f"{'  ← КЛАСТЕР' if s['p_perm'] < 0.05 else '  (кластеризация не доказана)'}")

    print("\nДЛИТЕЛЬНОСТЬ, часов:")
    for grp, d in [("победители", t[t.win]), ("проигравшие", t[~t.win])]:
        print(f"  {grp:12s} N={len(d):3d} · средняя {d.dur_h.mean():6.1f} · медиана {d.dur_h.median():6.1f}")
    print("  по причинам выхода:")
    for r, d in t.groupby("exit_reason"):
        print(f"    {r:22s} N={len(d):3d} · PnL {d.profit_abs.sum():+8.2f} · "
              f"WR {100*d.win.mean():4.1f}% · медиана {d.dur_h.median():5.1f}ч")

    print("\nДЕНЬ НЕДЕЛИ ВХОДА (диагностика — время запрещено как признак):")
    t["dow"] = t.open_date.dt.dayofweek
    for d_i, d in t.groupby("dow"):
        print(f"  {DOW[d_i]} N={len(d):3d} · PnL {d.profit_abs.sum():+8.2f} · WR {100*d.win.mean():4.1f}%")

    m = t.set_index("open_date").profit_abs.resample("ME").sum()
    m = m[m != 0]
    neg = (m < 0)
    max_neg = max((len(list(g)) for k, g in __import__("itertools").groupby(neg) if k), default=0)
    print(f"\nПОМЕСЯЧНО: месяцев с сделками {len(m)} · в минусе {int(neg.sum())} "
          f"({100*neg.mean():.0f}%) · подряд убыточных максимум {max_neg}")
    print("  худшие 5:", " · ".join(f"{i.strftime('%Y-%m')} {v:+.1f}" for i, v in m.nsmallest(5).items()))
    print("  лучшие 5:", " · ".join(f"{i.strftime('%Y-%m')} {v:+.1f}" for i, v in m.nlargest(5).items()))

    print("\nLONG/SHORT по годам:")
    t["year"] = t.open_date.dt.year
    for y, d in t.groupby("year"):
        L, S = d[~d.is_short], d[d.is_short]
        print(f"  {y}: long N={len(L):3d} {L.profit_abs.sum():+8.2f} (WR {100*L.win.mean() if len(L) else 0:4.1f}%) · "
              f"short N={len(S):3d} {S.profit_abs.sum():+8.2f} (WR {100*S.win.mean() if len(S) else 0:4.1f}%)")

    gap = t.open_date.diff().dt.total_seconds().div(86400).dropna()
    print(f"\nПАУЗЫ между входами, дней: медиана {gap.median():.1f} · p90 {gap.quantile(0.9):.1f} · макс {gap.max():.0f}")


if __name__ == "__main__":
    args = sys.argv[1:]
    for spec in args:
        nm, _, lb = spec.partition("=")
        report(nm, lb or nm)
