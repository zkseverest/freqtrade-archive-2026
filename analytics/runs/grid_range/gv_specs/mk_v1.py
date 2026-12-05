"""
Grid 1h / 2h / 4h, часть 3, v·1 (блок V, бриф §2.1): спецификация цепочек — одиночные опоры × плечо {3, 5, 10, от ATR cap 10, cap 15}, ликвидации path;
у режимов от ATR — контроли A3 (фикс = медиана назначений) и A4 (плечи перемешаны, 200 розыгрышей). Ряды — как v_0 (кэш кандидатов общий).
    python3 analytics/runs/grid_range/gv_specs/mk_v1.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    ops = ["F1аП", "F1аL", "F1аML", "F1а", "К1", "ft№1", "F4в", "F4вML"]
    chains = []
    for s in ops:
        for lev in ("3", "5", "10", "atr10", "atr15"):
            ch = {"name": f"{s}·{lev}", "series": [s], "lev": lev, "liq": "path"}
            if lev.startswith("atr"):
                ch.update({"a3": 1, "draws_a4": 200})
            chains.append(ch)
    json.dump({"series": v0["series"], "chains": chains}, open(os.path.join(D, "v_1.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_1: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
