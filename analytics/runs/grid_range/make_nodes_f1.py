"""
Grid-Range, фабрика f1: генератор узлов раундов (носитель + отличия) → nodes_f1_<k>.json и nodes_f1_<k>_tags.json (теги словами).

    python3 analytics/runs/grid_range/make_nodes_f1.py <k>
"""
from __future__ import annotations

import json
import os
import sys
from typing import Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
G: Dict = json.load(open(os.path.join(HERE, "grid_finalist.json")))
FA50: Dict = {"trigger": "bb", "regime": "va", "mean_mode": "sma20", "confirm": "pin", "confirm_win": 2, "vol_min": 0.5, "vp_n": 50,
              "max_adds": 0, "sl_mode": "atr", "sl": 2.5, "hb": 96}
P24: Dict = {"trigger": "dev24", "mean_mode": "mid24", "regime": "pause", "imp_k": 6.0, "imp_days": 3, "pause_w": 3.0, "confirm": "pin",
             "confirm_win": 2, "max_adds": 0, "sl_mode": "atr", "sl": 2.5, "hb": 96}
GRID1 = {"unit": "pct", "step": 1.0, "max_adds": 3, "aux_exit": "hold", "add_cond": "always", "level_mode": "step", "sl": 3.5}
P24G: Dict = dict(P24, **GRID1)


def v(base: Dict, tag: str, **kw) -> Tuple[Dict, str]:
    return dict(base, **kw), tag


def round_3() -> List[Tuple[Dict, str]]:
    """Блок Б, раунд 1: одна ось за раз поверх G (2 значения + опорная = G)."""
    return [
        v(G, "Б0:G (носитель)"),
        v(G, "Б1-тейк:тейк верхней ноги по цене предыдущей (prev)", aux_exit="prev"),
        v(G, "Б1-тейк:тейк ноги +0.5 % от её входа", aux_exit="atr", aux_tp=0.5),
        v(G, "Б1-тейк:тейк ноги +0.75 % от её входа", aux_exit="atr", aux_tp=0.75),
        v(G, "Б2-4нога:2 докупки × 1.25 %", max_adds=2, step=1.25),
        v(G, "Б2-4нога:2 докупки × 0.75 % (3 ноги)", max_adds=2),
        v(G, "Б2-4нога:4-я нога только с пин-баром на уровне", last_cond="pin"),
        v(G, "Б2-4нога:4-я нога только с PPR на уровне", last_cond="ppr"),
        v(G, "Б2-4нога:докупки по PPR + объём ≥ 1.3 × SMA20 (G-P + объём)", add_cond="ppr", add_vol=1.3),
        v(G, "Б2-4нога:все ноги исполнены → выход через 12 баров (сутки)", full_ts=12),
        v(G, "Б2-4нога:все ноги исполнены → выход через 24 бара (2 суток)", full_ts=24),
        v(G, "Б3-сайзинг:natri — стейк × clip(ATR % / медиана 365 д, 0.5, 2)", size="natri"),
        v(G, "Б4-уровни:от ленты Боллинджера: 2.5σ / 3σ / 3.5σ от SMA20", level_mode="band", step=0.5),
        v(G, "Б4-уровни:от ленты Боллинджера: 2.75σ / 3.5σ / 4.25σ", level_mode="band", step=0.75),
        v(G, "Б5-выход:SMA20 + 0.25 %", base_tp=0.25),
        v(G, "Б5-выход:SMA20 + 0.5 %", base_tp=0.5),
        v(G, "Б5-выход:EMA3 закрытий пересекает SMA20", xf=3),
        v(G, "Б5-выход:+ выход по CUSUM против позиции (старт тренда)", regime_exit="cs"),
        v(G, "Б5-выход:+ выход по двум закрытиям вне области стоимости", regime_exit="va"),
        v(G, "Б5-выход:барьер 48 ч", hb=48),
        v(G, "Б5-выход:барьер 168 ч", hb=168),
        v(G, "Б6-подтв:окно пин-бара 1 бар", confirm_win=1),
        v(G, "Б6-подтв:окно пин-бара 3 бара", confirm_win=3),
        v(G, "Б6-подтв:объём сигнального бара ≥ 1.3 × SMA20", confirm_vol=1.3),
        v(G, "Б6-vol:ранг ATR ≥ 0.55", vol_min=0.55),
        v(G, "Б6-vol:ранг ATR ≥ 0.65", vol_min=0.65),
        v(G, "Б6-vol:ранг ATR ≥ 0.8", vol_min=0.8),
        v(G, "Б6-баланс:окно баланса 36 баров", vp_n=36),
        v(G, "Б6-баланс:окно баланса 72 бара", vp_n=72),
        v(G, "Б7-стоп:стоп 3.0 ATR", sl=3.0),
        v(G, "Б7-стоп:стоп 4.0 ATR", sl=4.0),
        v(G, "Б8-сторона:только шорт", sides="short"),
    ]


def round_4() -> List[Tuple[Dict, str]]:
    """Блок Б, раунд 2: ≤ 2 оси — ранг ATR {0.6, 0.65, 0.7} × {4-я нога PPR, 2 × 1.25 %, natri, окно пин-бара 1, барьер 48 ч}; G-L при ранге 0.65."""
    out = [v(G, "Б0:G (носитель)"), v(G, "Б0:G + ранг ATR ≥ 0.65 (принятая ось)", vol_min=0.65)]
    for vm in (0.6, 0.65, 0.7):
        out += [
            v(G, f"Бс:ранг {vm} + 4-я нога только с PPR", vol_min=vm, last_cond="ppr"),
            v(G, f"Бс:ранг {vm} + 2 докупки × 1.25 %", vol_min=vm, max_adds=2, step=1.25),
            v(G, f"Бс:ранг {vm} + natri", vol_min=vm, size="natri"),
            v(G, f"Бс:ранг {vm} + окно пин-бара 1", vol_min=vm, confirm_win=1),
            v(G, f"Бс:ранг {vm} + барьер 48 ч", vol_min=vm, hb=48),
        ]
    GL = dict(G, sides="long")
    out += [
        v(GL, "Б-L:G-L (только лонг)"),
        v(GL, "Б-L:G-L + ранг 0.65", vol_min=0.65),
        v(GL, "Б-L:G-L + ранг 0.65 + 4-я нога PPR", vol_min=0.65, last_cond="ppr"),
        v(GL, "Б-L:G-L + ранг 0.65 + natri", vol_min=0.65, size="natri"),
    ]
    return out


def round_5() -> List[Tuple[Dict, str]]:
    """Блок В: P24-решётка — плато и оси; nr+volhi × bb с решёткой; F-B с решёткой; VWAP-баланс вместо области стоимости."""
    out = [
        v(P24G, "В1:P24-решётка (передышка 6 ATR / 3 дня, пауза 8 баров ≤ 3 ATR, dev24, пин/2, решётка 1 % × 3 держать, стоп 3.5)"),
        v(P24G, "В1:пауза ≤ 2.5 ATR", pause_w=2.5),
        v(P24G, "В1:пауза ≤ 3.5 ATR", pause_w=3.5),
        v(P24G, "В1:пауза 6 баров", pause_bars=6),
        v(P24G, "В1:пауза 10 баров", pause_bars=10),
        v(P24G, "В1:импульс за 2 дня", imp_days=2),
        v(P24G, "В1:импульс за 4 дня", imp_days=4),
        v(P24G, "В1:импульс ≥ 5 ATR", imp_k=5.0),
        v(P24G, "В1:импульс ≥ 7 ATR", imp_k=7.0),
        v(P24G, "В1:шаг 0.75 %", step=0.75),
        v(P24G, "В1:шаг 1.25 %", step=1.25),
        v(P24G, "В1:ранг ATR ≥ 0.6", vol_min=0.6),
        v(P24G, "В1:ранг ATR ≥ 0.65", vol_min=0.65),
        v(P24G, "В1:+ область стоимости 50", regime="pause+va", vp_n=50),
        v(P24G, "В1:только лонг", sides="long"),
        v(P24G, "В1:4-я нога только с PPR", last_cond="ppr"),
        v(P24G, "В1:natri", size="natri"),
        v(P24G, "В1:окно пин-бара 1", confirm_win=1),
        v(P24G, "В1:стоп 3.0 ATR", sl=3.0),
        v(P24G, "В1:стоп 4.0 ATR", sl=4.0),
        v(P24G, "В1:2 докупки × 1.25 %", max_adds=2, step=1.25),
    ]
    NR = {"trigger": "bb", "mean_mode": "sma20", "regime": "nr+volhi", "confirm": "pin", "confirm_win": 2, "max_adds": 0, "sl_mode": "atr",
          "sl": 2.5, "hb": 96, "nr_bars": 8}
    out += [
        v(NR, "В2:nr(8 баров ≤ 3 ATR)+volhi × bb, без докупок (R6)"),
        v(dict(NR, **GRID1), "В2:nr+volhi × bb + решётка 1 % × 3 держать, стоп 3.5", step=1.0),
        v(dict(NR, **GRID1), "В2:nr+volhi × bb + решётка 0.75 % × 3 держать, стоп 3.5", step=0.75),
    ]
    FB = {"trigger": "rsi7", "regime": "va", "mean_mode": "sma20", "regime_exit": "cs", "confirm": "pin", "confirm_win": 4, "sl_mode": "atr", "sl": 2.5,
          "hb": 96, "unit": "pct", "step": 0.75, "max_adds": 3, "aux_exit": "hold", "add_cond": "ppr", "level_mode": "step"}
    out += [
        v(FB, "В3:F-B (rsi7:va + CUSUM + пин/4) + решётка 0.75 % × 3 PPR держать (R5)"),
        v(FB, "В3:F-B решётка PPR + окно баланса 50 + ранг 0.5", vp_n=50, vol_min=0.5),
        v(FB, "В3:F-B решётка always, стоп 3.5 + окно баланса 50 + ранг 0.5", vp_n=50, vol_min=0.5, add_cond="always", sl=3.5),
    ]
    out += [
        v(G, "В4:G (контроль)"),
        v(G, "В4:VWAP-баланс 50 (±1.0 ATR) вместо области стоимости", regime="vwapb", vwap_k=1.0),
        v(G, "В4:VWAP-баланс 50 (±1.5 ATR)", regime="vwapb", vwap_k=1.5),
        v(G, "В4:VWAP-баланс 50 (±2.0 ATR)", regime="vwapb", vwap_k=2.0),
        v(G, "В4:область стоимости И VWAP-баланс ±1.5", regime="va+vwapb", vwap_k=1.5),
        v(G, "В4:без режима (контроль режима)", regime="off"),
    ]
    return out


def round_6() -> List[Tuple[Dict, str]]:
    """Блок В: 4h-версия (один взгляд; окна в барах как на 2h)."""
    return [v(G, "В5-4h:G на 4h"), v(G, "В5-4h:G + ранг 0.65 на 4h", vol_min=0.65), v(FA50, "В5-4h:F-A50 на 4h"), v(P24G, "В5-4h:P24-решётка на 4h")]


CORE_DEF: Dict = {"pause_bars": 8, "imp_days": 5, "imp_k": 3.0, "pause_w": 2.5, "vp_n": 0}   # умолчания ядра для осей, не заданных в носителе
K1: Dict = dict(G, vol_min=0.65)
K2: Dict = dict(G, vol_min=0.65, confirm_win=1)
K3: Dict = dict(G, vol_min=0.65, max_adds=2, step=1.25)
K4: Dict = dict(P24G, vol_min=0.6)
KS = {"K1": K1, "K2": K2, "K3": K3, "K4": K4}


def grid2(name: str, base: Dict, ax1: str, vals1: List, ax2: str, vals2: List, skip_center: bool = False) -> List[Tuple[Dict, str]]:
    """Сетка 3 × 3 по двум осям вокруг кандидата; тег «K|оси|x|y» для plateau_report.py."""
    out = []
    for x in vals1:
        for y in vals2:
            if skip_center and x == base.get(ax1, CORE_DEF.get(ax1)) and y == base.get(ax2, CORE_DEF.get(ax2)):
                continue
            out.append(v(base, f"{name}|{ax1}×{ax2}|{x}|{y}", **{ax1: x, ax2: y}))
    return out


def round_7() -> List[Tuple[Dict, str]]:
    """Блок Г: плато × 2 оси вокруг кандидатов К1–К4 (сетки 3 × 3)."""
    out: List[Tuple[Dict, str]] = []
    for nm in ("K1", "K2"):
        out += grid2(nm, KS[nm], "vol_min", [0.6, 0.65, 0.7], "step", [0.6, 0.75, 0.9])
        out += grid2(nm, KS[nm], "vp_n", [40, 50, 60], "sl", [3.0, 3.5, 4.0], skip_center=True)
    out += grid2("K3", K3, "vol_min", [0.6, 0.65, 0.7], "step", [1.0, 1.25, 1.5])
    out += grid2("K3", K3, "vp_n", [40, 50, 60], "sl", [3.0, 3.5, 4.0], skip_center=True)
    out += grid2("K4", K4, "pause_w", [2.75, 3.0, 3.25], "imp_k", [5.5, 6.0, 6.5])
    out += grid2("K4", K4, "pause_bars", [7, 8, 9], "imp_days", [2, 3, 4], skip_center=True)
    out += grid2("K4", K4, "vol_min", [0.55, 0.6, 0.65], "step", [0.75, 1.0, 1.25], skip_center=True)
    return out


def round_8() -> List[Tuple[Dict, str]]:
    """Блок Г: плацебо режима (--placebo 50) для К1–К4 (f1_8) и плацебо подтверждения (--placebo 50 --placebo-kind confirm, f1_9)."""
    return [v(KS[k], f"Г-плацебо:{k}") for k in ("K1", "K2", "K3", "K4")]


def round_10() -> List[Tuple[Dict, str]]:
    """Финалисты К2, К3 — стенд slip 0 для сверки с freqtrade (f1_s0); секции grid для run_chunks — grid_K2.json / grid_K3.json."""
    for nm in ("K2", "K3"):
        json.dump(KS[nm], open(os.path.join(HERE, f"grid_{nm}.json"), "w"), ensure_ascii=False)
    return [v(K2, "Ф:K2 — G + ранг 0.65 + окно пин-бара 1"), v(K3, "Ф:K3 — G + ранг 0.65 + 2 докупки × 1.25 %")]


def round_11() -> List[Tuple[Dict, str]]:
    """Блок Г: джиттер фазы бара — G, К2, К3 (запуск с GRID_PHASE=0 — сборка 2h из 1h без сдвига, контроль; GRID_PHASE=1 — сдвиг на 1 ч)."""
    return [v(G, "Г-фаза:G"), v(K2, "Г-фаза:K2"), v(K3, "Г-фаза:K3")]


def round_12() -> List[Tuple[Dict, str]]:
    """Блок Г, разбор джиттера фазы: какие элементы конструкции зависят от фазы свечей (запуск с GRID_PHASE=0 и =1)."""
    BB = {"trigger": "bb", "regime": "off", "mean_mode": "sma20", "confirm": "off", "max_adds": 0, "sl_mode": "atr", "sl": 2.5, "hb": 96}
    return [
        v(FA50, "Гф:F-A50 (без докупок)"),
        v(G, "Гф:G без пин-бара", confirm="off"),
        v(G, "Гф:G без режима (область стоимости)", regime="off"),
        v(G, "Гф:G без ранга ATR", vol_min=0.0),
        v(BB, "Гф:голый возврат в ленту (без режима, пин-бара, ранга, докупок)"),
        v(dict(BB, confirm="pin", confirm_win=2), "Гф:возврат в ленту + пин-бар/2 (без режима, ранга, докупок)"),
        v(dict(BB, regime="va", vp_n=50), "Гф:возврат в ленту + область стоимости 50 (без пин-бара, ранга, докупок)"),
        v(K4, "Гф:K4 — передышка с решёткой + ранг 0.6"),
        v(P24, "Гф:P24 без докупок"),
    ]


def round_13() -> List[Tuple[Dict, str]]:
    """Итерация 12: двухфазный критерий (GRID_PHASE 0 и 1) — фазоустойчивый каркас «лента + область стоимости + ранг + решётка» без пин-бара, К4-семейство, RSI(7)."""
    GN = dict(G, confirm="off")                                       # G без пин-бара
    out: List[Tuple[Dict, str]] = []
    for vm in (0.5, 0.65, 0.8):
        out += [
            v(GN, f"Д-а:без подтв. · ранг {vm}", vol_min=vm),
            v(GN, f"Д-а:объём ≥ 1.3 · ранг {vm}", vol_min=vm, confirm_vol=1.3),
            v(GN, f"Д-а:PPR / 2 · ранг {vm}", vol_min=vm, confirm="ppr", confirm_win=2),
            v(GN, f"Д-а:поглощение / 2 · ранг {vm}", vol_min=vm, confirm="ob", confirm_win=2),
            v(GN, f"Д-а:любой паттерн / 2 · ранг {vm}", vol_min=vm, confirm="any", confirm_win=2),
        ]
    out += [
        v(GN, "Д-а2:без подтв. · ранг 0.65 · 2 докупки × 1.25 %", vol_min=0.65, max_adds=2, step=1.25),
        v(GN, "Д-а2:без подтв. · ранг 0.65 · докупки по PPR", vol_min=0.65, add_cond="ppr"),
        v(GN, "Д-а2:без подтв. · ранг 0.65 · 4-я нога с PPR", vol_min=0.65, last_cond="ppr"),
        v(GN, "Д-а2:без подтв. · ранг 0.8 · 2 докупки × 1.25 %", vol_min=0.8, max_adds=2, step=1.25),
        v(GN, "Д-а2:без подтв. · ранг 0.8 · докупки по PPR", vol_min=0.8, add_cond="ppr"),
    ]
    out += [
        v(K4, "Д-б:К4 (ранг 0.6)"),
        v(K4, "Д-б:К4 · ранг 0.65", vol_min=0.65),
        v(K4, "Д-б:К4 · пауза 10 баров", pause_bars=10),
        v(K4, "Д-б:К4 · импульс ≥ 7 ATR", imp_k=7.0),
        v(K4, "Д-б:К4 · без пин-бара", confirm="off"),
        v(K4, "Д-б:К4 · импульс за 2 дня", imp_days=2),
    ]
    R7 = dict(GN, trigger="rsi7")
    out += [
        v(R7, "Д-в:RSI(7) ≤ 20 в области стоимости 50 · ранг 0.65 · решётка 0.75 % × 3", vol_min=0.65),
        v(R7, "Д-в:то же + выход по CUSUM", vol_min=0.65, regime_exit="cs"),
        v(R7, "Д-в:RSI(7) · ранг 0.8 · решётка", vol_min=0.8),
    ]
    return out


K5: Dict = dict(K4, imp_k=7.0)                                   # двухфазный узел f1·12
GN8: Dict = dict(G, confirm="off", vol_min=0.8)                  # каркас без подтверждения, ранг 0.8


def round_14() -> List[Tuple[Dict, str]]:
    """Итерация 13: плато двухфазного узла К5 = К4 · импульс 7 (три сетки 3 × 3) и каркас без подтверждения · ранг 0.8 (одна ось)."""
    out: List[Tuple[Dict, str]] = []
    out += grid2("K5", K5, "imp_k", [6.5, 7.0, 7.5], "pause_w", [2.75, 3.0, 3.25])
    out += grid2("K5", K5, "pause_bars", [7, 8, 9], "imp_days", [2, 3, 4], skip_center=True)
    out += grid2("K5", K5, "vol_min", [0.55, 0.6, 0.65], "step", [0.75, 1.0, 1.25], skip_center=True)
    out += [v(GN8, "GN8|ось|стоп|3.0", sl=3.0), v(GN8, "GN8|ось|стоп|4.0", sl=4.0), v(GN8, "GN8|ось|окно баланса|40", vp_n=40),
            v(GN8, "GN8|ось|шаг|1.0", step=1.0), v(GN8, "GN8|ось|шаг|0.5", step=0.5)]
    return out


def round_15() -> List[Tuple[Dict, str]]:
    """Итерация 14: справочный freqtrade фазоустойчивого каркаса GN8 (стенд slip 0 — f1_s1; секция grid — grid_GN8.json)."""
    json.dump(GN8, open(os.path.join(HERE, "grid_GN8.json"), "w"), ensure_ascii=False)
    return [v(GN8, "Ф:GN8 — лента + область стоимости 50 + ранг 0.8 + решётка 0.75 % × 3, без подтверждения")]


GL: Dict = dict(G, sides="long")


def round_16() -> List[Tuple[Dict, str]]:
    """Итерация 15: G-L × подтверждение {пин-бар / 2, нет} × ранг {0.65, 0.8} — двухфазный критерий."""
    return [v(GL, "GL|подтв×ранг|пин|0.65", vol_min=0.65), v(GL, "GL|подтв×ранг|пин|0.8", vol_min=0.8),
            v(GL, "GL|подтв×ранг|нет|0.65", confirm="off", vol_min=0.65), v(GL, "GL|подтв×ранг|нет|0.8", confirm="off", vol_min=0.8)]


K6: Dict = dict(GL, confirm="off", vol_min=0.65)                # двухфазный кандидат f1·15


def round_17() -> List[Tuple[Dict, str]]:
    """Итерация 16: плато К6 в двух фазах — ранг × шаг (9), окно баланса × стоп (8, центр — f1·15)."""
    out = grid2("K6", K6, "vol_min", [0.55, 0.65, 0.8], "step", [0.5, 0.75, 1.0])
    out += grid2("K6", K6, "vp_n", [40, 50, 60], "sl", [3.0, 3.5, 4.0], skip_center=True)
    json.dump(K6, open(os.path.join(HERE, "grid_K6.json"), "w"), ensure_ascii=False)
    return out


def round_18() -> List[Tuple[Dict, str]]:
    """Итерация 17: К6 — стенд slip 0 (f1_s2) и плацебо режима (f1_v0 / f1_v1 — фазы 0 / +1 ч)."""
    return [v(K6, "Ф:K6 — только лонг, без подтверждения, ранг 0.65")]


ROUNDS = {3: round_3, 4: round_4, 5: round_5, 6: round_6, 7: round_7, 8: round_8, 9: round_8, 10: round_10, 11: round_11, 12: round_12,
          13: round_13, 14: round_14, 15: round_15, 16: round_16, 17: round_17, 18: round_18}


def main() -> None:
    k = int(sys.argv[1])
    nodes = ROUNDS[k]()
    json.dump([n for n, _ in nodes], open(os.path.join(HERE, f"nodes_f1_{k}.json"), "w"), ensure_ascii=False, indent=0)
    json.dump([t for _, t in nodes], open(os.path.join(HERE, f"nodes_f1_{k}_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"nodes_f1_{k}.json: {len(nodes)} узлов")


if __name__ == "__main__":
    main()
