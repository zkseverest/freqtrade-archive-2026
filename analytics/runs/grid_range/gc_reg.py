"""
Grid 1h / 4h, часть 5, c·0 (бриф `agent/factory/briefs/Grid_1h4h_P5_2026-10.md` §3 «Регрессии»): сделки стенда части 5 (`gc_stand.py`) против стенда части 4 —
пары «<тег>:<узел>=<тег>:<узел>[:метка]», сравнение по (пара, бар, сторона, бар выхода, P&L до 1e-9, причина); режим «побайтно» (REG_OK / REG_DIFF) и режим
«сверка» (~ в метке: доля общих сделок, совпадение P&L общих, Σ) — для узла с GK в ядре против узла части 4 с GK из кэша Feature Lab (xfilt).
    python analytics/runs/grid_range/gc_reg.py --pairs "c_0a:0=s_11p:0:F1а-фин" "c_0a:1=s_11p:1:~GK ядро против xfilt" --out out/c_0/regression.txt
"""
from __future__ import annotations

import argparse
import os
from typing import List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def load(spec: str) -> pd.DataFrame:
    tag, node = spec.split(":")
    t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    return t[t["node"] == int(node)].copy()


def keyset(t: pd.DataFrame) -> set:
    return set(zip(t["pair"], t["i"].astype(int), t["side"].astype(int), t["jx"].astype(int), t["pnl"].astype(float).round(9), t["reason"].astype(str)))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    lines: List[str] = []
    ok_all = True
    for p in a.pairs:
        left, right = p.split("=", 1)
        rparts = right.split(":")
        rspec, label = ":".join(rparts[:2]), ":".join(rparts[2:])
        soft = label.startswith("~")
        ta, tb = load(left), load(rspec)
        ka, kb = keyset(ta), keyset(tb)
        if not soft:
            ok = ka == kb
            ok_all &= ok
            lines.append(f"REG {left} = {rspec} ({label}): {'REG_OK' if ok else 'REG_DIFF'} (сделок {len(ta)} / {len(tb)}; только слева {len(ka - kb)}, только справа {len(kb - ka)})")
        else:
            ia = set(zip(ta["pair"], ta["i"].astype(int), ta["side"].astype(int)))
            ib = set(zip(tb["pair"], tb["i"].astype(int), tb["side"].astype(int)))
            com = ia & ib
            sa = ta.set_index(["pair", "i", "side"])["pnl"]
            sb = tb.set_index(["pair", "i", "side"])["pnl"]
            same = sum(abs(float(sa.loc[k]) - float(sb.loc[k])) < 1e-9 for k in com)
            by_side = []
            for s, nm in ((1, "лонг"), (-1, "шорт")):
                xa, xb = ta[ta["side"] == s], tb[tb["side"] == s]
                by_side.append(f"{nm} {len(xa)} / {len(xb)} (Σ {xa['pnl'].sum():+.0f} / {xb['pnl'].sum():+.0f})")
            lines.append(f"СВЕРКА {left} ~ {rspec} ({label[1:]}): сделок {len(ta)} / {len(tb)}, общих входов {len(com)} ({100 * len(com) / max(len(ia | ib), 1):.1f} % объединения), "
                         f"P&L общих совпал {same} / {len(com)}; " + "; ".join(by_side))
        print(lines[-1], flush=True)
    lines.append(f"ИТОГ побайтных: {'OK' if ok_all else 'РАЗЛИЧИЯ'}")
    od = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(od), exist_ok=True)
    open(od, "w").write("\n".join(lines) + "\n")
    print(lines[-1], flush=True)


if __name__ == "__main__":
    main()
