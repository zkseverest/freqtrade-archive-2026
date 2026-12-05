"""
Grid 1h / 2h / 4h, часть 3, v·4 (блок G, бриф §2.3), ступень 1: общий счёт трёх ТФ — комбо K-A (1h F1а·пауза + 2h К1 + 4h F4в), K-B (… + 4h F4в·ML mae24), K-C (1h F1а·стоп у уровня
+ 2h К1 + 4h F4в), K-D (freqtrade: F1а·StoplossGuard + № 1 + F4в) × способ объединения G1 (независимые позиции) / G2 (одна позиция на пару, первый пришёл) / G3а (одна позиция на пару,
при одновременных сигналах старший ТФ первым) × общий лимит {нет, 10 (опорный)} × плечо {единое 3, единое 5, единое от ATR ≤ 10, по ТФ: 1h / 2h от ATR ≤ 10, 4h — 3}.
Приоритет на одном часе — ранг ATR %, затем старший ТФ (G3а — наоборот). Контроли: у лимита 10 — случайный отсев (100 розыгрышей); у плеча от ATR — A4 (100), ступень 2 — по лучшим.
G3б (докупка ногой старшего ТФ в сделку младшего) — стенд без правок ядра не допускает → «не проверено».
    python3 analytics/runs/grid_range/gv_specs/mk_v4.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
COMBOS = {"K-A": ["F1аП", "К1", "F4в"], "K-B": ["F1аП", "К1", "F4вML"], "K-C": ["F1аL", "К1", "F4в"], "K-D": ["ftF1аSG", "ft№1", "ftF4в"]}


def levs(ser):
    """Плечо: единое 3 / 5 / от ATR ≤ 10 и по ТФ (1h / 2h от ATR ≤ 10, 4h — 3)."""
    return {"L3": "3", "L5": "5", "Latr": "atr10", "Ltf": {ser[0]: "atr10", ser[1]: "atr10", ser[2]: "3"}}


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    chains = []
    for k, ser in COMBOS.items():
        for join in ("G1", "G2", "G3a"):
            for lim in (0, 10):
                for lk, lv in levs(ser).items():
                    ch = {"name": f"{k}·{join}·N{lim or '—'}·{lk}", "series": ser, "join": join, "limit": lim, "prio": "rank", "lev": lv, "liq": "path"}
                    if lim:
                        ch.update({"draws_skip": 100, "decomp": 1})
                    if lk in ("Latr", "Ltf") and lim == 0:
                        ch["draws_a4"] = 100
                    chains.append(ch)
    json.dump({"series": v0["series"], "chains": chains}, open(os.path.join(D, "v_4.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_4: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
