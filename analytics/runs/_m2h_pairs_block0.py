#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs §12.2 v4 — блок 0 добора эшелона 1 (без прогонов, по оценкам и zip; директор, 02.10.2026).

Режимы:
  t13       — таблица формата пользователя §12.1 для баз «чемпион» (6), носителей (12) и комбо `pp4s` (24): ML да / нет (гейт словами), слои словами,
              USDT/год факт (ср. стейк), экв. при плоском стейке 100 = доход на капитал % × N/год, PF ср по годам, PF мин, сделок/год, DD USDT, 2026, годы.
  months    — 2026 по месяцам: Σ / N / PF конфигов `--cfgs` и ход цены пары за месяц (закрытие последнего бара месяца к закрытию последнего бара прошлого).
  trades    — список сделок конфига `--cfgs` за годы `--years` (вход, сторона, Σ, причина выхода, длительность) и доля трёх лучших в Σ года.
  portfolio — портфель `--cfgs` по дневному результату (дата закрытия): Σ по годам, maxDD портфеля USDT, доля дней с ≥ 2 одновременными позициями,
              максимальная одновременная сумма стейков (с множителями сайзинга и докупкой — `stake_amount` сделки), корреляции дневного результата.
Запуск (docker VPS-2; монтировать analytics, configs, backtest_results, data → /freqtrade/data; PYTHONPATH=/freqtrade/analytics/runs):
  python _m2h_pairs_block0.py t13 | months --cfgs a,b | trades --cfgs a --years 2022,2023 | portfolio --cfgs a,b,c
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from _m2h_pairs_gen import CDIR, OUT, base_name, load_frames

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
DATA = Path("/freqtrade/data/binance/futures")
IS = ("2022", "2023", "2024", "2025")
YRS = IS + ("2026",)
PAIRS = ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND")
P3 = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv"]


# ── сделки из zip ────────────────────────────────────────────────────────────────────────────────────────────────
def trades(cfg: str, years=YRS) -> pd.DataFrame:
    rows = []
    for y in years:
        z = ZDIR / f"{cfg}_{y}.zip"
        if not z.exists():
            continue
        with zipfile.ZipFile(z) as f:
            nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
            d = json.loads(f.read(nm))
        for s in d["strategy"].values():
            for t in s["trades"]:
                rows.append((int(y), t["open_timestamp"], t["close_timestamp"], float(t["profit_abs"]), bool(t["is_short"]),
                             float(t.get("stake_amount") or np.nan), t.get("exit_reason", "")))
    return pd.DataFrame(rows, columns=["y", "open", "close", "p", "short", "stake", "exit"])


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)


# ── расшифровка конфига словами ─────────────────────────────────────────────────────────────────────────────────────
def describe(cfg: str) -> tuple[str, str]:
    """(ML словами, слои словами) по JSON конфига; для сида `<cfg>_sNN` без своего JSON — по исходному конфигу (сид на описание не влияет)."""
    f = CDIR / f"{cfg}.json"
    if not f.exists() and re.search(r"_s\d+$", cfg):
        f = CDIR / f"{re.sub(r'^pp3d_', '', re.sub(r'_s\d+$', '', cfg))}.json"
    c = json.loads(f.read_text())
    m = c["macross"]
    fr = f"{m['kind']} {m['short']}/{m['long']}, стоп {m['sl_mult']:g}, тейк {m['tp_mult']:g} ATR"
    if "freqai" not in c or m.get("gate") in (None, "none"):
        ml = "нет"
    else:
        heads = c["freqai"].get("macross_heads", [])
        hb, lb, g = m.get("head_bars") or {}, m.get("label_bars"), m.get("gate")
        H = lambda h: f"H{hb.get(h, lb)}"
        q, q2 = m.get("pred_quantile"), m.get("pred_quantile_2")
        if g == "slveto":
            ml = f"slveto: стоп-голова {H(heads[0])}, отсечь {round((1 - q) * 100)} %"
        elif g == "score":
            lam = m.get("score_lam") or 0
            ml = (f"score: {heads[0]} {H(heads[0])}, отсечь {round(q * 100)} %" if not lam
                  else f"score: {heads[0]} − {lam:g}·{heads[1]} {H(heads[0])}, отсечь {round(q * 100)} %")
        elif g == "and_up":
            ml = f"and_up: {heads[0]} {H(heads[0])} отсечь {round(q * 100)} % И {heads[1]} {H(heads[1])} отсечь {round((q2 or 0) * 100)} %"
        elif g == "argmax":
            ml = f"argmax {' / '.join(heads)} {H(heads[0])} (порог {q:g})"
        else:
            ml = f"{g}: {', '.join(heads)} (q {q}, q2 {q2})"
        f = c["freqai"]
        extra = []
        if f.get("train_period_days", 365) != 365:
            extra.append(f"обучение {f['train_period_days']} дн")
        if extra:
            ml += "; " + ", ".join(extra)
    lay = [fr, f"барьер {m['max_bars']}"]
    sz = m.get("sizing") or {}
    if "wtrend" in sz:
        lay.append(f"сайзинг нед. ×{sz['wtrend']['up']:g}/×{sz['wtrend']['down']:g}")
    if "vol" in sz:
        lay.append(f"сайзинг по воле {sz['vol']['lo']:g}/{sz['vol']['mid']:g}/{sz['vol']['hi']:g}")
    if "natr_target" in sz:
        lay.append(f"сайзинг ∝1/NATR цель {sz['natr_target']}")
    it = m.get("intra") or {}
    if it.get("enabled"):
        lay.append(f"докупка {'rate' if it.get('trigger') == 'rate' else 'закрытие'} откат {it['pullback_atr']:g} цель {it['target_atr']:g} ATR")
    if m.get("tp_trail_atr"):
        lay.append(f"тейк-трейл {m['tp_trail_atr']:g}")
    if m.get("runner_mode") == "trailc":
        lay.append(f"трейл по закрытиям {m.get('runner_trail_atr', 3):g}")
    elif m.get("runner_mode") == "th":
        lay.append("пока тренд жив")
    vs = m.get("vol_state") or {}
    if vs.get("gate_long") is not None:
        lay.append(f"фильтр vol_state {vs['gate_long']:g}")
    if m.get("dtrend_gate"):
        lay.append(f"фильтр dtrend {m['dtrend_gate'].get('max_q')}")
    if (m.get("regime") or {}).get("enabled"):
        lay.append(f"фильтр EmV p{m['regime'].get('gate_p')}")
    return ml, "; ".join(lay)


# ── t13 ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def money_row(r: pd.Series, ret: float, n_yr: float, dd_st: float, s_is: float) -> tuple[str, str, str]:
    avg = 100 * s_is / ret / (n_yr * 4) if ret and n_yr else np.nan
    fact = f"{s_is / 4:+.0f} ({avg:.0f})" if pd.notna(avg) else f"{s_is / 4:+.0f}"
    flat = f"{ret * n_yr:+.0f}"
    dd = f"{dd_st * avg:.0f}" if pd.notna(avg) and pd.notna(dd_st) else "—"
    return fact, flat, dd


def mode_t13() -> None:
    frames = load_frames()
    P1 = pd.read_csv(OUT / "p1/pp1_table.csv").set_index("cfg")
    U = pd.concat([pd.read_csv(OUT / f) for f in P3 + ["p4/pp4b_eval.csv"]], ignore_index=True).drop_duplicates("cfg", keep="last").set_index("cfg")
    S = pd.concat([pd.read_csv(OUT / f) for f in ("p3/pp3d_seeds.csv", "p4/pp4s_seeds.csv")], ignore_index=True).drop_duplicates("src", keep="last").set_index("src")
    plan = json.loads((OUT / "p4/plan.json").read_text())
    print("| Пара · вариант | ML | Слои | USDT/год факт (ср. стейк) | Экв. стейк 100, USDT/год | PF ср по годам | PF мин | Сделок/год | DD USDT | 2026 Σ | "
          "2022 | 2023 | 2024 | 2025 | Экв. стейк 100: мед / худший сид |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for p in PAIRS:
        bn = base_name(p, frames[p]["ch"])
        b = P1.loc[bn]
        pfavg = np.mean([b[f"PF{y}"] for y in IS])
        fact, flat, dd = money_row(b, b["ret_cap_pct"], b["N_yr"], b["DD_st"], b["S_IS"])
        _, lay = describe(bn)
        print(f"| {p} · база «чемпион» `{bn}` | нет | {lay} | {fact} | {flat} | {pfavg:.2f} | {b['PF_min']:.2f} | {b['N_yr']:.0f} | {dd} | "
              f"{b['S2026']:+.0f} | " + " | ".join(str(b[y]) for y in IS) + " | — |")
        rows = [(f"носитель {r}", plan[p][r]["src"]) for r in ("A", "B")] + \
               [("комбо", c) for c in plan.get("seeds", []) if c.startswith(f"pp4b_{p.lower()}_")]
        for lab, c in rows:
            r = U.loc[c]
            fact, flat, dd = money_row(r, r["ret_IS"], r["N_yr"], r["DD_st"], r["S_IS"])
            ml, lay = describe(c)
            sd = ""
            if c in S.index:
                s = S.loc[c]
                sd = f"{s['ret_IS_med'] * s['N_yr_med']:+.0f} / {s['ret_IS_min'] * s['N_yr_min']:+.0f}"
            print(f"| {p} · {lab} `{c}` | да — {ml} | {lay} | {fact} | {flat} | {r['PF_avg']:.2f} | {r['PF_min']:.2f} | {r['N_yr']:.0f} | {dd} | "
                  f"{r['S2026']:+.0f} | " + " | ".join(str(r[y]) for y in IS) + f" | {sd} |")


def lookup() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Все оценки ветки (фазы 3–5, добор) по имени конфига + таблица баз фазы 1."""
    evs = P3 + ["p3/pp3d_eval.csv", "p4/pp4b_eval.csv", "p5/pp5_eval.csv", "g0/pg0_eval.csv", "x6/px6_eval.csv", "x7/px7a_eval.csv", "x7/px7m_eval.csv", "x7/px7s_eval.csv", "g1/pg1_eval.csv", "x8/px8m_eval.csv", "x8/px8p_eval.csv", "x8/px8s_eval.csv", "u/pu_eval.csv", "p4/pp4s_eval.csv"]
    U = pd.concat([pd.read_csv(OUT / f) for f in evs if (OUT / f).exists()], ignore_index=True).drop_duplicates("cfg", keep="last").set_index("cfg")
    return U, pd.read_csv(OUT / "p1/pp1_table.csv").set_index("cfg")


def mode_rows(cfgs: list[str], header: bool = True, short: bool = False) -> None:
    """Строки формата §12.1 для произвольного списка конфигов (база фазы 1 — из `pp1_table.csv`, прочие — из оценок).
    `short`: ML — «нет» / «да», без колонки слоёв (слои описываются в заголовке блока)."""
    U, P1 = lookup()
    if header:
        lay_h = "" if short else " Слои |"
        print(f"| Вариант | ML |{lay_h} USDT/год факт (ср. стейк) | Экв. стейк 100, USDT/год | PF ср по годам | PF мин | Сделок/год | DD USDT | 2026 Σ | "
              "2022 | 2023 | 2024 | 2025 |")
        print("|---|---|" + ("" if short else "---|") + "---|---|---|---|---|---|---|---|---|---|---|")
    for c in cfgs:
        ml, lay = describe(c)
        if c in U.index:
            r = U.loc[c]
            ret, n, dd, s, pfa, pfm, s26 = r["ret_IS"], r["N_yr"], r["DD_st"], r["S_IS"], r["PF_avg"], r["PF_min"], r["S2026"]
        elif c in P1.index:
            r = P1.loc[c]
            ret, n, dd, s, pfm, s26 = r["ret_cap_pct"], r["N_yr"], r["DD_st"], r["S_IS"], r["PF_min"], r["S2026"]
            pfa = np.mean([r[f"PF{y}"] for y in IS])
        else:
            print(f"| `{c}` | нет оценки | | | | | | | | | | | | |")
            continue
        fact, flat, ddu = money_row(r, ret, n, dd, s)
        mlc = ("нет" if ml == "нет" else "да") if short else ("нет" if ml == "нет" else "да — " + ml)
        layc = "" if short else f" {lay} |"
        print(f"| `{c}` | {mlc} |{layc} {fact} | {flat} | {pfa:.2f} | {pfm:.2f} | {n:.0f} | {ddu} | {s26:+.0f} | "
              + " | ".join(str(r[y]) for y in IS) + " |")


def mode_cut(cfgs: list[str], years: list[str]) -> None:
    """База против комбо (`--cfgs база,комбо`): входы базы, отсечённые гейтом / фильтром (нет такого входа у комбо), оставленные (тот же бар входа)
    — их результат в базе и в комбо (выходы и стейки у комбо свои), и новые входы комбо (слот освободился). По годам `--years`, отсечённые — ещё по месяцам."""
    base, combo = cfgs[0], cfgs[1]
    for y in years:
        tb, tc = trades(base, (y,)), trades(combo, (y,))
        eb, ec = set(tb["open"]), set(tc["open"])
        kept_b, cut = tb[tb["open"].isin(ec)], tb[~tb["open"].isin(ec)]
        kept_c, new = tc[tc["open"].isin(eb)], tc[~tc["open"].isin(eb)]
        g = lambda t: f"Σ {t['p'].sum():+.0f} / N {len(t)} / PF {pf(t['p']):.2f} (лонг {t[~t['short']]['p'].sum():+.0f}, шорт {t[t['short']]['p'].sum():+.0f})"
        print(f"\n{base} → {combo}, {y}:")
        print(f"  база всего:                 {g(tb)}")
        print(f"  комбо всего:                {g(tc)}")
        print(f"  отсечённые входы базы:      {g(cut)}")
        print(f"  оставленные — в базе:       {g(kept_b)}")
        print(f"  оставленные — в комбо:      {g(kept_c)}")
        print(f"  новые входы комбо:          {g(new)}")
        if len(cut):
            m = pd.to_datetime(cut["open"], unit="ms", utc=True).dt.strftime("%Y-%m")
            print("  отсечённые по месяцам входа: " + " | ".join(f"{k} {v['p'].sum():+.0f}/{len(v)}" for k, v in cut.groupby(m)))


# ── months ──────────────────────────────────────────────────────────────────────────────────────────────────────
def price_months(p: str) -> pd.Series:
    df = pd.read_feather(DATA / f"{p}_USDT_USDT-2h-futures.feather")
    s = df.set_index(pd.to_datetime(df["date"], utc=True))["close"].resample("MS").last()
    return (s.pct_change() * 100).loc["2026-01-01":]


def mode_months(cfgs: list[str]) -> None:
    for c in cfgs:
        p = json.loads((CDIR / f"{c}.json").read_text())["exchange"]["pair_whitelist"][0].split("/")[0]
        t = trades(c, ("2026",))
        px = price_months(p)
        t["m"] = pd.to_datetime(t["close"], unit="ms", utc=True).dt.to_period("M").astype(str) if len(t) else []
        print(f"\n{c} ({p}) 2026: Σ {t['p'].sum():+.0f} / N {len(t)} / PF {pf(t['p']):.2f}")
        for ts, chg in px.items():
            mm = ts.strftime("%Y-%m")
            g = t[t["m"] == mm] if len(t) else t
            print(f"  {mm}: цена {chg:+.1f} % | Σ {g['p'].sum():+.0f} / N {len(g)} / PF {pf(g['p']):.2f}"
                  f" | лонг {g[~g['short']]['p'].sum():+.0f} / шорт {g[g['short']]['p'].sum():+.0f}")


# ── trades ──────────────────────────────────────────────────────────────────────────────────────────────────────
def mode_trades(cfgs: list[str], years: list[str]) -> None:
    for c in cfgs:
        for y in years:
            t = trades(c, (y,)).sort_values("open")
            tot = t["p"].sum()
            top3 = t["p"].nlargest(3).sum()
            print(f"\n{c} {y}: Σ {tot:+.1f}, N {len(t)}, PF {pf(t['p']):.2f}; три лучшие {top3:+.1f} ({100 * top3 / tot:.0f} % Σ)")
            for _, r in t.iterrows():
                o = pd.to_datetime(r["open"], unit="ms", utc=True)
                dur = (r["close"] - r["open"]) / 3_600_000
                print(f"  {o:%Y-%m-%d %H:%M} {'S' if r['short'] else 'L'} {r['p']:+8.1f} стейк {r['stake']:6.1f} {dur:5.0f} ч {r['exit']}")


# ── portfolio ───────────────────────────────────────────────────────────────────────────────────────────────────
def mode_portfolio(cfgs: list[str]) -> None:
    T = {c: trades(c) for c in cfgs}
    idx = pd.date_range("2022-01-01", "2026-09-01", freq="D", inclusive="left", tz="UTC")
    D = pd.DataFrame({c: (t.groupby(pd.to_datetime(t["close"], unit="ms", utc=True).dt.floor("D"))["p"].sum().reindex(idx, fill_value=0.0)
                          if len(t) else pd.Series(0.0, index=idx)) for c, t in T.items()})
    D["портфель"] = D[cfgs].sum(axis=1)
    print("=== Σ по годам (USDT) ===")
    print(D.groupby(D.index.year).sum().round(0).to_string())
    eq = D["портфель"].cumsum()
    dd = (eq.cummax() - eq)
    print(f"\nmaxDD портфеля (по дневному закрытому результату) {dd.max():.0f} USDT, дата {dd.idxmax():%Y-%m-%d}; итог {eq.iloc[-1]:+.0f}")
    for y in (2022, 2023, 2024, 2025, 2026):
        e = D.loc[str(y), "портфель"].cumsum()
        print(f"  {y}: Σ {e.iloc[-1]:+.0f}, maxDD внутри года {(e.cummax() - e).max():.0f}")
    ev = []
    for c, t in T.items():
        for _, r in t.iterrows():
            ev += [(r["open"], 1, r["stake"]), (r["close"], -1, -r["stake"])]
    ev.sort(key=lambda x: (x[0], x[1]))
    n = s = nmax = smax = 0
    for _, dn, ds in ev:
        n += dn
        s += ds
        nmax, smax = max(nmax, n), max(smax, s)
    days2 = 0
    for d0 in idx:
        a, b = d0.value // 10**6, (d0 + pd.Timedelta(days=1)).value // 10**6
        k = sum(int(((t["open"] < b) & (t["close"] > a)).any()) for t in T.values())
        days2 += k >= 2
    print(f"\nмакс. одновременных позиций {nmax}; макс. одновременная сумма стейков {smax:.0f} USDT; дней с ≥ 2 конфигами в позиции "
          f"{days2} из {len(idx)} ({100 * days2 / len(idx):.0f} %)")
    print("\n=== корреляция дневного результата 2022–2025 ===")
    print(D.loc["2022":"2025", cfgs].corr().round(2).to_string())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["t13", "months", "trades", "portfolio", "rows", "cut"])
    ap.add_argument("--cfgs", default="")
    ap.add_argument("--years", default="2022,2023")
    ap.add_argument("--short", action="store_true")
    a = ap.parse_args()
    cfgs = [c for c in a.cfgs.split(",") if c]
    if a.mode == "t13":
        mode_t13()
    elif a.mode == "months":
        mode_months(cfgs)
    elif a.mode == "trades":
        mode_trades(cfgs, a.years.split(","))
    elif a.mode == "rows":
        mode_rows(cfgs, short=a.short)
    elif a.mode == "cut":
        mode_cut(cfgs, a.years.split(","))
    else:
        mode_portfolio(cfgs)


if __name__ == "__main__":
    main()
