"""
Ветка MACross-2H — переотбор SL/TP под короткий тайм-барьер (решение пользователя 06.09.2026,
журнал §22.2). Вход: one-карта (`one_map/one_map_by_year.csv`, горизонты 12/24/48/96 свечей) +
досчёт (`one_map_short/one_map_by_year.csv`, горизонты 6/18). Для каждой пары × горизонта
{6, 12, 18, 24} свечей (12/24/36/48 ч) — ранжирование версий (крест × SL × TP) по правилу §8:
максимум Σusdt IS 2022–2025 среди версий с полными 4 IS-годами; аннотации: мин PF_usdt по
IS-годам, число IS-лет с PF_usdt ≥ 1.15, N в год, честные 2021/2026.

Выход: `short_select_top3.csv` (топ-3 на пару × горизонт по всем парам карты) и, при
`--write-configs`, конфиги стенда `configs/pairs/m2h/m2ts_<пара>_b<hb>_r<rank>.json` (шаблон —
`m2o_<пара>.json`, прогрев 2400) и очередь `run_queue_m2ts.tsv` для оркестратора (база без ML).

ЗАПУСК (VPS-2, docker; analytics и configs примонтированы в /freqtrade)
  python3 analytics/runs/_m2h_short_select.py --pairs DASH,XLM,SOL,LTC,AVAX,SUSHI,ADA,1INCH,AAVE,ARPA \
      --top 2 --write-configs
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
SHORT_HB: tuple[int, ...] = (6, 12, 18, 24)
GATE: float = 1.15


def load_map(*paths: Path) -> pd.DataFrame:
    """Объединить карты по годам (разные наборы горизонтов), убрать дубли ячеек."""
    parts = [pd.read_csv(p) for p in paths if p.exists()]
    t = pd.concat(parts, ignore_index=True)
    return t.drop_duplicates(subset=["pair", "cross", "sl", "tp", "hb", "year"], keep="last")


def rank_versions(t: pd.DataFrame) -> pd.DataFrame:
    """Σ IS, аннотации и ранг внутри пара × горизонт."""
    keys = ["pair", "cross", "sl", "tp", "hb"]
    is_t = t[t.year.isin(IS_YEARS)]
    g = (is_t.groupby(keys)
         .agg(years=("year", "nunique"), n_is=("n", "sum"), n_min=("n", "min"),
              usdt_is=("usdt", "sum"), pf_min=("pf_usdt", "min"), pf_med=("pf_usdt", "median"),
              years_ge_gate=("pf_usdt", lambda s: int((s >= GATE).sum())))
         .reset_index())
    g = g[g.years == len(IS_YEARS)].copy()
    g["n_year"] = (g.n_is / len(IS_YEARS)).round(0)
    pfy = is_t.pivot_table(index=keys, columns="year", values="pf_usdt", aggfunc="first")
    g = g.merge(pfy.reset_index(), on=keys, how="left")
    g["pf_years"] = g.apply(lambda r: "/".join(f"{r[y]:.2f}" for y in IS_YEARS), axis=1)
    g = g.drop(columns=list(IS_YEARS))
    info = (t[t.year.isin((2021, 2026))].pivot_table(index=keys, columns="year", values="usdt", aggfunc="sum")
            .rename(columns={2021: "usdt_2021", 2026: "usdt_2026"}).reset_index())
    g = g.merge(info, on=keys, how="left")
    g["rank"] = g.groupby(["pair", "hb"])["usdt_is"].rank(ascending=False, method="first")
    return g.sort_values(["pair", "hb", "rank"])


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: переотбор SL/TP под короткий барьер")
    ap.add_argument("--map", default="/freqtrade/analytics/runs/m2h/one_map/one_map_by_year.csv")
    ap.add_argument("--map-short", dest="map_short",
                    default="/freqtrade/analytics/runs/m2h/one_map_short/one_map_by_year.csv")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/short_select")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--pairs", default="", help="пары для стенда через запятую (пусто — только таблица)")
    ap.add_argument("--top", type=int, default=2, help="сколько версий на пару × горизонт ставить на стенд")
    ap.add_argument("--write-configs", dest="write_configs", action="store_true")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    t = load_map(Path(args.map), Path(args.map_short))
    t = t[t.hb.isin(SHORT_HB)]
    g = rank_versions(t)
    top3 = g[g["rank"] <= 3]
    top3.to_csv(out / "short_select_top3.csv", index=False)

    pd.set_option("display.width", 250)
    cols = ["pair", "hb", "rank", "cross", "sl", "tp", "usdt_is", "pf_years", "pf_min", "years_ge_gate",
            "n_year", "usdt_2021", "usdt_2026"]
    pairs = [p.strip().upper() for p in args.pairs.split(",") if p.strip()]
    show = top3[top3.pair.isin(pairs)] if pairs else top3[top3["rank"] == 1]
    print("=== Карта one, короткие горизонты: лучшие версии (крест × SL × TP) на пару × горизонт, Σusdt IS ===")
    print(show[cols].to_string(index=False))
    best = g[g["rank"] == 1]
    print(f"\nверсий с 4 IS-годами: {len(g)}; пар: {g.pair.nunique()}; "
          f"лучших с PF_usdt ≥ {GATE} во всех 4 IS-годах: {int((best.years_ge_gate == 4).sum())} из {len(best)}")

    if args.write_configs and pairs:
        cdir = Path(args.configs)
        queue: list[str] = []
        sel = g[(g.pair.isin(pairs)) & (g["rank"] <= args.top)]
        for _, r in sel.iterrows():
            src = cdir / f"m2o_{r.pair.lower()}.json"
            if not src.exists():
                print(f"нет шаблона {src}")
                continue
            c = copy.deepcopy(json.loads(src.read_text()))
            sp, lp = r.cross[1:].split("/")
            c["macross"].update({"kind": "ema", "short": int(sp), "long": int(lp),
                                 "sl_mult": float(r.sl), "tp_mult": float(r.tp), "max_bars": int(r.hb)})
            c["startup_candle_count"] = 2400
            name = f"m2ts_{r.pair.lower()}_b{int(r.hb):02d}_r{int(r['rank'])}"
            c["bot_name"] = f"MACross-2H-{name}"
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"g1\tm2h/{name}\t-\tbase")
        (out / "run_queue_m2ts.tsv").write_text("\n".join(queue) + "\n")
        print(f"конфигов стенда: {len(queue)} → {cdir}; очередь {out}/run_queue_m2ts.tsv")


if __name__ == "__main__":
    main()
