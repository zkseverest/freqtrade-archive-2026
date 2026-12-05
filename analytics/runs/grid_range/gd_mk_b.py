"""
Grid 1h / 2h / 4h, часть 6, блок B (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.2): «докупка (ноги 2–3) только при заметном сдвиге POC» — узлы на опорах
1h F1а-фин / GW8-фин, 2h К1-обе / № 1, 4h F4б-обе / GW8-обе + правило H (обе стороны, плечо 3 без лимита). На опору:
  опора; опорные точки «докупок нет» (max_adds 0) и «одна докупка» (max_adds 1, шаг опоры); сетка B1 add_poc:
  порог — причинные квантили |сдвига POC| пары за 365 дней q30 / q50 / q70 × знак any / to / from × окно vp_n и vp_n / 2;
  фиксированный порог (1h — 5.5 / 6.0 ATR §2.4; 2h / 4h — медиана |сдвига| на сигнальных барах опоры, d·0) × знак × окно vp_n.
Файлы: nodes_d_b1 (1h), nodes_d_b2 (2h), nodes_d_b4 (4h) + _tags.
    python3 analytics/runs/grid_range/gd_mk_b.py --x 5.5 6.0 4.04 4.79 3.00 3.30
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List, Tuple

BASE = os.path.dirname(os.path.abspath(__file__))
SIGN = {"any": "любой знак", "to": "к позиции", "from": "от позиции"}


def load(tag: str) -> List[Dict]:
    with open(os.path.join(BASE, f"nodes_{tag}.json")) as f:
        return json.load(f)


def save(tag: str, items: List[Tuple[Dict, str]]) -> None:
    with open(os.path.join(BASE, f"nodes_{tag}.json"), "w") as f:
        json.dump([n for n, _ in items], f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, f"nodes_{tag}_tags.json"), "w") as f:
        json.dump([t for _, t in items], f, ensure_ascii=False, indent=1)
    print(f"nodes_{tag}: {len(items)} узлов")


def grid(nm: str, b: Dict, x: float) -> List[Tuple[Dict, str]]:
    out = [(b, f"{nm} (опора)"), (dict(b, max_adds=0), f"{nm} · докупок нет"), (dict(b, max_adds=1), f"{nm} · одна докупка")]
    for q in (0.3, 0.5, 0.7):
        for sg in ("any", "to", "from"):
            for fr in (1, 0.5):
                out.append((dict(b, add_poc=f"q{q:g}|{sg}|{fr:g}"), f"{nm} · докупка при |сдвиг POC| ≥ q{int(q * 100)} пары, {SIGN[sg]}, окно {'n' if fr == 1 else 'n/2'}"))
    for sg in ("any", "to", "from"):
        out.append((dict(b, add_poc=f"x{x:g}|{sg}|1"), f"{nm} · докупка при |сдвиг POC| ≥ {x:g} ATR, {SIGN[sg]}, окно n"))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--x", nargs=6, type=float, required=True, help="фикс. пороги: 1h F1а, 1h GW8, 2h К1, 2h № 1, 4h F4б, 4h GW8+H")
    a = ap.parse_args()
    c14 = load("c_14")
    k1 = load("h_1_2")[0]
    n1 = dict(k1, pf_atr_q=0.4, pf_atr_w=100)
    s1b = load("s_1b")
    c16 = load("c_16")[0]
    save("d_b1", grid("1h F1а-фин", c14[0], a.x[0]) + grid("1h GW8-фин", c14[2], a.x[1]))
    save("d_b2", grid("2h К1-обе", k1, a.x[2]) + grid("2h № 1", n1, a.x[3]))
    save("d_b4", grid("4h-б F4б-обе", s1b[0], a.x[4]) + grid("4h-б GW8-обе + правило H", c16, a.x[5]))


if __name__ == "__main__":
    main()
