#!/usr/bin/env python3
"""
Сводка этапа 1 гипотезы «выход по слому быстрой EMA после доли тейка» (ZEC 2h, 25.09.2026).

Читает выходы `_m2h_zec_maturn.py` (каталог `--dir`) и печатает текстовые таблицы:
  1) база носителей по годам (N, Σ USDT, PF);
  2) ключевые варианты без фильтров углов (θ = 0, «до» любое) — Δ по носителю × году;
  3) вся сетка: по варианту — Δ по 7 носителям за 5 лет, число носитель-лет с Δ > 0 из 35,
     карта крестов Δ в ATR по годам;
  4) события «первый слом EMA после взвода»: корзины «угол до» × «угол после» — сколько событий,
     средняя/суммарная разница «выход на сломе − исходный выход» в ATR, доля событий без потери.
"""
from __future__ import annotations

import argparse
import math
import os

import numpy as np
import pandas as pd

YEARS = [2022, 2023, 2024, 2025, 2026]
CARR = ["zcb_A_k4", "zcb_B_k4", "zcs_A_k4_s44", "zcs_A_k4_s46", "zcs_B_k4_s44", "zcs_B_k4_s46", "zbl_k4"]
SHORT = {"zcb_A_k4": "A42", "zcb_B_k4": "B42", "zcs_A_k4_s44": "A44", "zcs_A_k4_s46": "A46",
         "zcs_B_k4_s44": "B44", "zcs_B_k4_s46": "B46", "zbl_k4": "база"}


def deg(g: float) -> str:
    """Наклон ATR/бар → «угол» в градусах при соглашении 1 ATR/бар = 45°."""
    return f"{math.degrees(math.atan(g)):.0f}°"


def base_table(cy: pd.DataFrame) -> str:
    """База носителей: N / Σ / PF по годам (из любой строки варианта — base одинаков)."""
    v0 = cy["variant"].iloc[0]
    b = cy[cy["variant"] == v0]
    lines = ["носитель | " + " | ".join(f"{y}: N Σ PF" for y in YEARS) + " | Σ 5 лет"]
    for c in CARR:
        r = b[b["carrier"] == c].set_index("year")
        cells = [f"{int(r.loc[y, 'n'])} {r.loc[y, 'base']:+.0f} {r.loc[y, 'pf_base']:.2f}" if y in r.index else "—"
                 for y in YEARS]
        lines.append(f"{SHORT[c]} | " + " | ".join(cells) + f" | {r['base'].sum():+.0f}")
    return "\n".join(lines)


def variant_by_year(cy: pd.DataFrame, variants: list[str]) -> str:
    """Δ USDT по носителю × году для списка вариантов (+ сколько сделок сработало правило)."""
    lines = ["вариант | носитель | " + " | ".join(str(y) for y in YEARS) + " | ΣΔ | Σ было→стало | PF мин было→стало | сработало"]
    for v in variants:
        s = cy[cy["variant"] == v]
        for c in CARR:
            r = s[s["carrier"] == c].set_index("year")
            if r.empty:
                continue
            cells = [f"{r.loc[y, 'delta']:+.0f}" if y in r.index else "—" for y in YEARS]
            pmin_b = r.loc[[y for y in YEARS if y < 2026 and y in r.index], "pf_base"].min()
            pmin_n = r.loc[[y for y in YEARS if y < 2026 and y in r.index], "pf_new"].min()
            lines.append(f"{v} | {SHORT[c]} | " + " | ".join(cells)
                         + f" | {r['delta'].sum():+.0f} | {r['base'].sum():+.0f}→{r['new'].sum():+.0f}"
                         + f" | {pmin_b:.2f}→{pmin_n:.2f} | {int(r['fired'].sum())}")
    return "\n".join(lines)


def grid_summary(cy: pd.DataFrame, xy: pd.DataFrame) -> pd.DataFrame:
    """По варианту: ΣΔ по каждому носителю за 5 лет, число носитель-лет с Δ>0 (из 35) и Δ<0,
    медиана ΣΔ по носителям, карта крестов ΣΔ ATR и годы с Δ>0."""
    rows = []
    for v, s in cy.groupby("variant"):
        per_c = s.groupby("carrier")["delta"].sum()
        pos = int((s["delta"] > 0.5).sum())
        neg = int((s["delta"] < -0.5).sum())
        x = xy[xy["variant"] == v].set_index("year")
        rows.append(dict(variant=v, med_carrier=float(per_c.median()), min_carrier=float(per_c.min()),
                         max_carrier=float(per_c.max()), carriers_pos=int((per_c > 0.5).sum()),
                         cy_pos=pos, cy_neg=neg, fired=int(s["fired"].sum()),
                         **{f"d_{SHORT[c]}": float(per_c.get(c, np.nan)) for c in CARR},
                         x_sum=float(x["delta"].sum()), x_years_pos=int((x["delta"] > 0.05).sum()),
                         x_years_neg=int((x["delta"] < -0.05).sum()),
                         **{f"x{y}": float(x.loc[y, "delta"]) if y in x.index else np.nan for y in YEARS},
                         x_fired=int(x["fired"].sum())))
    return pd.DataFrame(rows)


def slope_bins(ev: pd.DataFrame, src: str, act: float, field: str) -> str:
    """Корзины «до» × «после» для событий источника src при взводе act.

    field = delta_add_atr (режим add: выход на сломе минус исходный выход, только если слом раньше
    исходного выхода; иначе 0)."""
    e = ev[(ev["src"] == src) & (ev["act"] == act) & ev["before"].notna()].copy()
    if field == "delta_add_atr":
        e = e[e["turn_before_orig"]]           # только события, где слом раньше исходного выхода
    else:
        e = e[e["solo_changed"]]               # только события, где solo меняет выход
    if e.empty:
        return f"{src} act {act}: событий нет"
    b_edges = [-np.inf, 0.0, 0.2, 0.4, 0.6, np.inf]
    a_edges = [-np.inf, -0.3, -0.2, -0.1, -0.05, 0.0]
    e["b_bin"] = pd.cut(e["before"], b_edges, right=False)
    e["a_bin"] = pd.cut(e["after"], a_edges, right=False)
    lines = [f"{src}, взвод {act}×TP, {field}: событий {len(e)}; Σ = {e[field].sum():+.1f} ATR; "
             f"средняя {e[field].mean():+.2f} ATR; без потери (≥0) {100 * (e[field] >= 0).mean():.0f}%"]
    lines.append("«до» \\ «после» | " + " | ".join(str(c) for c in e["a_bin"].cat.categories) + " | все")
    for bb in e["b_bin"].cat.categories:
        cells = []
        for ab in list(e["a_bin"].cat.categories) + [None]:
            m = (e["b_bin"] == bb) & ((e["a_bin"] == ab) if ab is not None else True)
            x = e.loc[m, field]
            cells.append("—" if len(x) == 0 else f"{len(x)}: {x.sum():+.1f} (≥0 {100 * (x >= 0).mean():.0f}%)")
        lines.append(f"{bb} | " + " | ".join(cells))
    x = e[field]
    lines.append("все | " + " | ".join(
        (lambda xx: "—" if len(xx) == 0 else f"{len(xx)}: {xx.sum():+.1f} (≥0 {100 * (xx >= 0).mean():.0f}%)")(
            e.loc[e["a_bin"] == ab, field]) for ab in e["a_bin"].cat.categories)
        + f" | {len(x)}: {x.sum():+.1f}")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/w/analytics/runs/m2h/maturn")
    args = ap.parse_args()
    cy = pd.read_csv(os.path.join(args.dir, "carrier_year_variant.csv"))
    xy = pd.read_csv(os.path.join(args.dir, "cross_year_variant.csv"))
    ev = pd.read_csv(os.path.join(args.dir, "turn_events.csv"))

    print("=== 1. База носителей (без изменения выхода) ===")
    print(base_table(cy))
    x0 = xy[xy["variant"] == xy["variant"].iloc[0]].set_index("year")
    print("карта крестов (ATR, вход на каждом кресте): " +
          " | ".join(f"{y}: N {int(x0.loc[y, 'n'])} Σ {x0.loc[y, 'base']:+.1f} PF {x0.loc[y, 'pf_base']:.2f}"
                     for y in YEARS))

    key = [f"add_a{a:g}_t0_b∞-∞" for a in (0.5, 0.7, 0.8, 0.9)] + \
          [f"solo_a{a:g}_t0_b∞-∞" for a in (0.7, 0.9, 1.0)] + [f"fixtp_a{a:g}" for a in (0.7, 0.9)]
    print("\n=== 2. Ключевые варианты без фильтров углов: Δ USDT к базе по носителю × году ===")
    print(variant_by_year(cy, key))

    gs = grid_summary(cy, xy)
    gs.to_csv(os.path.join(args.dir, "grid_summary.csv"), index=False)
    print(f"\n=== 3. Сетка ({len(gs)} вариантов) — сводка сохранена в grid_summary.csv ===")
    for mode in ("add", "solo", "fixtp"):
        g = gs[gs["variant"].str.startswith(mode)]
        print(f"{mode}: вариантов {len(g)}; медиана ΣΔ по носителям > 0 у {int((g['med_carrier'] > 0).sum())}; "
              f"все 7 носителей ΣΔ > 0 у {int((g['carriers_pos'] == 7).sum())}; "
              f"карта крестов ΣΔ > 0 у {int((g['x_sum'] > 0).sum())}; "
              f"карта Δ>0 во всех 5 годах у {int((g['x_years_pos'] == 5).sum())}")
    cols = ["variant", "med_carrier", "min_carrier", "carriers_pos", "cy_pos", "cy_neg", "fired",
            "x_sum", "x_years_pos", "x2022", "x2023", "x2024", "x2025", "x2026"]
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    pd.set_option("display.max_rows", 200)
    print("\nтоп-25 по медиане ΣΔ носителей:")
    print(gs.sort_values("med_carrier", ascending=False)[cols].head(25).round(1).to_string(index=False))
    print("\nтоп-25 по карте крестов ΣΔ ATR:")
    print(gs.sort_values("x_sum", ascending=False)[cols].head(25).round(1).to_string(index=False))

    print("\n=== 4. События «первый слом EMA после взвода»: разница выход на сломе − исходный выход, ATR ===")
    print("(корзины «до» и «после» — ATR/бар; 0.2 ≈ 11°, 0.4 ≈ 22°, 0.6 ≈ 31° при 1 ATR/бар = 45°)")
    for field in ("delta_add_atr", "delta_solo_atr"):
        for src in ("cross", "zbl_k4", "zcb_B_k4", "zcb_A_k4"):
            for act in (0.7, 0.9, 1.0):
                if field == "delta_add_atr" and act >= 1.0:
                    continue
                print()
                print(slope_bins(ev, src, act, field))

    print("\n=== 5. Режим solo против контроля «тейк снят, правила нет» (notp): вклад самого слома EMA ===")
    nt = cy[cy["variant"] == "notp"].set_index(["carrier", "year"])
    print("notp к базе, Δ USDT: " + " ; ".join(
        f"{SHORT[c]} " + "/".join(f"{nt.loc[(c, y), 'delta']:+.0f}" for y in YEARS if (c, y) in nt.index)
        + f" Σ {nt.loc[c]['delta'].sum():+.0f}" for c in CARR))
    xn = xy[xy["variant"] == "notp"].set_index("year")
    print("notp карта крестов Δ ATR: " + " / ".join(f"{y} {xn.loc[y, 'delta']:+.1f}" for y in YEARS)
          + f" Σ {xn['delta'].sum():+.1f}")
    solo = gs[gs["variant"].str.startswith("solo_")].copy()
    ntc = {SHORT[c]: nt.loc[c]["delta"].sum() for c in CARR}
    for c in CARR:
        solo[f"vs_notp_{SHORT[c]}"] = solo[f"d_{SHORT[c]}"] - ntc[SHORT[c]]
    vc = [f"vs_notp_{SHORT[c]}" for c in CARR]
    solo["vs_notp_med"] = solo[vc].median(axis=1)
    solo["vs_notp_pos"] = (solo[vc] > 0.5).sum(axis=1)
    solo["x_vs_notp"] = solo["x_sum"] - xn["delta"].sum()
    solo.to_csv(os.path.join(args.dir, "solo_vs_notp.csv"), index=False)
    print(f"solo-вариантов {len(solo)}: медиана по носителям лучше notp у {int((solo['vs_notp_med'] > 0).sum())}; "
          f"лучше notp у всех 7 носителей — {int((solo['vs_notp_pos'] == 7).sum())}; "
          f"карта крестов лучше notp — {int((solo['x_vs_notp'] > 0).sum())}")
    print(solo.sort_values("vs_notp_med", ascending=False)[["variant", "vs_notp_med", "vs_notp_pos", "x_vs_notp", "fired"] + vc]
          .head(20).round(0).to_string(index=False))


if __name__ == "__main__":
    main()
