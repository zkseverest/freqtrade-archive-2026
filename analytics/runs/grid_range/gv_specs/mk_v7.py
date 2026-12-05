"""
Grid 1h / 2h / 4h, часть 3, v·7 (блок F шаг 2): цепочки стенда для сверки общего бота freqtrade (прототип GridRangeMultiTF) — K0 = 1h F1а + 2h К1 + 4h F4в (без паузы: пауза F1а
у стенда — «тень», у freqtrade — свои сделки), способ G2, приоритет одной свечи — порядок белого списка (wl, как freqtrade); запускать с GRID_SLIP=0 (сверка без проскальзывания).
Цепочки: без лимита плечо 3 и по ТФ; лимит 10 — плечо 3 и по ТФ (1h / 2h от ATR ≤ 10, 4h — 3); сделки — в trades_<имя>.feather (тихие часы для частей по времени, сверка).
    python3 analytics/runs/grid_range/gv_specs/mk_v7.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    v0 = json.load(open(os.path.join(D, "v_0.json")))
    ser = ["F1а", "К1", "F4в"]
    series = {k: v0["series"][k] for k in ser}
    ltf = {"F1а": "atr10", "К1": "atr10", "F4в": "3"}
    chains = []
    for lim in (0, 10):
        for lk, lv in (("L3", "3"), ("Ltf", ltf)):
            chains.append({"name": f"K0·G2·N{lim or '—'}·{lk}·wl", "series": ser, "join": "G2", "limit": lim, "prio": "wl", "lev": lv, "liq": "path", "export": 1})
    json.dump({"series": series, "chains": chains}, open(os.path.join(D, "v_7.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_7: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
