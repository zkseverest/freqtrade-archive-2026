"""
Grid 1h / 2h / 4h, часть 3, v·2 (блок N, бриф §2.2): лимит одновременных сделок по отдельным стратегиям — 1h {4, 6, 8, 12}, 2h {4, 6, 8}, 4h {3, 4, 6} при приоритете
«ранг ATR %» (опора); на опорном лимите (1h 6, 2h 6, 4h 4) — приоритеты «первый пришёл» (порядок пар) и «глубина сетапа». Плечо 3, ликвидации path.
Контроли: случайный отсев той же доли попыток (200 розыгрышей), разложение kept / dropped / new против цепочки без лимита. Ряды — как v_0 (кэш кандидатов общий).
    python3 analytics/runs/grid_range/gv_specs/mk_v2.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
GRID = {"F1аП": ([4, 6, 8, 12], 6), "F1аL": ([4, 6, 8, 12], 6), "F1аML": ([4, 6, 8, 12], 6),
        "К1": ([4, 6, 8], 6), "ft№1": ([4, 6, 8], 6), "F4в": ([3, 4, 6], 4), "F4вML": ([3, 4, 6], 4)}


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    chains = []
    for s, (lims, ref) in GRID.items():
        for n in lims:
            chains.append({"name": f"{s}·N{n}·rank", "series": [s], "limit": n, "prio": "rank", "lev": "3", "liq": "path", "draws_skip": 200, "decomp": 1})
        for pr in ("first", "depth"):
            chains.append({"name": f"{s}·N{ref}·{pr}", "series": [s], "limit": ref, "prio": pr, "lev": "3", "liq": "path", "draws_skip": 200, "decomp": 1})
    json.dump({"series": v0["series"], "chains": chains}, open(os.path.join(D, "v_2.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_2: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
