"""
Grid 1h / 2h / 4h, часть 6, d·0 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.1 A0, §3 «Регрессии»): файлы узлов регрессий стенда `gd_stand.py`.
  nodes_d_0a (2h): К1 (= p_0c2:0), № 1 (К1 + ATR % выше 40 % последних 100 сигналов портфеля), № 1 + одна докупка, № 1 + одна докупка + перезаход 48 ч / ≤ 1 / окно 70 (слои bot50);
  nodes_d_0r (2h, GRID_SLIP=0): № 1 и № 1 + слои bot50 — сверка с freqtrade (ft-ряд № 1, эталон bot50);
  nodes_d_0b (1h): узлы c·14 (F1а-фин, GW8-фин ± add_mf |сдвиг POC|) + те же через add_poc «x|any|1» (новый ключ = старый побайтно);
  nodes_d_0c (4h): F4б-обе, GW8-обе (s_1b:0 / :9), GW8-обе + правило H (c_16:0) и то же с h_short_src 4h (на 4h — тот же бар).
    python3 analytics/runs/grid_range/gd_mk_d0.py
"""
from __future__ import annotations

import json
import os
from typing import Dict, List

BASE = os.path.dirname(os.path.abspath(__file__))


def load(tag: str) -> List[Dict]:
    with open(os.path.join(BASE, f"nodes_{tag}.json")) as f:
        return json.load(f)


def save(tag: str, nodes: List[Dict], tags: List[str]) -> None:
    with open(os.path.join(BASE, f"nodes_{tag}.json"), "w") as f:
        json.dump(nodes, f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, f"nodes_{tag}_tags.json"), "w") as f:
        json.dump(list(tags), f, ensure_ascii=False, indent=1)
    print(f"nodes_{tag}: {len(nodes)} узлов")


def main() -> None:
    k1 = load("h_1_2")[0]
    n1 = dict(k1, pf_atr_q=0.4, pf_atr_w=100)
    n1a = dict(n1, max_adds=1)
    n1b = dict(n1a, reentry=48, reentry_max=1, va_vp_n=70)
    save("d_0a", [k1, n1, n1a, n1b], ["2h К1-обе (= p_0c2:0)", "2h № 1 = К1 + ATR % > q0.4 последних 100 сигналов портфеля",
                                      "2h № 1 + одна докупка 0.75 %", "2h № 1 + одна докупка + перезаход 48 ч / ≤ 1 / окно 70 (слои bot50)"])
    save("d_0r", [n1, n1b], ["2h № 1 (slip 0, сверка с ft-рядом № 1)", "2h № 1 + слои bot50 (slip 0, сверка с эталоном bot50)"])
    c14 = load("c_14")
    b = [c14[0], c14[1], c14[2], c14[3],
         dict(c14[0], add_poc="x5.5|any|1"), dict(c14[2], add_poc="x6.0|any|1")]
    save("d_0b", b, ["1h F1а-фин (= c_14:0)", "1h F1а-фин · докупка при |сдвиг POC| ≥ 5.5 (add_mf, = c_14:1)", "1h GW8-фин (= c_14:2)",
                     "1h GW8-фин · докупка при |сдвиг POC| ≥ 6.0 (add_mf, = c_14:3)", "1h F1а-фин · add_poc x5.5|any|1 (= c_14:1)",
                     "1h GW8-фин · add_poc x6.0|any|1 (= c_14:3)"])
    s1b = load("s_1b")
    c16 = load("c_16")[0]
    save("d_0c", [s1b[0], s1b[9], c16, dict(c16, h_short_src="4h")],
         ["4h-б F4б-обе (= s_1b:0)", "4h-б GW8-обе (= s_1b:9)", "4h-б GW8-обе + правило H (= c_16:0)", "то же, h_short_src 4h (= c_16:0)"])


if __name__ == "__main__":
    main()
