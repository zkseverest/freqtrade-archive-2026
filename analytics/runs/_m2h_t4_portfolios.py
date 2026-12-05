#!/usr/bin/env python3
"""Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_portfolios.py` (не меняется): портфели П1 / П2 / П3 только из ног эшелона 4 (OP, SUI).
Отличия от t3 — ОКНА ЛЕТ (бриф §1.1, §8 п. 4; `_m2h_t4_win.py`):
  • период портфеля — там, где сделки есть у всех ног класса: окно = пересечение IS-окон ног + 2026 (поле `win` JSON ног `_m2h_t4_legs*.py`, иначе считается
    здесь же): П1 / REF (без ML, OP 2023–2025 ∩ SUI 2024–2025) = 2024–2025 + 2026; П2 / П3 (ML, OP 2024–2025 ∩ SUI 2025) = 2025 + 2026; одна нога — её окно;
    сделки ног вне окна портфеля в сумму не входят; USDT/год портфеля — Σ IS окна / число IS-лет (было `/ 4`); PF ср / мин — по годам окна с 2026;
  • в строке ноги рядом — её числа на СОБСТВЕННОМ окне (OP без ML 2023–2025, OP с ML 2024–2025): колонка «USDT/год своё окно» и «PF ср · мин своё окно»
    (это и есть «OP-only» строка: у OP-ноги есть год, которого нет у SUI); годы вне окна ноги — «—»; zip вне окна ноги (если есть) отброшены;
  • график сравнения П1 / П2 / П3 — на ОБЩЕМ окне всех портфелей (пересечение; при П2 / П3 = окно ML 2025 + 2026): сравнение «ML ↔ без ML» только на окне ML;
  • эквити начинается с 1 января первого года окна (было 2022-01-01); вертикали лет — только внутри окна; палитра OP / SUI, имена PNG `MACross_2h_Pairs_Tier4_…`.
Исходная шапка: Портфели ЭШЕЛОНА 3 фабрики пар MACross-2H (копия `_m2h_t2_portfolios.py`, 15.10.2026): ноги — из JSON `--legs` (П1 без ML, П2 ML по прибыли,
П3 ML по PF), только ноги эшелона 3 — без «общих» портфелей с ногами bot44 / bot45 (решение пользователя 12.10). Отличия от t2: палитра пар эшелона 3, имена PNG `…_Tier3_…`, заголовки.

Портфель = сумма независимых бэктестов пар (у каждой пары свой слот, стейк 100 × плечо 3, сайзинг / докупка — как в конфиге).
Эквити — накопленная закрытая прибыль по дате закрытия сделки (UTC-день). Годовые бэктесты склеены по времени.
Маржа в позиции — сумма `stake_amount` открытых сделок (у сделок с докупкой — итоговый стейк на всё время сделки, т. е. с запасом).

Вход: JSON сделок `_pf_trades.py` (VPS-2), JSON ног `_m2h_t4_legs.py`. Выход: PNG в `--outdir`, markdown-таблицы в stdout.
ЗАПУСК (локально, лёгкий): python3 analytics/runs/_m2h_t4_portfolios.py --trades <json> --legs <json> --outdir <каталог PNG> > tables.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import ALL_YEARS, OOS, is_years, years  # noqa: E402

YEARS = ALL_YEARS                 # колонки таблиц: 2023–2026 (у ноги / портфеля годы вне окна — «—»)
# цвет закреплён за парой во всех графиках (справочная категориальная палитра, проверена валидатором)
# t4: первые цвета палитры эшелонов 2–3 в прежнем порядке, назначены парам эшелона 4 (OP, SUI) + ZEC
PAIR_COLOR = {"OP": "#2a78d6", "SUI": "#eb6834", "ZEC": "#d84315"}
PF_COLOR = {"P1": "#4a3aa7", "P2": "#e34948", "P3": "#008300"}
INK, INK2, MUTED, GRID, AXIS, SURF = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
TAG = "MACross_2h_Pairs_Tier4"   # префикс имён PNG эшелона 4

# ноги — из JSON `--legs` (пишет `_m2h_t4_legs.py` по правилу финального отчёта): {"P1": {"title", "ml", "win", "legs": {ПАРА: [cfg, описание]}}, …, "REF": {ПАРА: база}}
PORTFOLIOS: dict = {}
REF: dict = {}

Win = tuple[tuple[int, ...], tuple[int, ...]]        # (годы окна с 2026, IS-годы)


def spec_ml(key: str, spec: dict) -> bool:
    """Класс ног портфеля: поле `ml`, иначе по ключу (П2 / П3 — ML)."""
    return bool(spec.get("ml", key in ("P2", "P3")))


def spec_win(key: str, spec: dict) -> Win:
    """Окно портфеля: поле `win` JSON ног, иначе пересечение IS-окон ног + 2026 (бриф §8 п. 4)."""
    w = spec.get("win")
    if w and w.get("IS"):
        return tuple(w["Y"]), tuple(w["IS"])
    s: set[int] | None = None
    for p in spec["legs"]:
        a = set(is_years(p, spec_ml(key, spec)))
        s = a if s is None else s & a
    IS = tuple(sorted(s or set()))
    return IS + (OOS,), IS


def wtxt(IS: tuple[int, ...]) -> str:
    return f"{IS[0]}–{IS[-1]}" if len(IS) > 1 else f"{IS[0]} (IS = 1 год)"


def to_df(tr: list) -> pd.DataFrame:
    df = pd.DataFrame(tr, columns=["y", "open", "close", "p", "stake", "short", "reason"])
    df["open"] = pd.to_datetime(df["open"], unit="ms", utc=True)
    df["close"] = pd.to_datetime(df["close"], unit="ms", utc=True)
    df["day"] = df["close"].dt.floor("D")
    return df.sort_values("close").reset_index(drop=True)


def leg_df(T: dict, cfg: str, pair: str, ml: bool) -> pd.DataFrame:
    """Сделки ноги на её собственном окне (zip вне окна пары и класса отбрасываются)."""
    d = to_df(T[cfg])
    return d[d["y"].isin(years(pair, ml))].reset_index(drop=True)


def pf(p: pd.Series) -> float:
    w, l = p[p > 0].sum(), -p[p < 0].sum()
    return float(w / l) if l > 0 else float("inf")


def max_dd(daily: pd.Series) -> tuple[float, pd.Timestamp | None]:
    eq = daily.cumsum()
    dd = eq.cummax().clip(lower=0) - eq
    return (float(dd.max()), dd.idxmax()) if len(dd) else (0.0, None)


def margin_profile(dfs: list[pd.DataFrame]) -> tuple[float, float, float]:
    """Максимальная и средняя (по времени в позиции) одновременная маржа, доля времени с ≥ 1 позицией (почасовая сетка)."""
    allt = pd.concat(dfs)
    grid = pd.date_range(allt["open"].min().floor("h"), allt["close"].max().ceil("h"), freq="2h", tz="UTC")
    m = np.zeros(len(grid))
    gi = grid.asi8
    for o, c, s in zip(allt["open"].astype("int64"), allt["close"].astype("int64"), allt["stake"]):
        a, b = np.searchsorted(gi, o), np.searchsorted(gi, c)
        m[a:b] += s
    busy = m > 0
    return float(m.max()), float(m[busy].mean()) if busy.any() else 0.0, float(busy.mean())


def year_cell(p: pd.Series) -> str:
    v = pf(p)
    return f"{p.sum():+.0f} / {'∞' if v == float('inf') else f'{v:.2f}'} / {len(p)}"


def build(key: str, spec: dict, T: dict, outdir: Path) -> dict:
    ml = spec_ml(key, spec)
    Y, IS = spec_win(key, spec)
    own = {pair: leg_df(T, cfg, pair, ml) for pair, (cfg, _) in spec["legs"].items()}      # нога на своём окне
    legs = {p: d[d["y"].isin(Y)] for p, d in own.items()}                                  # нога на окне портфеля
    allt = pd.concat([d.assign(pair=p) for p, d in legs.items()]).sort_values("close")
    days = pd.date_range(pd.Timestamp(f"{Y[0]}-01-01", tz="UTC"), allt["day"].max(), freq="D")
    daily = {p: d.groupby("day")["p"].sum().reindex(days, fill_value=0.0) for p, d in legs.items()}
    tot = sum(daily.values())
    dd, dd_day = max_dd(tot)
    mmax, mavg, busy = margin_profile(list(legs.values()))
    rows = []
    for p, d in legs.items():
        cfg, desc = spec["legs"][p]
        oY, oIS = years(p, ml), is_years(p, ml)
        od = own[p]
        yrs = [year_cell(od.loc[od["y"] == y, "p"]) if y in oY else "—" for y in YEARS]
        pfs = [min(pf(d.loc[d["y"] == y, "p"]), 10.0) for y in Y]
        opfs = [min(pf(od.loc[od["y"] == y, "p"]), 10.0) for y in oY]
        ddp, _ = max_dd(daily[p])
        rows.append({"pair": p, "cfg": cfg, "desc": desc, "yrs": yrs, "py": d.loc[d["y"].isin(IS), "p"].sum() / len(IS),
                     "st": d.loc[d["y"].isin(IS), "stake"].mean(), "pfavg": np.mean(pfs), "pfmin": min(pfs), "dd": ddp,
                     "own_wt": wtxt(oIS), "py_own": od.loc[od["y"].isin(oIS), "p"].sum() / len(oIS),
                     "pfavg_own": float(np.mean(opfs)), "pfmin_own": float(min(opfs)), "own_differs": oIS != IS})
    pyrs = [year_cell(allt.loc[allt["y"] == y, "p"]) if y in Y else "—" for y in YEARS]
    ppfs = [min(pf(allt.loc[allt["y"] == y, "p"]), 10.0) for y in Y]
    corr = pd.DataFrame({p: s.resample("W").sum() for p, s in daily.items()}).corr().values
    iu = np.triu_indices(len(legs), 1)
    res = {"key": key, "title": spec["title"], "rows": rows, "pyrs": pyrs, "py": allt.loc[allt["y"].isin(IS), "p"].sum() / len(IS),
           "pfavg": float(np.mean(ppfs)), "pfmin": float(min(ppfs)), "dd": dd, "dd_day": dd_day, "mmax": mmax, "mavg": mavg,
           "busy": busy, "total": float(tot.sum()), "corr": float(corr[iu].mean()) if len(iu[0]) else float("nan"),
           "corr_max": float(corr[iu].max()) if len(iu[0]) else float("nan"), "eq": tot.cumsum(), "daily": tot,
           "legs_eq": {p: s.cumsum() for p, s in daily.items()}, "Y": Y, "IS": IS, "wt": wtxt(IS)}
    plot_portfolio(res, outdir / f"{TAG}_{key}.png")
    return res


def style(ax: plt.Axes, y0: int = ALL_YEARS[0]) -> None:
    """Оформление осей; вертикали лет — только внутри окна (с `y0`), иначе axvline раздвинул бы ось X до 2023 у окна 2025."""
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(AXIS)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.grid(axis="x", visible=False)
    for y in range(y0 + 1, OOS + 1):
        ax.axvline(pd.Timestamp(f"{y}-01-01", tz="UTC"), color=GRID, linewidth=0.8, zorder=0)
    ax.axvspan(pd.Timestamp("2026-01-01", tz="UTC"), pd.Timestamp("2026-09-01", tz="UTC"), color="#f0efec", zorder=0)
    ax.xaxis.set_major_locator(mdates.YearLocator() if OOS - y0 >= 2 else mdates.MonthLocator(bymonth=(1, 4, 7, 10)))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y" if OOS - y0 >= 2 else "%Y-%m"))


def end_labels(ax: plt.Axes, items: list[tuple[str, float, str]], span: float) -> None:
    """Подписи у правого края линий с разведением по вертикали (чтобы не налезали)."""
    items = sorted(items, key=lambda x: x[1])
    gap, placed = span * 0.045, []
    for name, y, col in items:
        yy = max(y, placed[-1] + gap) if placed else y
        placed.append(yy)
        ax.annotate(name, xy=(1.0, yy), xycoords=("axes fraction", "data"), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=9, color=INK2, fontweight="bold" if col == INK else "normal")


def plot_portfolio(r: dict, path: Path) -> None:
    fig, (ax, axd) = plt.subplots(2, 1, figsize=(12, 7.2), sharex=True, gridspec_kw={"height_ratios": [3.2, 1]}, facecolor=SURF)
    style(ax, r["Y"][0]), style(axd, r["Y"][0])
    labels = []
    for p, eq in r["legs_eq"].items():
        ax.plot(eq.index, eq.values, color=PAIR_COLOR[p], linewidth=1.6, label=p, drawstyle="steps-post")
        labels.append((f"{p} {eq.iloc[-1]:+,.0f}".replace(",", " "), float(eq.iloc[-1]), PAIR_COLOR[p]))
    ax.plot(r["eq"].index, r["eq"].values, color=INK, linewidth=2.4, label="портфель", drawstyle="steps-post")
    labels.append((f"портфель {r['eq'].iloc[-1]:+,.0f}".replace(",", " "), float(r["eq"].iloc[-1]), INK))
    lo, hi = min(0.0, min(min(e.min() for e in r["legs_eq"].values()), r["eq"].min())), r["eq"].max()
    end_labels(ax, labels, hi - lo)
    ax.axhline(0, color=AXIS, linewidth=0.8)
    ax.set_ylabel("Накопленная прибыль, USDT", color=INK2, fontsize=10)
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2, ncol=len(labels))
    ax.text(pd.Timestamp("2026-01-10", tz="UTC"), lo + (hi - lo) * 0.02, "2026 (янв–авг) —\nв отборе только\nфильтр ≥ 0", fontsize=8.5, color=MUTED, va="bottom")
    ax.set_title(f"{r['title']}: " + " + ".join(r["legs_eq"]) + f" · окно портфеля IS {r['wt']} + 2026", loc="left", fontsize=13, color=INK, pad=24)
    ax.text(0, 1.015, (f"{r['Y'][0]}–2026: {r['total']:+,.0f} USDT · {r['py']:+,.0f} USDT/год IS {r['wt']} · PF по годам ср {r['pfavg']:.2f}, мин {r['pfmin']:.2f} · "
                       f"макс. просадка {r['dd']:,.0f} USDT · макс. маржа в позициях {r['mmax']:,.0f} USDT").replace(",", " "),
            transform=ax.transAxes, fontsize=9.5, color=INK2)
    dd = r["eq"].cummax().clip(lower=0) - r["eq"]
    axd.fill_between(dd.index, -dd.values, 0, color=INK, alpha=0.22, step="post", linewidth=0)
    axd.plot(dd.index, -dd.values, color=INK, linewidth=0.9, drawstyle="steps-post")
    axd.set_ylabel("Просадка\nпортфеля, USDT", color=INK2, fontsize=9)
    axd.annotate(f"−{r['dd']:,.0f}".replace(",", " "), xy=(r["dd_day"], -r["dd"]), xytext=(6, -2), textcoords="offset points", fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.08, right=0.86, top=0.88, bottom=0.06, hspace=0.08)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def plot_compare(res: list[dict], path: Path) -> None:
    """Сравнение портфелей — на общем окне (пересечение окон; при наличии ML-портфелей — окно ML): эквити пересчитана с 1 января общего первого года."""
    y0 = max(r["Y"][0] for r in res)
    t0 = pd.Timestamp(f"{y0}-01-01", tz="UTC")
    eqs = {r["key"]: r["daily"][r["daily"].index >= t0].cumsum() for r in res}
    fig, ax = plt.subplots(figsize=(12, 5.4), facecolor=SURF)
    style(ax, y0)
    labels = []
    for r in res:
        col = PF_COLOR[r["key"]]
        e = eqs[r["key"]]
        ax.plot(e.index, e.values, color=col, linewidth=2.0, label=f"{r['title']} (своё окно IS {r['wt']})", drawstyle="steps-post")
        labels.append((f"{r['key']} {e.iloc[-1]:+,.0f}".replace(",", " "), float(e.iloc[-1]), col))
    hi = max(e.max() for e in eqs.values())
    lo = min(0.0, min(e.min() for e in eqs.values()))
    end_labels(ax, labels, hi - lo)
    ax.axhline(0, color=AXIS, linewidth=0.8)
    ax.set_ylabel("Накопленная прибыль, USDT", color=INK2, fontsize=10)
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2)
    ax.text(pd.Timestamp("2026-01-10", tz="UTC"), lo + (hi - lo) * 0.02, "2026 (янв–авг) —\nв отборе только\nфильтр ≥ 0", fontsize=8.5, color=MUTED, va="bottom")
    ax.set_title(f"Эшелон 4: портфели на общем окне {y0}–2026, накопленная прибыль (стейк 100, плечо 3; сид 42, каденция 30)", loc="left", fontsize=13, color=INK, pad=12)
    fig.subplots_adjust(left=0.08, right=0.88, top=0.9, bottom=0.08)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def md(r: dict, ref: dict | None) -> str:
    yh = " | ".join(str(y) for y in YEARS)
    out = [f"### {r['title']}", "",
           f"Окно портфеля: IS {r['wt']} + 2026 (янв–авг) — пересечение окон ног (бриф §1.1, §8 п. 4); сделки ног вне окна в сумму не входят. "
           "Ячейки лет ноги — на её собственном окне (годы вне окна ноги — «—»).", "",
           f"| Пара | Что внутри | {yh} | USDT/год IS {r['wt']} (ср. стейк) | PF ср · мин (окно портфеля) | USDT/год · PF ср · мин — своё окно ноги | Просадка пары |",
           "|---|---|" + "---|" * len(YEARS) + "---|---|---|---|"]
    for x in r["rows"]:
        own = f"{x['py_own']:+.0f} · {x['pfavg_own']:.2f} · {x['pfmin_own']:.2f} (IS {x['own_wt']})" if x["own_differs"] else "= окно портфеля"
        out.append(f"| {x['pair']} | {x['desc']} (`{x['cfg']}`) | " + " | ".join(x["yrs"]) +
                   f" | {x['py']:+.0f} ({x['st']:.0f}) | {x['pfavg']:.2f} · {x['pfmin']:.2f} | {own} | {x['dd']:.0f} |")
    out.append(f"| **Портфель** | сумма пар, у каждой свой слот | " + " | ".join(f"**{c}**" for c in r["pyrs"]) +
               f" | **{r['py']:+.0f}** | **{r['pfavg']:.2f} · {r['pfmin']:.2f}** | | **{r['dd']:.0f}** |")
    out += ["", f"Итого {r['Y'][0]}–2026 {r['total']:+.0f} USDT; макс. просадка портфеля {r['dd']:.0f} USDT ({r['dd_day'].date() if r['dd_day'] is not None else '—'}); "
            f"маржа в позициях — максимум {r['mmax']:.0f} USDT, в среднем {r['mavg']:.0f} USDT, когда что-то открыто; хотя бы одна позиция {100 * r['busy']:.0f} % времени; "
            f"корреляция недельного результата пар — в среднем {r['corr']:+.2f}, максимум {r['corr_max']:+.2f}."]
    if ref:
        out.append(f"Для сравнения — чистые базы тех же пар (каркас «чемпион» без слоёв, то же окно IS {ref['wt']} + 2026): итого {ref['total']:+.0f}, {ref['py']:+.0f} USDT/год, "
                   f"PF ср {ref['pfavg']:.2f}, мин {ref['pfmin']:.2f}, просадка {ref['dd']:.0f}; годы " + " | ".join(ref["pyrs"]) + ".")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description="Эшелон 4 MACross-2h: портфели П1 / П2 / П3 из ног эшелона (без чужих ботов), окна лет по паре и классу")
    ap.add_argument("--trades", required=True, help="JSON сделок ног (`runs/_pf_trades.py` на VPS-2)")
    ap.add_argument("--legs", required=True, help="JSON ног (`_m2h_t4_legs.py`)")
    ap.add_argument("--outdir", required=True, help="каталог для PNG")
    a = ap.parse_args()
    T = json.load(open(a.trades))
    L = json.load(open(a.legs))
    REF.update(L.pop("REF", {}))
    PORTFOLIOS.update({k: {"title": v["title"], "ml": v.get("ml", k in ("P2", "P3")), "win": v.get("win"),
                           "legs": {p: tuple(x) for p, x in v["legs"].items()}} for k, v in L.items() if v.get("legs")})
    for k in [k for k, v in L.items() if not v.get("legs")]:
        print(f"_{k}: ног нет — портфель не строится._\n")
    outdir = Path(a.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    res = [build(k, s, T, outdir) for k, s in PORTFOLIOS.items()]
    p1 = PORTFOLIOS.get("P1") or {}
    ref = build("P1ref", {"title": "Чистые базы ног П1", "ml": False, "win": p1.get("win"), "legs": {p: (c, "база") for p, c in REF.items()}}, T, outdir) if REF else None
    (outdir / f"{TAG}_P1ref.png").unlink(missing_ok=True)
    if res:
        plot_compare(res, outdir / f"{TAG}_portfolios.png")
    for r in res:
        print(md(r, ref if r["key"] == "P1" else None))
        print()


if __name__ == "__main__":
    main()
