#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §15.2 — блок S (офлайн, по zip, без прогонов): S1 длительность сделок по типам выхода, S2 бар наступления MAE / MFE внутри сделки по 1h.

Объекты — zip регрессий v2 (2026 = январь–сентябрь): база `t4v2r_op_base` (2023–2026), A `t4v2r_op_tp24`, A C1 `t4v2r_op_C1`, К3-вариант `t4v2r_op_k3` (2023–2026),
×2/×0.25 `t4v2r_op_C3` (ML: 2024–2026). Причина выхода — как в zip (`stop_loss`, `trailing_stop_loss`, `take_profit`, `time_barrier`, `force_exit`).
S1: длительность = (выход − вход) в барах 2h и часах; p25 / p50 / p75 / p80 / p90; корзины по 6 баров (12 ч); доли выходов до 6 / 12 / 18 / 24 / 36 баров; лонг / шорт.
S2: по 1h-свечам [вход, выход) — час максимального хода против позиции (MAE) и в плюс (MFE) от цены первой ноги; переводится в бары 2h (час ÷ 2);
    p50 / p80 по типам выхода и годам; доля сделок, у которых MAE достигнут до 6 / 12 / 18 / 36 баров (12 / 24 / 36 / 72 ч). Без свечей внутри (выход в часе входа) — час 0.
Выход: `analytics/runs/m2h/t4v4/s12.md` (таблицы), `s12_trades.csv` (сделки). Печать — короткая сводка.
Запуск (docker VPS-2, PYTHONPATH не нужен): python /freqtrade/analytics/runs/_m2h_t4v4_s12.py
"""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZD = Path("/freqtrade/backtest_results/m2h/m2h")
DATA = Path("/freqtrade/user_data/data/binance/futures")
OUT = Path("/freqtrade/analytics/runs/m2h/t4v4")
OBJ = {"база": ("t4v2r_op_base", (2023, 2024, 2025, 2026)), "К3-вариант (докупка 0.35/3 + ×2/×0.5)": ("t4v2r_op_k3", (2023, 2024, 2025, 2026)),
       "A": ("t4v2r_op_tp24", (2024, 2025, 2026)), "A C1": ("t4v2r_op_C1", (2024, 2025, 2026)), "×2/×0.25 (C3)": ("t4v2r_op_C3", (2024, 2025, 2026))}
CUT = (6, 12, 18, 24, 36)
MAE_CUT = (6, 12, 18, 36)
Q = (25, 50, 75, 80, 90)


def zip_trades(cfg: str, y: int) -> list[dict]:
    with zipfile.ZipFile(ZD / f"{cfg}_{y}.zip") as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [t for s in d["strategy"].values() for t in s["trades"]]


def load_1h() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    d1 = pd.read_feather(DATA / "OP_USDT_USDT-1h-futures.feather")
    d1["date"] = pd.to_datetime(d1["date"], utc=True)
    d1 = d1.drop_duplicates("date").sort_values("date")
    t = ((d1["date"] - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(milliseconds=1)).to_numpy(np.int64)
    return t, d1["high"].to_numpy(float), d1["low"].to_numpy(float)


def excursion_hours(t1: np.ndarray, h1: np.ndarray, l1: np.ndarray, o: int, c: int, short: bool, e: float) -> tuple[int, int, float, float]:
    """Час (от входа) максимальной просадки и максимального хода в плюс по 1h-свечам [вход, выход); величины — в % цены входа."""
    k0, k1 = int(np.searchsorted(t1, o)), int(np.searchsorted(t1, c))
    if k1 <= k0:
        return 0, 0, 0.0, 0.0
    hi, lo = h1[k0:k1], l1[k0:k1]
    if short:
        adv, fav = hi - e, e - lo
    else:
        adv, fav = e - lo, hi - e
    return int(np.argmax(adv)), int(np.argmax(fav)), float(max(adv.max(), 0) / e * 100), float(max(fav.max(), 0) / e * 100)


def qs(x: pd.Series) -> str:
    return " / ".join(f"{np.percentile(x, q):.1f}" for q in Q) if len(x) else "—"


def main() -> None:
    t1, h1, l1 = load_1h()
    rows = []
    for obj, (cfg, years) in OBJ.items():
        for y in years:
            for t in zip_trades(cfg, y):
                o, c = int(t["open_timestamp"]), int(t["close_timestamp"])
                ords = sorted([x for x in (t.get("orders") or []) if x.get("ft_is_entry") and x.get("order_filled_timestamp")], key=lambda x: x["order_filled_timestamp"])
                e = float(ords[0].get("safe_price") or ords[0].get("average") or t["open_rate"]) if ords else float(t["open_rate"])
                hm, hf, mae, mfe = excursion_hours(t1, h1, l1, o, c, bool(t["is_short"]), e)
                rows.append({"obj": obj, "cfg": cfg, "year": y, "side": "шорт" if t["is_short"] else "лонг", "exit": t["exit_reason"], "usdt": float(t["profit_abs"]),
                             "bars": (c - o) / 7_200_000, "hours": (c - o) / 3_600_000, "mae_bar": hm / 2, "mfe_bar": hf / 2, "mae_pct": mae, "mfe_pct": mfe})
    df = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT / "s12_trades.csv", index=False)
    md = ["# v4 блок S — S1 / S2 (OP, zip регрессий v2, 2026 = январь–сентябрь)\n",
          "Длительность — в барах 2h (×2 = часы). Квантили p25 / p50 / p75 / p80 / p90.\n"]
    # S1
    md.append("## S1. Длительность сделок по типам выхода\n")
    md.append("| объект | выход | N | Σ USDT | p25 / p50 / p75 / p80 / p90 (бары 2h) | до 6 / 12 / 18 / 24 / 36 баров, % | лонг p50 · шорт p50 |")
    md.append("|---|---|---|---|---|---|---|")
    for obj in OBJ:
        for ex, g in df[df.obj == obj].groupby("exit"):
            sh = " / ".join(f"{(g.bars <= k).mean() * 100:.0f}" for k in CUT)
            lp = g[g.side == "лонг"].bars.median() if (g.side == "лонг").any() else float("nan")
            sp = g[g.side == "шорт"].bars.median() if (g.side == "шорт").any() else float("nan")
            md.append(f"| {obj} | {ex} | {len(g)} | {g.usdt.sum():+.0f} | {qs(g.bars)} | {sh} | {lp:.1f} · {sp:.1f} |")
    md.append("\n### S1 по годам — стопы (`stop_loss` + `trailing_stop_loss`) и тейки, p50 / p80 баров и доля до 12 / 24 баров\n")
    md.append("| объект | год | стопы: N · p50 / p80 · до 12 / 24, % | тейки: N · p50 / p80 · до 12 / 24, % | барьер: N |")
    md.append("|---|---|---|---|---|")
    for obj in OBJ:
        for y, g in df[df.obj == obj].groupby("year"):
            s = g[g.exit.str.contains("stop")]
            tp = g[g.exit == "take_profit"]
            f = lambda x: (f"{len(x)} · {x.bars.median():.1f} / {np.percentile(x.bars, 80):.1f} · {(x.bars <= 12).mean() * 100:.0f} / {(x.bars <= 24).mean() * 100:.0f}"
                           if len(x) else "—")
            md.append(f"| {obj} | {y} | {f(s)} | {f(tp)} | {int((g.exit == 'time_barrier').sum())} |")
    md.append("\n### S1 гистограмма стопов базы по корзинам 6 баров (12 ч), доля, %\n")
    b = df[(df.obj == "база") & df.exit.str.contains("stop")]
    bins = list(range(0, 54, 6)) + [10_000]
    h = pd.cut(b.bars, bins=bins, right=True, include_lowest=True).value_counts(sort=False, normalize=True) * 100
    md.append("| " + " | ".join(f"{int(i.left)}–{int(i.right) if i.right < 10_000 else '∞'}" for i in h.index) + " |")
    md.append("|" + "---|" * len(h))
    md.append("| " + " | ".join(f"{v:.0f}" for v in h.values) + " |")
    # S2
    md.append("\n## S2. Когда наступают MAE и MFE внутри сделки (по 1h, бары 2h от входа)\n")
    md.append("| объект | выход | N | MAE-бар p50 / p80 | MFE-бар p50 / p80 | MAE достигнут до 6 / 12 / 18 / 36 баров, % | MAE % p50 · MFE % p50 |")
    md.append("|---|---|---|---|---|---|---|")
    for obj in OBJ:
        g0 = df[df.obj == obj]
        for ex, g in list(g0.groupby("exit")) + [("все", g0)]:
            sh = " / ".join(f"{(g.mae_bar <= k).mean() * 100:.0f}" for k in MAE_CUT)
            md.append(f"| {obj} | {ex} | {len(g)} | {g.mae_bar.median():.1f} / {np.percentile(g.mae_bar, 80):.1f} | {g.mfe_bar.median():.1f} / {np.percentile(g.mfe_bar, 80):.1f} | "
                      f"{sh} | {g.mae_pct.median():.1f} · {g.mfe_pct.median():.1f} |")
    md.append("\n### S2 по годам (все выходы): MAE-бар p50 / p80 · доля до 6 / 12 / 18 / 36\n")
    md.append("| объект | " + " | ".join(str(y) for y in (2023, 2024, 2025, 2026)) + " |")
    md.append("|---|---|---|---|---|")
    for obj in OBJ:
        cells = []
        for y in (2023, 2024, 2025, 2026):
            g = df[(df.obj == obj) & (df.year == y)]
            cells.append(f"{g.mae_bar.median():.1f} / {np.percentile(g.mae_bar, 80):.1f} · " + " / ".join(f"{(g.mae_bar <= k).mean() * 100:.0f}" for k in MAE_CUT) if len(g) else "—")
        md.append(f"| {obj} | " + " | ".join(cells) + " |")
    (OUT / "s12.md").write_text("\n".join(md) + "\n")
    b = df[df.obj == "база"]
    st = b[b.exit.str.contains("stop")]
    print(f"S1/S2: сделок {len(df)}; база: стопов {len(st)}, p50 / p80 = {st.bars.median():.1f} / {np.percentile(st.bars, 80):.1f} бара; "
          f"MAE-бар (все) p50 / p80 = {b.mae_bar.median():.1f} / {np.percentile(b.mae_bar, 80):.1f}; таблицы → {OUT / 's12.md'}")


if __name__ == "__main__":
    main()
