"""
Grid 1h / 2h / 4h, часть 3, v·5 (блок G, бриф §2.3), ступень 2: общий лимит N {8, 10, 12, 15} (10 — опорный, повтор с контролями) × способ G1 / G2 (G3а ≈ G2 по ступени 1 — не повторяется)
× плечо {единое 3, по ТФ: 1h / 2h от ATR ≤ 10, 4h — 3} на комбо K-A…K-D. Контроли: случайный отсев (100) у всех, A4 (плечи перемешаны между принятыми сделками, 100) у плеча по ТФ,
разложение kept / dropped / new против той же цепочки без лимита.
    python3 analytics/runs/grid_range/gv_specs/mk_v5.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
COMBOS = {"K-A": ["F1аП", "К1", "F4в"], "K-B": ["F1аП", "К1", "F4вML"], "K-C": ["F1аL", "К1", "F4в"], "K-D": ["ftF1аSG", "ft№1", "ftF4в"]}


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    chains = []
    for k, ser in COMBOS.items():
        for join in ("G1", "G2"):
            for lim in (8, 10, 12, 15):
                for lk, lv in (("L3", "3"), ("Ltf", {ser[0]: "atr10", ser[1]: "atr10", ser[2]: "3"})):
                    ch = {"name": f"{k}·{join}·N{lim}·{lk}", "series": ser, "join": join, "limit": lim, "prio": "rank", "lev": lv, "liq": "path",
                          "draws_skip": 100, "decomp": 1}
                    if lk == "Ltf":
                        ch["draws_a4"] = 100
                    chains.append(ch)
    json.dump({"series": v0["series"], "chains": chains}, open(os.path.join(D, "v_5.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_5: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
