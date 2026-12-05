"""
Grid 1h, часть 7, цикл 2, e·21 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 1): строки обучения окон (365 д, каденция 30 д с 2021-07-01) по популяциям —
из `_meta.json` дампов (`rows_per_window`: ge_pool dump / adump): по году начала окна — медиана / минимум / максимум строк и окон с моделью; итог — окон до 2024 с моделью,
окон всего с моделью; порог строк дампа (500 — как боты, 200 — решение пользователя). Голова дампа — --head (у adump — головы сторон <голова>_l / _s).
    python analytics/runs/grid_range/ge_rows.py --dumps "(а) сетапы F1а-фин=e_q_a200" … --head cont_p50 --out out/e_21/rows
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dumps", nargs="+", required=True, help="<подпись>=<id дампа>")
    ap.add_argument("--head", default="cont_p50")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L = [f"# e·21 — строки обучения окон по популяциям (голова {a.head}; окно 365 д, каденция 30 д с 2021-07-01; строки — метка и признаки набора конечны, purge горизонта)", "",
         "| популяция | порог строк | голова | окон с моделью до 2024 / всего | строк в окне: медиана по годам начала окна 2021 / 22 / 23 / 24 / 25 / 26 | мин / макс |",
         "|---|---:|---|---|---|---|"]
    rows: List[Dict] = []
    for spec in a.dumps:
        lab, did = spec.split("=", 1)
        m = json.load(open(os.path.join(BASE, "pred_h", did, "_meta.json")))
        rpw = m.get("rows_per_window", {})
        heads = [h for h in rpw if h == a.head or h.startswith(a.head + "_")]
        for h in heads:
            w = rpw[h]
            yrs = np.array([int(x[0][:4]) for x in w])
            n = np.array([int(x[1]) for x in w])
            ok = np.array([bool(x[2]) for x in w])
            pre = yrs < 2024
            med = " / ".join(f"{int(np.median(n[yrs == y]))}" if (yrs == y).any() else "—" for y in range(2021, 2027))
            L.append(f"| {lab} | {m.get('min_train_rows')} | {h} | {int(ok[pre].sum())} / {int(pre.sum())} · {int(ok.sum())} / {len(ok)} | {med} | {int(n.min())} / {int(n.max())} |")
            rows.append({"pop": lab, "dump": did, "head": h, "min_rows": m.get("min_train_rows"), "trained_pre2024": int(ok[pre].sum()), "windows_pre2024": int(pre.sum()),
                         "trained": int(ok.sum()), "windows": len(ok), "rows_med": float(np.median(n)), "rows_min": int(n.min()), "rows_max": int(n.max())})
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    json.dump(rows, open(os.path.join(BASE, a.out + ".json"), "w"), ensure_ascii=False, indent=1)
    open(os.path.join(BASE, a.out + ".md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
