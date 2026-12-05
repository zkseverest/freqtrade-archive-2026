"""
Grid 1h / 2h / 4h, часть 3, v·8 (блок F шаг 2, разбор): сделки общего бота freqtrade (прототип GridRangeMultiTF) как есть (плечо, P&L и ликвидации — из прогона, режим asis) —
K0a (без лимита, плечо 3; части по парам A / B / C), K0b (лимит 10, плечо по ТФ; части по времени), KAb (K0b + пауза 1h как StoplossGuard); справочно — эталон линии 2H bot50
(№ 1 + лимит 4 + плечо от ATR ≤ 10, `m10_refix2_n01_L4.zip`) на мерке K2′ этой линии. Сверка со стендом v·7 (slip 0) — по строкам pf.csv (N, Σ, ликвидации).
    python3 analytics/runs/grid_range/gv_specs/mk_v8.py
"""
import json
import os

D = os.path.dirname(os.path.abspath(__file__))
B = "backtest_results/grid_1h4h_p3"
CUT = [("2021-01-01", "2023-09-06"), ("2023-09-06", "2025-03-17"), ("2025-03-17", "2027-01-01")]


def parts(tag: str) -> str:
    return "zip:" + "+".join(f"{B}/{tag}_{k + 1}.zip@{a}@{b}" for k, (a, b) in enumerate(CUT))


def main() -> None:
    series = {
        "ftK0a": {"post": "zip:" + "+".join(f"{B}/gv_K0a_{p}.zip" for p in "ABC"), "tf": "1h"},
        "ftK0b": {"post": parts("gv_K0b"), "tf": "1h"},
        "ftKAb": {"post": parts("gv_KAb"), "tf": "1h"},
        "ref2H_bot50": {"post": f"zip:{B}/ref2H_bot50_m10_refix2_n01_L4.zip", "tf": "2h"},
    }
    chains = [{"name": f"{k}·asis", "series": [k], "lev": "asis", "liq": "asis", "export": 1} for k in series]
    json.dump({"series": series, "chains": chains}, open(os.path.join(D, "v_8.json"), "w"), ensure_ascii=False, indent=1)
    print(f"v_8: цепочек {len(chains)}")


if __name__ == "__main__":
    main()
