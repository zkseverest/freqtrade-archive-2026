"""
Grid 1h / 2h / 4h, часть 3, v·3 (блок N × блок V, бриф §2.2 «сочетание»): лимит × плечо на лучших лимитах v·2 и их соседях — 1h F1а·пауза N {8, 12}, F1а·стоп у уровня N 12
(ни один лимит не прошёл гейт M — информация), F1а·ML contx N {8, 12}; 2h К1 N {6, 8}, № 1 ft N {4, 6}; 4h F4в N 4 (лимиты не прошли отсев — информация); приоритет — ранг ATR %.
Плечо {от ATR ≤ 10 (бриф), фикс 5 (кандидат блока V — расширение сетки)}; плечо 3 при тех же лимитах — v·2. Контроли: случайный отсев (100), A4 у плеча от ATR (100), kept / dropped / new.
    python3 analytics/runs/grid_range/gv_specs/mk_v3.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
LIM = {"F1аП": [8, 12], "F1аL": [12], "F1аML": [8, 12], "К1": [6, 8], "ft№1": [4, 6], "F4в": [4]}


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    chains = []
    for s, lims in LIM.items():
        for n in lims:
            for lev in ("5", "atr10"):
                ch = {"name": f"{s}·N{n}·rank·{lev}", "series": [s], "limit": n, "prio": "rank", "lev": lev, "liq": "path", "draws_skip": 100, "decomp": 1}
                if lev.startswith("atr"):
                    ch["draws_a4"] = 100
                chains.append(ch)
    json.dump({"series": v0["series"], "chains": chains}, open(os.path.join(D, "v_3.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_3: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
