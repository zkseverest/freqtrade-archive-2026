#!/usr/bin/env python3
"""MACross-2H, фабрика v2 — палитра сайзинга (решение пользователя 09.09.2026, вопрос 11 STATUS):
недельный сайзинг `sizing.wtrend {up, down}` на сетке множителей для всех пар, у которых есть гейт 1.15
(база или хотя бы одна линейка этапа 2). К2 (DD ≤ база × 1.5) не меняется, но подаётся АННОТАЦИЕЙ — пользователь
смотрит всю палитру. Уже посчитанные в этапе 2 узлы сетки (wd 1.0/0.5, w1 1.5/0.67, w2 1.75/0.5, wu 1.75/1.0,
wa 2.0/0.5) не дублируются — палитра собирается из v2l*_eval.csv + этого батча.

Конфиги `v2s_<пара>_u<up>d<down>` на базе-чемпионе пары; очередь `run_queue_v2s.tsv`; таблица чемпионов для
`_m2h_v2l1_eval.py --prefix v2s --lines-dir v2_lines_s`.
Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_sizing_palette.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

PAIRS = ["DASH", "AVAX", "XLM", "BNB", "IOTA", "SOL", "DOT", "1INCH", "ENJ", "NEAR", "EGLD", "LINK",
         "LTC", "BAND", "ETH", "XMR"]
UPS = (1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0)
DOWNS = (0.5, 0.67, 1.0)
DONE = {(1.0, 1.0), (1.0, 0.5), (1.5, 0.67), (1.75, 0.5), (1.75, 1.0), (2.0, 0.5)}   # база + L3 этапа 2


def code(up: float, dn: float) -> str:
    return f"u{str(up).replace('.', '')}d{str(dn).replace('.', '')}"


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: палитра сайзинга")
    ap.add_argument("--champions", nargs="+", default=["/freqtrade/analytics/runs/m2h/v2_lines/v2_champions.csv",
                                                       "/freqtrade/analytics/runs/m2h/v2_lines_ext/v2_champions.csv"])
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines_s")
    ap.add_argument("--pairs", default=",".join(PAIRS))
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = [p.strip().upper() for p in args.pairs.split(",")]
    ch = pd.concat([pd.read_csv(p) for p in args.champions]).drop_duplicates("pair")
    ch = ch[ch.pair.isin(pairs)]
    queue, n = [], 0
    for _, r in ch.iterrows():
        base = json.loads((cdir / f"{r.champion}.json").read_text())
        for up in UPS:
            for dn in DOWNS:
                if (up, dn) in DONE:
                    continue
                c = copy.deepcopy(base)
                c["macross"]["sizing"] = {"wtrend": {"up": up, "down": dn}}
                name = f"v2s_{r.pair.lower()}_{code(up, dn)}"
                c["bot_name"] = f"MACross-2H-{name}"
                if args.write:
                    (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
                queue.append(f"{r.pair}\tm2h/{name}\t-\tbase")
                n += 1
    if args.write:
        (out / "run_queue_v2s.tsv").write_text("\n".join(queue) + "\n")
        ch.to_csv(out / "v2_champions.csv", index=False)
    print(f"пар {len(ch)}, конфигов {n} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 6 = {n * 6}; "
          f"узлов сетки на пару {len(UPS) * len(DOWNS) - len(DONE)} новых + {len(DONE)} готовых")
    print("пары:", " ".join(ch.pair))


if __name__ == "__main__":
    main()
