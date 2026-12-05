#!/usr/bin/env python3
"""Трек ZEC (задание пользователя 09.09.2026), ШАГ 1 — новая модификация 2h без надстроек.

Сетка: крест EMA {5/20, 12/48} × стоп/тейк строго 1:2 {1/2, 1.5/3, 2/4, 2.5/5, 3/6} ATR14 ×
тайм-барьер {12, 24, 36} свечей 2h (= 24, 48, 72 часа). Без сайзинга, без интра, без гейтов.
30 конфигов `z1_zec_<крест>_s<sl>_h<hb>` × 6 лет = 180 прогонов.

Цель шага 1 — база трека и в первую очередь поведение 2023 года (единственный отрицательный у ZEC, §26.3.1).
Дальше: шаг 2 (EmV, голова slveto, наборы признаков), шаг 3 (вторая голова, свип скоров), шаг 4 (сайзинг, интра).

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track1.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

CROSSES = ((5, 20), (12, 48))
SLS = (1.0, 1.5, 2.0, 2.5, 3.0)        # тейк = 2 × стоп (соотношение 1:2 задано пользователем)
HBS = (12, 24, 36)                      # свечей 2h = 24 / 48 / 72 часа


def tag(x: float) -> str:
    return str(x).replace(".0", "").replace(".", "")


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC, шаг 1: кресты 5/20 и 12/48, SL:TP = 1:2")
    ap.add_argument("--base", default="/freqtrade/configs/pairs/m2h/v2b_zec_r1.json",
                    help="донор общих секций (биржа, стейк, прогрев); секция macross пересобирается")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    base = json.loads(Path(args.base).read_text())
    cdir, out = Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    queue, rows = [], []
    for sp, lp in CROSSES:
        for sl in SLS:
            for hb in HBS:
                c = copy.deepcopy(base)
                c["macross"] = {"kind": "ema", "short": sp, "long": lp,
                                "sl_mult": sl, "tp_mult": round(sl * 2, 2), "max_bars": hb}
                name = f"z1_zec_e{sp}{lp}_s{tag(sl)}_h{hb}"
                c["bot_name"] = f"MACross-2H-{name}"
                if args.write:
                    (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
                queue.append(f"ZEC\tm2h/{name}\t-\tbase")
                rows.append({"cfg": name, "cross": f"e{sp}/{lp}", "sl": sl, "tp": round(sl * 2, 2),
                             "hb": hb, "часов": hb * 2})
    if args.write:
        (out / "run_queue_z1.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z1_grid.csv", index=False)
        pd.DataFrame([{"pair": "ZEC", "champion": "v2b_zec_r1", "version": "w10/50 2.0/6.0 hb72",
                       "note": "прежняя база ветки (Σ 705, мин PF 0.73) — контроль трека",
                       "configs": len(queue), "emv": True}]).to_csv(out / "v2_champions.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 6 лет = {len(queue) * 6}")
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
