#!/usr/bin/env python3
"""Сезонность бэктестов dry-run ботов линии MACross по кварталам (запрос пользователя 21.09.2026): был ли 4-й квартал
каждого года прибыльным / убыточным.

Источники сделок (готовые zip стенда, новых прогонов нет):
  bot34  MACross-2H-champ6-RP — 6 линеек `v2l_*` × 2021–2026 (стейк 100 × 3); веса риск-паритета как в живом конфиге;
  bot35  MACross-2H-base9     — 9 баз `v2b_*` × 2021–2026 (стейк 100 × 3, равные стейки);
  bot33  MACross-4h портфель  — 4 конструкции × 2022–2026 на плече ×10 (батч `pf4lev10`);
  panel  базы-чемпионы 2h всех 32 пар стенда (`p2_candidates.csv`, role = base) × 2021–2026.
Слоты независимы (max_open_trades = число пар; регрессия портфель ↔ одиночные бит-в-бит, журналы §13 / §28.1), поэтому
портфель = сумма сделок пар. Сделка относится к кварталу по дате ЗАКРЫТИЯ (как в `_m2h_portfolio.py`).
⚠ Прогоны годовые: позиции, открытые на 31.12, закрываются принудительно на границе года (force_exit) — считаются отдельно.

Запуск (VPS-2, docker):
  python3 /freqtrade/analytics/runs/_season_bt_quarters.py --out /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

Z2H = Path("/freqtrade/user_data/backtest_results/m2h/m2h")
Z4H = Path("/freqtrade/runs/pf4lev10")
CAND = Path("/freqtrade/analytics/runs/m2h/portfolio/p2_candidates.csv")
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)

BOT34: dict[str, tuple[str, float]] = {  # пара → (линейка, вес риск-паритета живого конфига)
    "BNB": ("v2l_bnb_wa", 0.82), "DASH": ("v2l_dash_wa", 0.45), "IOTA": ("v2l_iota_atr20", 1.12),
    "XLM": ("v2l_xlm_time", 1.19), "ETH": ("v2l_eth_dq75", 1.63), "LTC": ("v2l_ltc_i035m20", 0.79)}
BOT35: dict[str, tuple[str, float]] = {p: (c, 1.0) for p, c in {
    "DASH": "v2b_dash_prev", "IOTA": "v2b_iota_r1", "AVAX": "v2b_avax_r1", "LTC": "v2b_ltc_r2", "DOT": "v2b_dot_r1",
    "XLM": "v2b_xlm_prev", "BNB": "v2b_bnb_r2", "SOL": "v2b_sol_prev", "1INCH": "v2b_1inch_r1"}.items()}
BOT33: dict[str, tuple[str, float]] = {"ADA": ("l10_ada", 1.0), "AVAX": ("l10_avax", 1.0), "DASH": ("l10_dsw", 1.0), "ATOM": ("l10_atom", 1.0)}
# bot26: OP голый крест EMA 5/20, SL 2.0 / TP 6.0 ATR × 24 бара, ×3 — контроль батча d4t (зеркало zip `emv_gate/screen/`)
BOT26: dict[str, tuple[str, float]] = {"OP": ("d4t_op_ctrl", 1.0)}
Z26 = Path("/freqtrade/analytics/runs/season/zips_bot26")


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    s = list(d["strategy"].values())[0]
    t = pd.DataFrame(s["trades"])
    if not t.empty:
        t["open"] = pd.to_datetime(t["open_date"], utc=True)
        t["close"] = pd.to_datetime(t["close_date"], utc=True)
        t["bt_end"] = pd.to_datetime(s["backtest_end"], utc=True)
    return t


def load(spec: dict[str, tuple[str, float]], zdir: Path) -> pd.DataFrame:
    """Сделки набора: пара → (cfg, вес)."""
    parts = []
    for pair, (cfg, w) in spec.items():
        for y in YEARS:
            z = zdir / f"{cfg}_{y}.zip"
            if not z.exists():
                continue
            t = trades(z)
            if t.empty:
                continue
            t = t[["open", "close", "profit_abs", "profit_ratio", "is_short", "exit_reason", "bt_end"]].copy()
            t["pair"], t["w"] = pair, w
            t["pnl"] = t.profit_abs * w
            parts.append(t)
    T = pd.concat(parts, ignore_index=True)
    T["year"] = T.close.dt.year.astype("int64")
    T["q"] = T.close.dt.quarter.astype("int64")
    T["month"] = T.close.dt.month.astype("int64")
    # сделка, закрытая ровно на конце годового прогона 31.12/01.01 — относится к Q4 завершившегося года
    edge = (T.close == T.bt_end) & (T.close.dt.month == 1) & (T.close.dt.day == 1)
    T.loc[edge, "year"] = T.loc[edge, "year"] - 1
    T.loc[edge, "q"] = 4
    T.loc[edge, "month"] = 12
    T["forced"] = T.exit_reason.astype(str).str.contains("force")
    return T


def load_portfolio(prefix: str, zdir: Path) -> pd.DataFrame:
    """Сделки портфельных годовых zip `<prefix>_<год>.zip` (несколько пар в одном прогоне)."""
    parts = []
    for y in YEARS:
        z = zdir / f"{prefix}_{y}.zip"
        if not z.exists():
            continue
        t = trades(z)
        if t.empty:
            continue
        pair = t["pair"].str.split("/").str[0]
        t = t[["open", "close", "profit_abs", "profit_ratio", "is_short", "exit_reason", "bt_end"]].copy()
        t["pair"], t["w"] = pair, 1.0
        t["pnl"] = t.profit_abs
        parts.append(t)
    T = pd.concat(parts, ignore_index=True)
    T["year"] = T.close.dt.year.astype("int64")
    T["q"] = T.close.dt.quarter.astype("int64")
    T["month"] = T.close.dt.month.astype("int64")
    edge = (T.close == T.bt_end) & (T.close.dt.month == 1) & (T.close.dt.day == 1)
    T.loc[edge, "year"] = T.loc[edge, "year"] - 1
    T.loc[edge, "q"] = 4
    T.loc[edge, "month"] = 12
    T["forced"] = T.exit_reason.astype(str).str.contains("force")
    return T


def pf(x: np.ndarray) -> float:
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def md_table(df: pd.DataFrame, fmt: str = "{:.0f}") -> str:
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([df.index.name or ""] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        cells = []
        for v in r:
            if isinstance(v, str):
                cells.append(v)
            elif v is None or (isinstance(v, (float, np.floating)) and not np.isfinite(v)):
                cells.append("—")
            else:
                cells.append(fmt.format(v))
        out.append("| " + " | ".join([str(idx)] + cells) + " |")
    return "\n".join(out)


def yq_table(T: pd.DataFrame) -> pd.DataFrame:
    """Год × квартал: Σ / N / WR / PF в одной ячейке + итог года."""
    rows = {}
    for y, gy in T.groupby("year"):
        r = {}
        for qn in (1, 2, 3, 4):
            g = gy[gy.q == qn]
            r[f"Q{qn}"] = f"{g.pnl.sum():+.0f} · N {len(g)} · WR {100 * (g.pnl > 0).mean():.0f} · PF {pf(g.pnl.to_numpy(float)):.2f}" if len(g) else "—"
        r["год Σ"] = f"{gy.pnl.sum():+.0f}"
        q4 = gy[gy.q == 4].pnl.sum()
        r["доля Q4 в годе"] = f"{100 * q4 / gy.pnl.sum():.0f} %" if gy.pnl.sum() > 0 and len(gy[gy.q == 4]) else "—"
        rows[int(y)] = r
    df = pd.DataFrame(rows).T; df.index.name = "год"
    return df


def report_bot(name: str, T: pd.DataFrame, note: str) -> list[str]:
    md = [f"## {name}\n", note + "\n"]
    md.append("**Год × квартал (Σ USDT · N сделок · WR % · PF)**\n\n" + md_table(yq_table(T)) + "\n")
    # сводка по кварталам: сколько лет квартал в плюсе, Σ, среднее на сделку
    rows = {}
    for qn in (1, 2, 3, 4):
        g = T[T.q == qn]
        by = g.groupby("year").pnl.sum()
        rows[f"Q{qn}"] = {"лет в плюсе": f"{int((by > 0).sum())} из {len(by)}", "Σ все годы": f"{g.pnl.sum():+.0f}", "N": f"{len(g)}",
                          "на сделку": f"{g.pnl.mean():+.2f}", "WR %": f"{100 * (g.pnl > 0).mean():.1f}", "PF": f"{pf(g.pnl.to_numpy(float)):.2f}",
                          "худший год": f"{by.idxmin()}: {by.min():+.0f}", "лучший год": f"{by.idxmax()}: {by.max():+.0f}"}
    s = pd.DataFrame(rows).T; s.index.name = "квартал"
    md.append("**Сводка по кварталам (все годы)**\n\n" + md_table(s) + "\n")
    # Q4 против остальных кварталов на сделку (Уэлч)
    a, b = T[T.q == 4].pnl.to_numpy(float), T[T.q != 4].pnl.to_numpy(float)
    if len(a) > 5 and len(b) > 5:
        se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
        tval = (a.mean() - b.mean()) / se if se > 0 else np.nan
        md.append(f"Q4 против Q1–Q3 на сделку: {a.mean():+.2f} (N {len(a)}) против {b.mean():+.2f} (N {len(b)}), t Уэлча = {tval:+.2f}\n")
    # месяцы
    m = T.pivot_table(index="year", columns="month", values="pnl", aggfunc="sum").reindex(columns=range(1, 13))
    m.index.name = "год \\ месяц"
    md.append("**Год × месяц, Σ USDT**\n\n" + md_table(m, "{:+.0f}") + "\n")
    # пары × год: Q3 и Q4
    for qn in (3, 4):
        p = T[T.q == qn].pivot_table(index="pair", columns="year", values="pnl", aggfunc="sum")
        n = T[T.q == qn].pivot_table(index="pair", columns="year", values="pnl", aggfunc="count")
        cell = p.copy().astype(object)
        for c in p.columns:
            cell[c] = [f"{p.loc[i, c]:+.0f} ({int(n.loc[i, c])})" if np.isfinite(p.loc[i, c]) else "—" for i in p.index]
        cell["лет в плюсе"] = [f"{int((p.loc[i] > 0).sum())} из {int(p.loc[i].notna().sum())}" for i in p.index]
        cell["Σ"] = [f"{p.loc[i].sum():+.0f}" for i in p.index]
        cell.index.name = f"пара · Q{qn}: Σ USDT (N)"
        md.append(md_table(cell) + "\n")
    fx = T[T.forced]
    md.append(f"Принудительных закрытий на границе прогона: {len(fx)}, Σ {fx.pnl.sum():+.0f} USDT (входят в таблицы).\n")
    return md


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    md: list[str] = []
    allT = []
    for name, spec, zdir, note in (
        ("bot34 — MACross-2H-champ6-RP (2h, ×3, веса риск-паритета)", BOT34, Z2H, "6 линеек-чемпионов, годы 2021–2026 (2026 — до 31.08). IS отбора 2022–2025."),
        ("bot35 — MACross-2H-base9 (2h, ×3, равные стейки)", BOT35, Z2H, "9 голых баз, годы 2021–2026 (2026 — до 31.08). IS отбора 2022–2025."),
        ("bot33 — MACross-4h портфель 4 пар (×10)", "live33", Path("/freqtrade/runs/season_bot33"),
         "ЖИВОЙ портфельный конфиг bot33 (4 пары, mot 4, ×10, startup 2300) и живые файлы стратегии, годовые прогоны 2021–2026 "
         "(батч `runs/season_bot33`, проверка 21.09; 2021 — с 17.02, AVAX — с 10.2021; 2026 — до 11.08). IS отбора 2022–2025, 2021 — вне отбора. "
         "Против прежнего источника `pf4lev10`: ADA / AVAX / ATOM 2022–2025 бит-в-бит, DASH-wa отличается в Q1 2023 (−35), Q1 2025 (−77) и 2026 (−284) — "
         "прогрев недельного сайзинга; в `pf4lev10` у AVAX-2026 не было сделок после июня (данные на тот момент)."),
        ("bot26 — MACross-4h OP голый крест EMA 5/20 (×3)", BOT26, Z26, "Одна пара, SL 2.0 / TP 6.0 ATR × 24 бара; 2022 — с 13.07 (листинг OP + прогрев), 2026 — до 11.08."),
    ):
        T = load_portfolio(spec, zdir) if isinstance(spec, str) else load(spec, zdir)
        T["bot"] = name.split(" ")[0]
        allT.append(T)
        md += report_bot(name, T, note)
        is_sum = T[T.year.between(2022, 2025)].pnl.sum()
        print(f"{name}: сделок {len(T)}, Σ IS 2022–2025 {is_sum:+.0f}, по годам {T.groupby('year').pnl.sum().round(0).to_dict()}")
        if spec is BOT34:
            eq = T.profit_abs[T.year.between(2022, 2025)].sum()
            print(f"  bot34 равные стейки Σ IS {eq:+.0f} (журнал §28.2: 6558)")
    pd.concat(allT, ignore_index=True).drop(columns=["bt_end"]).to_csv(out / "bt_trades_bots.csv", index=False)

    # панель: базы-чемпионы 2h всех 32 пар
    C = pd.read_csv(CAND)
    base = {r.pair: (r.cfg, 1.0) for r in C[C.role == "base"].itertuples() if isinstance(r.cfg, str) and r.cfg}
    P = load(base, Z2H)
    P.drop(columns=["bt_end"]).to_csv(out / "bt_trades_panel_base.csv", index=False)
    md.append("## Панель: базы-чемпионы 2h всех 32 пар стенда (стейк 100 × 3, без надстроек)\n")
    md.append("Каждая пара — своя база, отобранная на IS 2022–2025 из карты версий; отбор завышает все кварталы одинаково, сравнение кварталов между собой им не смещено.\n")
    for qn in (3, 4):
        p = P[P.q == qn].pivot_table(index="pair", columns="year", values="pnl", aggfunc="sum")
        ycols = list(p.columns)
        p["Σ"] = p[ycols].sum(axis=1)
        p = p.sort_values("Σ", ascending=False)
        p["лет в плюсе"] = [f"{int((p.loc[i, ycols] > 0).sum())} из {int(p.loc[i, ycols].notna().sum())}" for i in p.index]
        p.index.name = f"пара · Q{qn} Σ USDT"
        md.append(md_table(p, "{:+.0f}") + "\n")
    # число пар в плюсе по (год, квартал) и медиана по парам
    g = P.groupby(["pair", "year", "q"]).pnl.sum().reset_index()
    cnt = g.assign(up=g.pnl > 0).pivot_table(index="year", columns="q", values="up", aggfunc="sum").rename(columns=lambda c: f"Q{c}")
    tot = g.pivot_table(index="year", columns="q", values="pnl", aggfunc="count").rename(columns=lambda c: f"Q{c}")
    cell = cnt.copy().astype(object)
    for c in cnt.columns:
        cell[c] = [f"{int(cnt.loc[i, c])} из {int(tot.loc[i, c])}" if np.isfinite(cnt.loc[i, c]) else "—" for i in cnt.index]
    cell.index.name = "год: пар в плюсе за квартал"
    md.append(md_table(cell) + "\n")
    med = g.pivot_table(index="year", columns="q", values="pnl", aggfunc="median").rename(columns=lambda c: f"Q{c}")
    med.index.name = "год: медиана по парам, USDT за квартал"
    md.append(md_table(med, "{:+.0f}") + "\n")
    # по парам: в скольких годах Q4 — лучший / худший квартал года
    full = g.groupby(["pair", "year"]).filter(lambda x: len(x) == 4).copy()
    full["rk"] = full.groupby(["pair", "year"]).pnl.rank(ascending=False, method="min")
    rk = pd.DataFrame({f"Q{qn}": [float((full[full.q == qn].rk == 1).mean() * 100), float((full[full.q == qn].rk == 4).mean() * 100),
                                  float((full[full.q == qn].pnl > 0).mean() * 100)] for qn in (1, 2, 3, 4)},
                      index=["доля пар×лет: квартал лучший в году, %", "доля пар×лет: квартал худший в году, %", "доля пар×лет: квартал в плюсе, %"])
    rk.index.name = f"панель баз, пар×лет = {len(full) // 4}"
    md.append(md_table(rk) + "\n")
    (out / "bt_quarters.md").write_text("\n".join(md), encoding="utf-8")
    print(f"панель баз: пар {P.pair.nunique()}, сделок {len(P)} → {out}")


if __name__ == "__main__":
    main()
