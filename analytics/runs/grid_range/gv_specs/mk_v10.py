"""
Grid 1h / 2h / 4h, часть 3, v·10 (блок F, разбор шагов 3–4): одиночные финалисты 1h во freqtrade (лимит 12 + плечо фикс 5: F1а + StoplossGuard — SG12L5, F1а + ML-вето contx — ML12L5;
части по времени) и один бот KAb с лимитом 12 (KAc, плато); P&L к плечу 3 (rescale) — для A4 у KAc и фикс-плеч 3 / 5 у одиночных. Сверка одиночных — со стендом v·9
(F1аML·N12·wl·5) и post hoc на сделках части 1 (ftF1аSG·N12·wl·5).
    python3 analytics/runs/grid_range/gv_specs/mk_v10.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
B = "backtest_results/grid_1h4h_p3"


def parts(tag: str, cuts) -> str:
    edges = ["2021-01-01"] + list(cuts) + ["2027-01-01"]
    return "zip:" + "+".join(f"{B}/{tag}_{k + 1}.zip@{edges[k]}@{edges[k + 1]}" for k in range(3))


def main() -> None:
    series = {
        "ftSG12L5": {"post": parts("gv_SG12L5", ["2023-08-01", "2025-02-24"]), "tf": "1h", "rescale": 1},
        "ftML12L5": {"post": parts("gv_ML12L5", ["2023-07-31", "2025-03-17"]), "tf": "1h", "rescale": 1},
        "ftKAc": {"post": parts("gv_KAc", ["2023-09-06", "2025-03-17"]), "tf": "1h", "rescale": 1},
    }
    chains = []
    for k in ("ftSG12L5", "ftML12L5"):
        chains.append({"name": f"{k}·asis", "series": [k], "lev": "asis", "liq": "path", "export": 1})
        chains.append({"name": f"{k}·L3", "series": [k], "lev": "3", "liq": "path"})
    chains.append({"name": "ftKAc·asis", "series": ["ftKAc"], "lev": "asis", "liq": "path", "draws_a4": 200, "a3": 1, "export": 1})
    json.dump({"series": series, "chains": chains}, open(os.path.join(D, "v_10.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_10: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
