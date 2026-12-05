#!/usr/bin/env python3
"""Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_portfolios_slots.py` (не меняется): портфели П1 / П2 / П3 эшелона 4 (ноги OP, SUI) с лимитом позиций.
Отличия от t3:
  • лимит позиций N ∈ {1, 2} (бриф §8 п. 4), не больше числа ног (было 1 … число ног);
  • окно портфеля — как в `_m2h_t4_portfolios.py`: пересечение IS-окон ног + 2026 (П1 без ML — 2024–2025 + 2026, П2 / П3 с ML — 2025 + 2026; одна нога — её окно;
    поле `win` JSON ног или расчёт по `_m2h_t4_win.py`); сделки ног вне окна в симуляцию не входят; USDT/год / сделок/год — делитель = число IS-лет окна (было `/ 4`);
    PF ср / мин — по годам окна с 2026; ось времени, дни и графики — с 1 января первого года окна (было 2022-01-01);
  • в таблице ног — ещё USDT/год ноги на её собственном окне без лимита (у OP — год, которого нет у SUI);
  • сводный график П1 / П2 / П3 — на общем окне всех портфелей (сравнение «ML ↔ без ML» только на окне ML, бриф §1.1); оформление / палитра / имена PNG —
    из `_m2h_t4_portfolios.py` (`MACross_2h_Pairs_Tier4_…`), заголовки «Эшелон 4».
Исходная шапка: Эшелон 3 — портфели П1 / П2 / П3 с лимитом одновременных позиций (копия `_m2h_t2_portfolios_slots.py` 15.10.2026; решение пользователя 13.10.2026).
Отличия t3 от t2: оформление и палитра — из `_m2h_t3_portfolios.py`, имена PNG `MACross_2h_Pairs_Tier3_…`, заголовки «Эшелон 3»; ноги — только эшелона 3 (без чужих ботов).

Портфель = сделки независимых бэктестов ног (у каждой пары свой слот внутри её бэктеста), общий лимит N одновременных позиций: сделки перебираются по времени
открытия, сделка берётся, если открытых позиций < N, иначе пропускается (как `max_open_trades` во freqtrade: сигнал при занятых слотах теряется).
⚠️ Приближение: если сделка пропущена, в реальном боте пара в это время свободна и могла бы войти позже — такие входы из одиночного бэктеста не восстановить.

Выбор N* («эффективность»): максимум дохода на необходимый капитал = USDT/год ÷ (пиковая маржа + макс. просадка) — сколько
приносит каждый USDT, который нужно держать на счёте, чтобы открыть все позиции и пережить худшую просадку; при равенстве (± 0.5 п. п.) — больший N.
Метрики: USDT/год IS окна, годы «Σ / PF / N», PF ср и мин по годам окна с 2026, PF по всем сделкам IS, WR, средняя сделка, сделок/год, пропущено сделок,
макс. просадка (дата, длительность до восстановления), Калмар (USDT/год ÷ просадка), Шарп по дням (годовой), месяцы в плюсе, худший месяц, макс. серия убыточных
сделок, пиковая и средняя маржа, время в позиции, доход на пиковую маржу и на необходимый капитал, средняя корреляция недельных результатов ног.
ЗАПУСК (локально, лёгкий): python3 analytics/runs/_m2h_t4_portfolios_slots.py --trades <json> --legs <json> --outdir <каталог PNG> > tables.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t4_portfolios as P0  # noqa: E402  (палитра пар, оформление осей, окна портфеля — как у графиков эшелона)
from _m2h_t4_win import OOS, is_years  # noqa: E402

YEARS = P0.YEARS
INK, INK2, MUTED, AXIS, SURF = P0.INK, P0.INK2, P0.MUTED, P0.AXIS, P0.SURF
PF_COLOR = {"P1": "#4a3aa7", "P2": "#e34948", "P3": "#008300"}
TAG = P0.TAG   # префикс имён PNG эшелона 4
NS = (1, 2)    # лимит позиций N ∈ {1, 2} (бриф Tier4 §8 п. 4)
END = pd.Timestamp("2026-09-01", tz="UTC")


def load_legs(key: str, spec: dict, T: dict, Y: tuple[int, ...]) -> pd.DataFrame:
    """Сделки ног на окне портфеля `Y` (сначала — на своём окне ноги, затем пересечение с окном портфеля)."""
    rows = []
    ml = P0.spec_ml(key, spec)
    for i, (pair, (cfg, _)) in enumerate(spec["legs"].items()):
        d = P0.leg_df(T, cfg, pair, ml)
        d = d[d["y"].isin(Y)].copy()
        d["pair"], d["ord"] = pair, i
        rows.append(d)
    return pd.concat(rows).sort_values(["open", "ord"]).reset_index(drop=True)


def simulate(allt: pd.DataFrame, n: int) -> pd.DataFrame:
    """Сделки, взятые при лимите n одновременных позиций (по времени открытия; при равенстве — порядок ног)."""
    keep, open_close = [], []
    for i, (o, c) in enumerate(zip(allt["open"].values, allt["close"].values)):
        open_close = [x for x in open_close if x > o]
        if len(open_close) < n:
            keep.append(i)
            open_close.append(c)
    return allt.iloc[keep].copy()


def margin(df: pd.DataFrame) -> tuple[float, float, float]:
    return P0.margin_profile([df])


def metrics(df: pd.DataFrame, n_all: int, Y: tuple[int, ...], IS: tuple[int, ...]) -> dict:
    df = df.sort_values("close")
    days = pd.date_range(pd.Timestamp(f"{Y[0]}-01-01", tz="UTC"), END, freq="D")
    daily = df.groupby("day")["p"].sum().reindex(days, fill_value=0.0)
    eq = daily.cumsum()
    peak = eq.cummax().clip(lower=0)
    dd_s = peak - eq
    dd, dd_day = float(dd_s.max()), dd_s.idxmax()
    # длительность самой долгой просадки (от пика до восстановления), дней
    under = dd_s > 1e-9
    longest, cur = 0, 0
    for u in under.values:
        cur = cur + 1 if u else 0
        longest = max(longest, cur)
    k = len(IS)
    py = df.loc[df["y"].isin(IS), "p"].sum() / k
    pfs = [min(P0.pf(df.loc[df["y"] == y, "p"]), 10.0) for y in Y]
    mmax, mavg, busy = margin(df)
    mon = daily.resample("ME").sum()
    p = df["p"].values
    streak, cur = 0, 0
    for v in p:
        cur = cur + 1 if v < 0 else 0
        streak = max(streak, cur)
    sharpe = float(daily.mean() / daily.std() * np.sqrt(365)) if daily.std() > 0 else float("nan")
    cap = mmax + dd
    return {"py": py, "yrs": [P0.year_cell(df.loc[df["y"] == y, "p"]) if y in Y else "—" for y in YEARS], "pfavg": float(np.mean(pfs)), "pfmin": float(min(pfs)),
            "pf_all": P0.pf(df.loc[df["y"].isin(IS), "p"]), "wr": float((p > 0).mean() * 100), "avg": float(p.mean()), "nyr": len(df[df["y"].isin(IS)]) / k,
            "skip": 100 * (1 - len(df) / n_all), "dd": dd, "dd_day": dd_day, "dd_days": longest, "calmar": py / dd if dd > 0 else float("nan"),
            "sharpe": sharpe, "mon_pos": float((mon > 0).mean() * 100), "mon_worst": float(mon.min()), "streak": streak, "mmax": mmax, "mavg": mavg,
            "busy": busy * 100, "ret_m": 100 * py / mmax if mmax else float("nan"), "ret_cap": 100 * py / cap if cap else float("nan"), "cap": cap,
            "s26": df.loc[df["y"] == OOS, "p"].sum(), "total": float(daily.sum()), "eq": eq, "daily": daily, "Y": Y, "IS": IS, "wt": P0.wtxt(IS)}


def choose(res: dict[int, dict]) -> int:
    best = max(r["ret_cap"] for r in res.values())
    return max(n for n, r in res.items() if r["ret_cap"] >= best - 0.5)


def plot_portfolio(key: str, title: str, legs: list[str], r_star: dict, r_all: dict, n_star: int, n_all: int, path: Path) -> None:
    fig, (ax, axd) = plt.subplots(2, 1, figsize=(12, 6.6), sharex=True, gridspec_kw={"height_ratios": [3, 1]}, facecolor=SURF)
    y0 = r_star["Y"][0]
    P0.style(ax, y0), P0.style(axd, y0)
    col = PF_COLOR[key]
    if n_star < n_all:
        ax.plot(r_all["eq"].index, r_all["eq"].values, color=MUTED, linewidth=1.4, linestyle="--", drawstyle="steps-post",
                label=f"без лимита (N = {n_all})")
    ax.plot(r_star["eq"].index, r_star["eq"].values, color=col, linewidth=2.4, drawstyle="steps-post", label=f"лимит N = {n_star}")
    items = [(f"N = {n_star}: {r_star['total']:+,.0f}".replace(",", " "), float(r_star["eq"].iloc[-1]), INK)]
    if n_star < n_all:
        items.append((f"N = {n_all}: {r_all['total']:+,.0f}".replace(",", " "), float(r_all["eq"].iloc[-1]), MUTED))
    hi = max(r_star["eq"].max(), r_all["eq"].max())
    lo = min(0.0, r_star["eq"].min(), r_all["eq"].min())
    P0.end_labels(ax, items, hi - lo)
    ax.axhline(0, color=AXIS, linewidth=0.8)
    ax.set_ylabel("Накопленная прибыль, USDT", color=INK2, fontsize=10)
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2)
    ax.set_title(f"{title} · {len(legs)} пар: " + ", ".join(legs) + f" · окно IS {r_star['wt']} + 2026", loc="left", fontsize=12.5, color=INK, pad=24)
    ax.text(0, 1.015, (f"N = {n_star}: {r_star['py']:+,.0f} USDT/год IS {r_star['wt']} · PF по годам ср {r_star['pfavg']:.2f}, мин {r_star['pfmin']:.2f} · просадка "
                       f"{r_star['dd']:,.0f} · пиковая маржа {r_star['mmax']:,.0f} · доход на необходимый капитал {r_star['ret_cap']:.0f} %/год").replace(",", " "),
            transform=ax.transAxes, fontsize=9.3, color=INK2)
    ax.text(pd.Timestamp("2026-01-10", tz="UTC"), lo + (hi - lo) * 0.02, "2026 (янв–авг)", fontsize=8.5, color=MUTED, va="bottom")
    dd = r_star["eq"].cummax().clip(lower=0) - r_star["eq"]
    axd.fill_between(dd.index, -dd.values, 0, color=col, alpha=0.25, step="post", linewidth=0)
    axd.plot(dd.index, -dd.values, color=col, linewidth=0.9, drawstyle="steps-post")
    axd.set_ylabel("Просадка, USDT", color=INK2, fontsize=9)
    axd.annotate(f"−{r_star['dd']:,.0f}".replace(",", " "), xy=(r_star["dd_day"], -r_star["dd"]), xytext=(6, -2), textcoords="offset points", fontsize=8.5, color=INK2)
    fig.subplots_adjust(left=0.08, right=0.86, top=0.87, bottom=0.06, hspace=0.08)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def plot_legs(key: str, title: str, taken: pd.DataFrame, allt: pd.DataFrame, legs: list[str], n_star: int, y0: int, path: Path) -> None:
    """Маленькие графики: эквити каждой ноги (сделки, взятые при лимите N*; пунктир — все сделки ноги на окне портфеля). Одна шкала на всех."""
    ncol = 4 if len(legs) > 6 else 3
    nrow = int(np.ceil(len(legs) / ncol))
    days = pd.date_range(pd.Timestamp(f"{y0}-01-01", tz="UTC"), END, freq="D")
    eqs = {p: taken[taken["pair"] == p].groupby("day")["p"].sum().reindex(days, fill_value=0).cumsum() for p in legs}
    eqa = {p: allt[allt["pair"] == p].groupby("day")["p"].sum().reindex(days, fill_value=0).cumsum() for p in legs}
    hi = max(max(e.max() for e in eqs.values()), max(e.max() for e in eqa.values()))
    lo = min(0.0, min(e.min() for e in eqs.values()), min(e.min() for e in eqa.values()))
    fig, axes = plt.subplots(nrow, ncol, figsize=(3.4 * ncol, 2.4 * nrow), sharex=True, sharey=True, facecolor=SURF, squeeze=False)
    for i, ax in enumerate(axes.flat):
        if i >= len(legs):
            ax.axis("off")
            continue
        p = legs[i]
        P0.style(ax, y0)
        ax.tick_params(labelsize=7.5, labelbottom=True)
        ax.plot(eqa[p].index, eqa[p].values, color=MUTED, linewidth=0.9, linestyle="--", drawstyle="steps-post")
        ax.plot(eqs[p].index, eqs[p].values, color=PF_COLOR[key], linewidth=1.6, drawstyle="steps-post")
        ax.axhline(0, color=AXIS, linewidth=0.7)
        ax.set_ylim(lo - (hi - lo) * 0.05, hi + (hi - lo) * 0.12)
        sk = 100 * (1 - (taken["pair"] == p).sum() / max((allt["pair"] == p).sum(), 1))
        ax.set_title(f"{p}  {eqs[p].iloc[-1]:+,.0f}".replace(",", " ") + (f"  (пропущено {sk:.0f} %)" if sk >= 0.5 else ""),
                     loc="left", fontsize=9.5, color=INK, pad=4)
    fig.suptitle(f"{title}: эквити ног при лимите N = {n_star} (сплошная) и все сделки ноги (пунктир), USDT, окно с {y0}", x=0.01, ha="left", fontsize=11.5, color=INK)
    fig.subplots_adjust(left=0.06, right=0.99, top=0.88, bottom=0.07, hspace=0.45, wspace=0.12)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def plot_compare(items: list[tuple[str, str, dict, int]], path: Path) -> None:
    """Сводный график — на общем окне всех портфелей (t4: окна П1 и П2 / П3 разные; эквити пересчитана с 1 января общего первого года)."""
    y0 = max(r["Y"][0] for _, _, r, _ in items)
    t0 = pd.Timestamp(f"{y0}-01-01", tz="UTC")
    eqs = {key: r["daily"][r["daily"].index >= t0].cumsum() for key, _, r, _ in items}
    fig, ax = plt.subplots(figsize=(12, 5.4), facecolor=SURF)
    P0.style(ax, y0)
    labels = []
    for key, title, r, n in items:
        e = eqs[key]
        ax.plot(e.index, e.values, color=PF_COLOR[key], linewidth=2.0, drawstyle="steps-post", label=f"{title} · N = {n} (своё окно IS {r['wt']})")
        labels.append((f"{key} {e.iloc[-1]:+,.0f}".replace(",", " "), float(e.iloc[-1]), PF_COLOR[key]))
    hi = max(e.max() for e in eqs.values())
    lo = min(0.0, min(e.min() for e in eqs.values()))
    P0.end_labels(ax, labels, hi - lo)
    ax.axhline(0, color=AXIS, linewidth=0.8)
    ax.set_ylabel("Накопленная прибыль, USDT", color=INK2, fontsize=10)
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2)
    ax.set_title(f"Эшелон 4: портфели при выбранном лимите позиций, общее окно {y0}–2026 (стейк 100, плечо 3)", loc="left", fontsize=12.5, color=INK, pad=12)
    fig.subplots_adjust(left=0.08, right=0.88, top=0.9, bottom=0.08)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def plot_slots(curves: dict[str, dict[int, dict]], stars: dict[str, int], titles: dict[str, str], path: Path) -> None:
    """Доход на необходимый капитал (%/год) против лимита N — одна ось, по линии на портфель."""
    fig, ax = plt.subplots(figsize=(9, 4.4), facecolor=SURF)
    ax.set_facecolor(SURF)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(AXIS)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(axis="y", color=P0.GRID, linewidth=0.6)
    for key, res in curves.items():
        ns = sorted(res)
        ys = [res[n]["ret_cap"] for n in ns]
        ax.plot(ns, ys, color=PF_COLOR[key], linewidth=2, marker="o", markersize=5, label=titles[key])
        n = stars[key]
        ax.plot([n], [res[n]["ret_cap"]], marker="o", markersize=10, markerfacecolor="none", markeredgecolor=PF_COLOR[key], markeredgewidth=2)
        ax.annotate(f"N = {n}", xy=(n, res[n]["ret_cap"]), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=8.5, color=INK2)
    ax.set_xticks(list(NS))
    ax.set_xlabel("Лимит одновременных позиций N", color=INK2, fontsize=10)
    ax.set_ylabel("Доход на необходимый капитал, %/год", color=INK2, fontsize=10)
    ax.set_title("Выбор лимита позиций: USDT/год ÷ (пиковая маржа + макс. просадка)", loc="left", fontsize=12, color=INK)
    ax.legend(frameon=False, fontsize=9, labelcolor=INK2)
    fig.subplots_adjust(left=0.1, right=0.97, top=0.88, bottom=0.13)
    fig.savefig(path, dpi=130, facecolor=SURF)
    plt.close(fig)


def fmt(v: float, d: int = 0) -> str:
    return f"{v:,.{d}f}".replace(",", " ")


def main() -> None:
    ap = argparse.ArgumentParser(description="Эшелон 4 MACross-2h: портфели с подбором лимита одновременных позиций N ∈ {1, 2}")
    ap.add_argument("--trades", required=True, help="JSON сделок ног (`runs/_pf_trades.py` на VPS-2)")
    ap.add_argument("--legs", required=True, help="JSON ног: {ключ: {title, ml, win, legs: {ПАРА: [cfg, описание]}}} (ключ REF пропускается)")
    ap.add_argument("--outdir", required=True, help="каталог для PNG")
    a = ap.parse_args()
    T, L = json.load(open(a.trades)), json.load(open(a.legs))
    out = Path(a.outdir)
    out.mkdir(parents=True, exist_ok=True)
    curves, stars, titles, cmp_items, md = {}, {}, {}, [], []
    for key, spec in L.items():
        if key == "REF":                          # t3: JSON `_m2h_t3_legs.py` можно подавать как есть — базы REF здесь не портфель
            continue
        if not spec.get("legs"):                  # t4: портфель без ног (например, нет ML-ног с К2) — пропуск с пометкой
            md += [f"### {spec.get('title', key)} — ног нет, портфель не строится", ""]
            continue
        Y, IS = P0.spec_win(key, spec)
        allt = load_legs(key, spec, T, Y)
        legs = list(spec["legs"])
        n_all = len(legs)
        ns = [n for n in NS if n <= n_all]
        res = {n: metrics(simulate(allt, n), len(allt), Y, IS) for n in ns}
        n_star = choose(res)
        n_top = max(ns)
        curves[key], stars[key], titles[key] = res, n_star, spec["title"]
        taken = simulate(allt, n_star)
        plot_portfolio(key, spec["title"], legs, res[n_star], res[n_top], n_star, n_top, out / f"{TAG}_{key}_N.png")
        plot_legs(key, spec["title"], taken, allt, legs, n_star, Y[0], out / f"{TAG}_{key}_legs.png")
        cmp_items.append((key, spec["title"], res[n_star], n_star))
        wt = P0.wtxt(IS)
        # таблица выбора N
        md += [f"### {spec['title']} — {n_all} пар: {', '.join(legs)}", "",
               f"Окно портфеля: IS {wt} + 2026 (янв–авг) — пересечение окон ног (бриф §1.1, §8 п. 4); лимит N ∈ {{{', '.join(map(str, ns))}}}.", "",
               f"| N | USDT/год IS {wt} | PF ср · мин | просадка | пиковая маржа | необходимый капитал | доход на капитал, %/год | Калмар | пропущено сделок | 2026 |",
               "|---|---|---|---|---|---|---|---|---|---|"]
        for n in ns:
            r = res[n]
            tag = f"**{n}** ✔" if n == n_star else str(n)
            md.append(f"| {tag} | {r['py']:+,.0f} | {r['pfavg']:.2f} · {r['pfmin']:.2f} | {fmt(r['dd'])} | {fmt(r['mmax'])} | {fmt(r['cap'])} | {r['ret_cap']:.1f} | "
                      f"{r['calmar']:.2f} | {r['skip']:.0f} % | {r['s26']:+,.0f} |".replace(",", " "))
        r = res[n_star]
        md += ["", f"Выбрано N = {n_star}. Годы при N = {n_star} (прибыль / PF / сделок): " + " · ".join(f"{y} {c}" for y, c in zip(YEARS, r["yrs"]) if y in Y), "",
               ("| Метрика | без лимита (N = %d) | лимит N = %d |" if n_top == n_all else "| Метрика | лимит N = %d | лимит N = %d |") % (n_top, n_star), "|---|---|---|"]
        ra = res[n_top]
        rows = [(f"USDT/год IS {wt}", lambda x: f"{x['py']:+,.0f}"), (f"Итого {Y[0]}–2026, USDT", lambda x: f"{x['total']:+,.0f}"), ("2026 (янв–авг)", lambda x: f"{x['s26']:+,.0f}"),
                ("PF по годам ср · мин", lambda x: f"{x['pfavg']:.2f} · {x['pfmin']:.2f}"), (f"PF по всем сделкам IS {wt}", lambda x: f"{x['pf_all']:.2f}"),
                ("Доля прибыльных сделок", lambda x: f"{x['wr']:.0f} %"), ("Средняя сделка, USDT", lambda x: f"{x['avg']:+.1f}"), ("Сделок в год", lambda x: f"{x['nyr']:.0f}"),
                ("Пропущено сделок из-за лимита", lambda x: f"{x['skip']:.0f} %"), ("Макс. просадка, USDT (дата)", lambda x: f"{x['dd']:,.0f} ({x['dd_day']:%Y-%m-%d})"),
                ("Самая долгая просадка, дней", lambda x: f"{x['dd_days']}"), ("Калмар (USDT/год ÷ просадка)", lambda x: f"{x['calmar']:.2f}"),
                ("Шарп по дням (годовой)", lambda x: f"{x['sharpe']:.2f}"), ("Месяцев в плюсе", lambda x: f"{x['mon_pos']:.0f} %"),
                ("Худший месяц, USDT", lambda x: f"{x['mon_worst']:+,.0f}"), ("Макс. серия убыточных сделок", lambda x: f"{x['streak']}"),
                ("Пиковая маржа в позициях, USDT", lambda x: f"{x['mmax']:,.0f}"), ("Средняя маржа, когда есть позиции, USDT", lambda x: f"{x['mavg']:,.0f}"),
                ("Время с открытыми позициями", lambda x: f"{x['busy']:.0f} %"), ("Доход на пиковую маржу, %/год", lambda x: f"{x['ret_m']:.0f}"),
                ("Необходимый капитал (маржа + просадка), USDT", lambda x: f"{x['cap']:,.0f}"), ("Доход на необходимый капитал, %/год", lambda x: f"{x['ret_cap']:.1f}")]
        for name, f in rows:
            md.append(f"| {name} | {f(ra).replace(',', ' ')} | {f(r).replace(',', ' ')} |")
        daily_legs = pd.DataFrame({p: taken[taken["pair"] == p].groupby("day")["p"].sum() for p in legs}).fillna(0).resample("W").sum()
        c = daily_legs.corr().values
        iu = np.triu_indices(len(legs), 1)
        cr = f"средняя {np.nanmean(c[iu]):+.2f}, максимальная {np.nanmax(c[iu]):+.2f}" if len(iu[0]) else "— (одна нога)"
        md += ["", f"Корреляция недельных результатов ног (при N = {n_star}): {cr}.",
               "", f"| Пара | Конфиг | Сделок взято / всего | USDT/год IS {wt} при лимите | 2026 | USDT/год ноги на своём окне (без лимита) |", "|---|---|---|---|---|---|"]
        ml = P0.spec_ml(key, spec)
        for p in legs:
            cfg = spec["legs"][p][0]
            tk, al = taken[taken["pair"] == p], allt[allt["pair"] == p]
            od, oIS = P0.leg_df(T, cfg, p, ml), is_years(p, ml)
            own = f"{od.loc[od['y'].isin(oIS), 'p'].sum() / len(oIS):+,.0f} (IS {P0.wtxt(oIS)})"
            md.append(f"| {p} | `{cfg}` | {len(tk)} / {len(al)} | {tk.loc[tk['y'].isin(IS), 'p'].sum() / len(IS):+,.0f} | {tk.loc[tk['y'] == OOS, 'p'].sum():+,.0f} | "
                      f"{own} |".replace(",", " "))
        md.append("")
    if cmp_items:
        plot_compare(cmp_items, out / f"{TAG}_portfolios_N.png")
        plot_slots(curves, stars, titles, out / f"{TAG}_slots.png")
    print("\n".join(md))


if __name__ == "__main__":
    main()
