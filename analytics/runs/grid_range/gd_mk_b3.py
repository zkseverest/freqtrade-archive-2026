"""
Grid 1h / 2h / 4h, часть 6, блок B3 (бриф §2.2): узлы для контроля «случайный запрет докупок той же доли» (add_mf_rnd 200) — кандидаты B1 (PF мин выше опоры и деньги ≥ 90 %)
и опорная точка q50 / любой знак / окно n каждой опоры; без опор (у опоры add_mf_rnd не действует — розыгрыши были бы пустой работой).
    python3 analytics/runs/grid_range/gd_mk_b3.py
"""
from __future__ import annotations

import json
import os
from typing import Dict, List, Tuple

BASE = os.path.dirname(os.path.abspath(__file__))
PICK = {"d_b3a": ("d_b1", [9, 33]), "d_b3b": ("d_b2", [9, 33]), "d_b3c": ("d_b4", [4, 9, 27, 33])}


def main() -> None:
    for tag, (src, ids) in PICK.items():
        nodes = json.load(open(os.path.join(BASE, f"nodes_{src}.json")))
        tags = json.load(open(os.path.join(BASE, f"nodes_{src}_tags.json")))
        items: List[Tuple[Dict, str]] = [(nodes[i], f"{tags[i]} ({src}:{i})") for i in ids]
        json.dump([n for n, _ in items], open(os.path.join(BASE, f"nodes_{tag}.json"), "w"), ensure_ascii=False, indent=1)
        json.dump([t for _, t in items], open(os.path.join(BASE, f"nodes_{tag}_tags.json"), "w"), ensure_ascii=False, indent=1)
        print(f"nodes_{tag}: {len(items)} узлов ← {src} {ids}")


if __name__ == "__main__":
    main()
