"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026), фаза 1a (только SUI) — КОПИЯ `_m2h_v2_select.py` (исходник не меняется). Отличия:
  • IS-годы правила — 2024–2025 вместо «4 полных года 2022–2025» (бриф §4, фаза 1a; у SUI 2h-данные с 2023-05-03);
  • карта по умолчанию — `m2h/t4/one_map/one_map_by_year.csv` (тот же `_m2h_one_map.py` и та же сетка, что карта v2:
    вид {ema, sma, wma}, крест {5/20, 8/34, 10/40, 10/50, 20/100}, стоп {0.75…3}, тейк {1…6}, горизонт {12, 24, 48, 72, 96});
  • шаблона `m2o_sui.json` нет — шаблон конфига = `v2b_op_r2.json` (у чемпионов v2b пар различается только `pair_whitelist`,
    проверено 19.10 diff по v2b_op_r2 / v2b_xrp_r2 / m2o_op), whitelist → `<ПАРА>/USDT:USDT`; `prev` нет (прежней версии §10 у SUI нет);
  • справочные колонки — usdt 2023 (неполный год) и 2026.
Выход: `v2b_sui_r1`, `v2b_sui_r2` (замена отсутствующего чемпиона v2b) + очередь `t4/v2_select/run_queue_v2b_sui.tsv`.

Фабрика MACross-2H v2 — этап 1: выбор версий пар по расширенной one-карте и конфиги стенда.

Вход: карта v2 (`one_map_v2/one_map_by_year.csv`: kind × крест × SL × TP × hb, режим one).
Правило (бриф v2 §1–§2, как §8): на пару — топ-2 по Σusdt IS 2022–2025 среди версий с полными
4 IS-годами (аннотации: мин PF_usdt, IS-лет с PF_usdt ≥ 1.15, N/год, 2021/2026, ранг прежней версии
§10 в новой карте). Конфиги стенда: `v2b_<пара>_r1`, `v2b_<пара>_r2` (шаблон `m2o_<пара>.json`,
прогрев 2400) и `v2b_<пара>_prev` — прежняя версия §10 как контроль преемственности.

ЗАПУСК (VPS-2, docker; analytics и configs примонтированы)
  python3 analytics/runs/_m2h_v2_select.py --write-configs
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2024, 2025)                  # эшелон 4, SUI: IS без ML 2024–2025 (бриф §1.1)
TEMPLATE: str = "v2b_op_r2"                                # шаблон конфига стенда (у SUI нет m2o_sui.json)
GATE: float = 1.15


def rank_versions(t: pd.DataFrame) -> pd.DataFrame:
    """Σ IS, аннотации, ранг внутри пары по всем версиям карты."""
    keys = ["pair", "kind", "cross", "sl", "tp", "hb"]
    is_t = t[t.year.isin(IS_YEARS)]
    g = (is_t.groupby(keys)
         .agg(years=("year", "nunique"), n_is=("n", "sum"), usdt_is=("usdt", "sum"),
              pf_min=("pf_usdt", "min"), years_ge_gate=("pf_usdt", lambda s: int((s >= GATE).sum())))
         .reset_index())
    g = g[g.years == len(IS_YEARS)].copy()
    g["n_year"] = (g.n_is / len(IS_YEARS)).round(0)
    pfy = is_t.pivot_table(index=keys, columns="year", values="pf_usdt", aggfunc="first")
    g = g.merge(pfy.reset_index(), on=keys, how="left")
    g["pf_years"] = g.apply(lambda r: "/".join(f"{r[y]:.2f}" for y in IS_YEARS), axis=1)
    g = g.drop(columns=list(IS_YEARS))
    info = (t[t.year.isin((2023, 2026))].pivot_table(index=keys, columns="year", values="usdt", aggfunc="sum")
            .rename(columns={2023: "usdt_2023", 2026: "usdt_2026"}).reset_index())
    g = g.merge(info, on=keys, how="left")
    g["rank"] = g.groupby("pair")["usdt_is"].rank(ascending=False, method="first")
    g["n_versions"] = g.groupby("pair")["usdt_is"].transform("size")
    return g.sort_values(["pair", "rank"])


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: выбор версий и конфиги этапа 1")
    ap.add_argument("--map", default="/freqtrade/analytics/runs/m2h/t4/one_map/one_map_by_year.csv")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/t4/v2_select")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--top", type=int, default=2)
    ap.add_argument("--write-configs", dest="write_configs", action="store_true")
    args = ap.parse_args()
    out, cdir = Path(args.out), Path(args.configs)
    out.mkdir(parents=True, exist_ok=True)

    t = pd.read_csv(args.map)
    if "kind" not in t.columns:
        t["kind"] = "ema"
    g = rank_versions(t)
    g.to_csv(out / "v2_versions_all.csv", index=False)
    top = g[g["rank"] <= args.top].copy()

    # прежняя версия §10 (m2o_<пара>.json): её ранг в новой карте
    prev_rows = []
    for pair in top.pair.unique():
        src = cdir / f"m2o_{pair.lower()}.json"
        if not src.exists():
            continue
        m = json.loads(src.read_text())["macross"]
        cross = f"{m.get('kind', 'ema')[0]}{m['short']}/{m['long']}"
        hit = g[(g.pair == pair) & (g.cross == cross) & (g.sl == float(m["sl_mult"])) & (g.tp == float(m["tp_mult"])) & (g.hb == int(m["max_bars"]))]
        prev_rows.append({"pair": pair, "prev_version": f"{cross} {m['sl_mult']}/{m['tp_mult']} hb{m['max_bars']}",
                          "prev_rank": int(hit["rank"].iloc[0]) if len(hit) else -1,
                          "prev_usdt_is": round(float(hit.usdt_is.iloc[0])) if len(hit) else np.nan})
    prev = pd.DataFrame(prev_rows)
    top.to_csv(out / "v2_top.csv", index=False)
    prev.to_csv(out / "v2_prev_rank.csv", index=False)

    pd.set_option("display.width", 260)
    cols = ["pair", "rank", "kind", "cross", "sl", "tp", "hb", "usdt_is", "pf_years", "pf_min", "years_ge_gate", "n_year",
            "usdt_2023", "usdt_2026", "n_versions"]
    print("=== v2 этап 0: топ-версии на пару по расширенной one-карте (Σusdt IS 2024–2025, эшелон 4) ===")
    print("(справочно: usdt_2023 — неполный год, usdt_2026 — вне отбора) ===")
    print(top[cols].to_string(index=False))
    print("\n=== прежняя версия §10 в новой карте ===")
    print(prev.to_string(index=False))
    r1 = top[top["rank"] == 1]
    print(f"\nпар: {top.pair.nunique()}; версий на пару: {int(g.n_versions.iloc[0])}; у ранга 1 kind≠ema: "
          f"{int((r1.kind != 'ema').sum())}, hb72: {int((r1.hb == 72).sum())}, крест 10/40: {int(r1.cross.str.endswith('10/40').sum())}; "
          f"PF_usdt ≥ {GATE} во всех IS-годах у ранга 1: {int((r1.years_ge_gate == len(IS_YEARS)).sum())}")

    if args.write_configs:
        queue: list[str] = []
        for _, r in top.iterrows():
            src = cdir / f"{TEMPLATE}.json"                    # эшелон 4: шаблон v2b_op_r2, whitelist → пара
            c = copy.deepcopy(json.loads(src.read_text()))
            c["exchange"]["pair_whitelist"] = [f"{r.pair}/USDT:USDT"]
            sp, lp = r.cross[1:].split("/")
            c["macross"].update({"kind": r.kind, "short": int(sp), "long": int(lp),
                                 "sl_mult": float(r.sl), "tp_mult": float(r.tp), "max_bars": int(r.hb)})
            c["startup_candle_count"] = 2400
            name = f"v2b_{r.pair.lower()}_r{int(r['rank'])}"
            c["bot_name"] = f"MACross-2H-{name}"
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"g1\tm2h/{name}\t-\tbase")
        for pair in top.pair.unique():
            src = cdir / f"m2o_{pair.lower()}.json"
            if not src.exists():
                continue
            c = copy.deepcopy(json.loads(src.read_text()))
            c["startup_candle_count"] = 2400
            name = f"v2b_{pair.lower()}_prev"
            c["bot_name"] = f"MACross-2H-{name}"
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"g1\tm2h/{name}\t-\tbase")
        (out / "run_queue_v2b_sui.tsv").write_text("\n".join(queue) + "\n")
        print(f"конфигов стенда этапа 1: {len(queue)} → {cdir}; очередь {out}/run_queue_v2b_sui.tsv")


if __name__ == "__main__":
    main()
