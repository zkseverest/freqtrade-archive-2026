"""
Grid-Range R1 (12.10, указание пользователя: «заходить в неопределённости, выходить при старте тренда; точки входа — от Дончианов разных периодов или
другие триггеры/состояния»): узлы = режим неопределённости × триггер возврата (со своей естественной средней), без докупок, стоп 2.5 ATR от входа,
барьер 96 ч, без выхода по старту тренда (R2 добавит regime_exit). Только stdlib.

    python3 make_nodes_R1.py > nodes_R1.json
"""
from __future__ import annotations

import json

REGIMES = ["off", "donch", "adx", "chop", "vhf", "vr", "ribbon", "er", "inside", "va"]
# (триггер, средняя-цель)
TRIGGERS = [("dev", "mid"), ("dev24", "mid24"), ("dev48", "mid48"), ("dev200", "mid200"),
            ("rsi2", "sma20"), ("rsi7", "sma20"), ("pctb", "sma20"), ("ibs", "sma20"), ("ndown", "sma20"),   # zs ≡ pctb (та же лента 2σ) — исключён
            ("bb", "sma20"), ("candle", "mid"), ("cusum", "mid"), ("va_edge", "poc")]
BASE = {"max_adds": 0, "sl_mode": "atr", "sl": 2.5, "hb": 96}

nodes = []
for reg in REGIMES:
    for trig, mean in TRIGGERS:
        nd = dict(BASE)
        nd.update({"regime": reg, "trigger": trig, "mean_mode": mean})
        if mean == "poc":
            nd["mid_frozen"] = 1
        nodes.append(nd)
print(json.dumps(nodes, ensure_ascii=False, indent=0))
