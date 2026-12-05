"""
Grid 1h / 4h, часть 4 (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md`): узлы стенда по итерациям — nodes_<тег>.json + nodes_<тег>_tags.json (подписи словами).
Носители берутся из файлов узлов прошлых частей (без перепечатки параметров):
  1h-а F1а — nodes_h_6_1 #0 (лонг; «обе» — без ключа sides); 4h-б F4б — nodes_h_6_4 #0 (стоп 5 ATR7); 1h-б / 4h-б G, К1, GW8 — nodes_t_1_1b / nodes_t_1_4b #0 / #1 / #5;
  E4 «отскок от края канала» — nodes_p_5_1h #1 (edge_reb 0.25); стоп у уровня — nodes_p_3_1h #4; частичный выход — nodes_p_6x_1h #8; трейлинг — nodes_p_6x_1h #9;
  отскок от прокола — nodes_p_5_4h #1.
    python3 analytics/runs/grid_range/gs_nodes.py s_0      # регрессия s·0 (старый стенд / новый стенд)
"""
from __future__ import annotations

import json
import sys
from typing import Dict, List, Tuple

B = "/home/dev/trade/analytics/runs/grid_range/"


def load(tag: str, k: int) -> Dict:
    return dict(json.load(open(f"{B}nodes_{tag}.json"))[k])


def both(nd: Dict) -> Dict:
    """Обе стороны (ключ sides — по умолчанию both)."""
    d = dict(nd)
    d.pop("sides", None)
    d.pop("ml", None)
    return d


def side(nd: Dict, s: str) -> Dict:
    d = both(nd)
    d["sides"] = s
    return d


CAR: Dict[str, Tuple[str, Dict]] = {
    "1a_F1a": ("1h", both(load("h_6_1", 0))),
    "1b_K1": ("1h", both(load("t_1_1b", 1))),
    "1b_G": ("1h", both(load("t_1_1b", 0))),
    "1b_GW8": ("1h", both(load("t_1_1b", 5))),
    "4b_F4b": ("4h", both(load("h_6_4", 0))),
    "4b_K1": ("4h", both(load("t_1_4b", 1))),
    "4b_G": ("4h", both(load("t_1_4b", 0))),
    "4b_GW8": ("4h", both(load("t_1_4b", 5))),
}
CAR_LABEL: Dict[str, str] = {
    "1a_F1a": "1h-а F1а (лента 20 / 2σ, область 100, ранг ≥ 0.8, без пин-бара, решётка 3 × 0.75 %, выход SMA20, стоп 3.5 ATR14, барьер 96 ч)",
    "1b_K1": "1h-б К1 (во времени: лента 40, SMA40, область 100, ATR28; пин-бар в окне 4, ранг ≥ 0.65)",
    "1b_G": "1h-б G (во времени; пин-бар в окне 4, ранг ≥ 0.5)",
    "1b_GW8": "1h-б GW8 (во времени; без пин-бара, ранг ≥ 0.8)",
    "4b_F4b": "4h-б F4б (во времени: лента 10, область 25, ATR7; без пин-бара, ранг ≥ 0.8, стоп 5 ATR7)",
    "4b_K1": "4h-б К1 (во времени; пин-бар в окне 1, ранг ≥ 0.65, стоп 3.5 ATR7)",
    "4b_G": "4h-б G (во времени; пин-бар в окне 1, ранг ≥ 0.5, стоп 3.5 ATR7)",
    "4b_GW8": "4h-б GW8 (во времени; без пин-бара, ранг ≥ 0.8, стоп 3.5 ATR7)",
}


def write(tag: str, nodes: List[Dict], tags: List[str]) -> None:
    assert len(nodes) == len(tags)
    json.dump(nodes, open(f"{B}nodes_{tag}.json", "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(f"{B}nodes_{tag}_tags.json", "w"), ensure_ascii=False, indent=0)
    print(f"nodes_{tag}.json — {len(nodes)} узлов")


def s_0() -> None:
    """Регрессия s·0: базовые узлы частей 1–3 (старый стенд grid_stand.py и новый gs_stand.py) + нейтральные значения ключей части 4 (= базовый узел)
    + информационные включения ключей (механика). Карта сравнений — gs_specs/s_0_reg.json."""
    f1 = CAR["1a_F1a"][1]
    k1 = CAR["1b_K1"][1]
    base1 = [(side(f1, "long"), "F1а лонг"), (f1, "F1а обе"), (k1, "1h-б К1 обе (пин-бар окно 4)"), (dict(load("p_5_1h", 1)), "1h E4 край 0.25 (лонг)"),
             (dict(load("p_3_1h", 4)), "1h F1а стоп у уровня E20 − 1.0"), (dict(load("p_6x_1h", 8)), "1h F1а частичный выход frac → VAH"),
             (dict(load("p_6x_1h", 9)), "1h F1а трейлинг 1.0 ATR")]
    k1n = dict(k1, confirm="off", confirm_win=0, pat="pin", pat_win=4)
    neut1 = [(dict(f1, vol_min_short=0.8), "= F1а обе: vol_min_short 0.8", 1), (dict(k1, confirm_win_short=4), "= К1: confirm_win_short 4", 2),
             (k1n, "= К1: pat pin окно 4 (ядро confirm off)", 2), (dict(f1, mfilt="va_w:0:"), "= F1а обе: mfilt va_w ≥ 0", 1),
             (dict(f1, combo="core"), "= F1а обе: combo core", 1), (dict(f1, sl_short=3.5), "= F1а обе: sl_short 3.5", 1)]
    info1 = [(dict(f1, combo="core+edge"), "инфо: F1а обе ИЛИ край"), (dict(f1, pf_atr_q=0.4), "инфо: F1а обе + ATR % портфеля 40 %"),
             (dict(f1, vol_min_short=0.9), "инфо: F1а обе, шорт ранг 0.9"), (dict(f1, pat="fb", pat_win=2), "инфо: F1а обе + ложный пробой окно 2"),
             (dict(k1n, pat="h4pin"), "инфо: 1h-б К1 с пин-баром 4h вместо 1h"), (dict(f1, base_tp_atr=0.5), "инфо: F1а обе, цель SMA + 0.5 ATR")]
    f4 = CAR["4b_F4b"][1]
    k4 = CAR["4b_K1"][1]
    base4 = [(f4, "F4б обе"), (dict(load("h_6_4", 3)), "F4в лонг"), (k4, "4h-б К1 обе (пин-бар окно 1)"), (CAR["4b_GW8"][1], "4h-б GW8 обе"),
             (dict(load("p_5_4h", 1)), "4h отскок от прокола both за 3")]
    k4n = dict(k4, confirm="off", confirm_win=0, pat="pin", pat_win=1)
    neut4 = [(dict(f4, vol_min_short=0.8), "= F4б обе: vol_min_short 0.8", 0), (k4n, "= 4h-б К1: pat pin окно 1", 2),
             (dict(f4, mfilt="L.va_w:0:+S.va_w:0:"), "= F4б обе: mfilt по сторонам va_w ≥ 0", 0), (dict(f4, combo="core"), "= F4б обе: combo core", 0)]
    info4 = [(dict(f4, pat="fb|eng|tb|ib", pat_win=1), "инфо: F4б обе + паттерны fb | eng | tb | ib окно 1"), (dict(f4, htf200="with"), "инфо: F4б обе по EMA200 дня"),
             (dict(f4, pf_atr_q=0.4), "инфо: F4б обе + ATR % портфеля 40 %"), (dict(f4, combo="core+fb"), "инфо: F4б обе ИЛИ ложный пробой")]
    reg = {}
    for tf, base, neut, info in (("1h", base1, neut1, info1), ("4h", base4, neut4, info4)):
        t = tf[0]
        write(f"s_0o{t}", [b[0] for b in base], [b[1] for b in base])
        nodes = [b[0] for b in base] + [x[0] for x in neut] + [x[0] for x in info]
        tags = [b[1] for b in base] + [x[1] for x in neut] + [x[1] for x in info]
        write(f"s_0n{t}", nodes, tags)
        nb = len(base)
        reg[tf] = {"old": f"s_0o{t}", "new": f"s_0n{t}",
                   "pairs": [[k, k] for k in range(nb)] + [[nb + j, x[2]] for j, x in enumerate(neut)],
                   "info": list(range(nb + len(neut), len(nodes)))}
    json.dump(reg, open(f"{B}gs_specs/s_0_reg.json", "w"), ensure_ascii=False, indent=1)
    print("gs_specs/s_0_reg.json")


def s_1() -> None:
    """Блок 0 (бриф §2.0): двусторонние носители на 36 парах — цепочка «обе стороны» + отдельные цепочки «только лонг» / «только шорт»."""
    for tf, tag in (("1h", "s_1a"), ("4h", "s_1b")):
        nodes, tags = [], []
        for key, (ctf, nd) in CAR.items():
            if ctf != tf:
                continue
            for s, ru in (("both", "обе"), ("long", "только лонг"), ("short", "только шорт")):
                nodes.append(both(nd) if s == "both" else side(nd, s))
                tags.append(f"{CAR_LABEL[key]} [{ru}]")
        write(tag, nodes, tags)


OPORY: Dict[str, Tuple[str, str, Dict]] = {          # опоры части 4 (s·1): ключ → (ТФ, подпись, узел)
    "F1a": ("1h", "1h-а F1а обе", CAR["1a_F1a"][1]),
    "GW1": ("1h", "1h-б GW8 обе", CAR["1b_GW8"][1]),
    "F4b": ("4h", "4h-б F4б обе", CAR["4b_F4b"][1]),
    "GW4": ("4h", "4h-б GW8 обе", CAR["4b_GW8"][1]),
}


def s_2() -> None:
    """Блок W (бриф §2.1): (а) окно области < 100 ч — 1h-а vp_n 24 / 48 / 72 (+ 100), 1h-б 50 / 72 (+ 100), 4h-б 6 / 12 / 18 (+ 25) бар; плацебо режима — прогоном;
    (б) фильтр ширины области va_w по бинам шага 1 (1h: ≥ 5 ATR и соседи 4.5 / 5.5; шорт отдельно ≥ 5; 4h: ≥ 3 и соседи 2.5 / 3.5, «узкая» < 2 и ≤ 2.5 — гипотеза пользователя);
    ширина канала Дончиана g_w ≥ 5 / ≥ 7 ATR; vp_area 0.6 / 0.8; vp_bin 0.25 / 1.0 ATR. Узел 0 каждого файла — опора (ось против неё)."""
    win = {"F1a": [24, 48, 72], "GW1": [50, 72], "F4b": [6, 12, 18], "GW4": [6, 12, 18]}
    tagw = {"F1a": "s_2a1", "GW1": "s_2a9", "F4b": "s_2b0", "GW4": "s_2b9"}
    tagf = {"F1a": "s_2c1", "GW1": "s_2c9", "F4b": "s_2d0", "GW4": "s_2d9"}
    for key, (tf, lab, nd) in OPORY.items():
        ref_n = int(nd.get("vp_n", 0))
        nodes, tags = [nd], [f"{lab} — опора (область {ref_n} бар)"]
        for w in win[key]:
            nodes.append(dict(nd, vp_n=w))
            tags.append(f"{lab} — окно области {w} бар ({w * (1 if tf == '1h' else 4)} ч)")
        write(tagw[key], nodes, tags)
        nodes, tags = [nd], [f"{lab} — опора"]
        if tf == "1h":
            for v in (4.5, 5.0, 5.5):
                nodes.append(dict(nd, mfilt=f"va_w:{v}:"))
                tags.append(f"{lab} — ширина области ≥ {v} ATR")
            nodes.append(dict(nd, mfilt="S.va_w:5.0:"))
            tags.append(f"{lab} — ширина области ≥ 5 ATR только у шорта")
        else:
            for v in (2.5, 3.0, 3.5):
                nodes.append(dict(nd, mfilt=f"va_w:{v}:"))
                tags.append(f"{lab} — ширина области ≥ {v} ATR")
            for v in (2.0, 2.5):
                nodes.append(dict(nd, mfilt=f"va_w::{v}"))
                tags.append(f"{lab} — узкая область ≤ {v} ATR (гипотеза пользователя)")
        for v in (5.0, 7.0):
            nodes.append(dict(nd, mfilt=f"g_w:{v}:"))
            tags.append(f"{lab} — ширина канала Дончиана ≥ {v} ATR")
        for v in (0.6, 0.8):
            nodes.append(dict(nd, vp_area=v))
            tags.append(f"{lab} — доля объёма области {v}")
        for v in (0.25, 1.0):
            nodes.append(dict(nd, vp_bin=v))
            tags.append(f"{lab} — корзина профиля {v} ATR")
        write(tagf[key], nodes, tags)


def s_3() -> None:
    """Блок V, V1 (бриф §2.2): фильтр входа по 1–2 лучшим квинтилям метрик, прошедших V0 (размах PF квинтилей выше p95 перемешанной метрики, `out/s_1/v0_volume.md`):
    |сдвиг POC за окно| ≥ q50 / q60 / q70 / q80 (больше = лучше на всех опорах); объём окна к 30 дням vol_rel30 (1h ≥ q50 / q60 / q70; 4h — полоса q40–q80 и соседи);
    концентрация у POC vol_conc ≥ q70 / q80 (1h F1а); сочетание с шириной ≥ 5 ATR (1h — аддитивность; узел «только ширина» = s_2c*#2, регрессия правок стенда);
    условие докупки add_mf «сдвиг POC ≥ q60» (одна строка); vp_area 0.5 (1h F1а — сосед для плато W). Квантили — по сделкам опоры IS (s·1)."""
    q = {"F1a": {"pd": (5.5, 6.5, 8.0, 9.5), "r30": (1.28, 1.44, 1.62), "conc": (2.39, 2.66)},
         "GW1": {"pd": (6.0, 7.2, 8.6, 10.2), "r30": (1.32, 1.46, 1.63)},
         "F4b": {"pd": (3.0, 3.5, 4.1, 4.8), "r30b": ((1.18, 1.87), (1.06, 1.87), (1.18, 1.65))},
         "GW4": {"pd": (3.0, 3.5, 4.1, 4.8), "r30b": ((1.18, 1.87), (1.06, 1.87), (1.18, 1.65))}}
    tag = {"F1a": "s_3a1", "GW1": "s_3a9", "F4b": "s_3b0", "GW4": "s_3b9"}
    qn = ("q50", "q60", "q70", "q80")
    for key, (tf, lab, nd) in OPORY.items():
        c = q[key]
        nodes, tags = [nd], [f"{lab} — опора"]
        for v, qq in zip(c["pd"], qn):
            nodes.append(dict(nd, mfilt=f"poc_drift:{v}:"))
            tags.append(f"{lab} — |сдвиг POC за окно| ≥ {v} ATR ({qq})")
        for v, qq in zip(c.get("r30", ()), qn):
            nodes.append(dict(nd, mfilt=f"vol_rel30:{v}:"))
            tags.append(f"{lab} — объём окна / 30 дней ≥ {v} ({qq})")
        for lo, hi in c.get("r30b", ()):
            nodes.append(dict(nd, mfilt=f"vol_rel30:{lo}:{hi}"))
            tags.append(f"{lab} — объём окна / 30 дней в полосе {lo}–{hi}")
        for v, qq in zip(c.get("conc", ()), ("q70", "q80")):
            nodes.append(dict(nd, mfilt=f"vol_conc:{v}:"))
            tags.append(f"{lab} — концентрация объёма у POC ≥ {v} ({qq})")
        p60 = c["pd"][1]
        if tf == "1h":
            nodes.append(dict(nd, mfilt="va_w:5.0:"))
            tags.append(f"{lab} — ширина области ≥ 5 ATR (= s·2, регрессия)")
            nodes.append(dict(nd, mfilt=f"va_w:5.0:+poc_drift:{p60}:"))
            tags.append(f"{lab} — ширина ≥ 5 ATR И |сдвиг POC| ≥ {p60} (q60)")
        nodes.append(dict(nd, add_mf=f"poc_drift:{p60}:"))
        tags.append(f"{lab} — докупка только при |сдвиг POC| ≥ {p60} (q60)")
        if key == "F1a":
            nodes.append(dict(nd, vp_area=0.5))
            tags.append(f"{lab} — доля объёма области 0.5 (сосед плато W)")
        write(tag[key], nodes, tags)


PAT_RU = {"pin": "пин-бар", "ppr": "PPR (3 свечи)", "ob": "внешний бар с разворотом", "eng": "поглощение телом", "tb": "двухсвечной разворот",
          "ib": "внутренний бар + пробой", "fb": "ложный пробой границы области", "any": "pin | PPR | внешний бар"}


def s_4() -> None:
    """Блок P, ступень 1 (бриф §2.3): паттерн разворота как подтверждение сетапа опоры — 7 паттернов × окно подтверждения (0 — паттерн на сигнальном баре;
    4h — 1 / 2 бара; 1h — 1 / 2 / 4 бара во времени); на 1h — паттерн старшего ТФ (бар 2h / 4h из 1h по закрытым барам) в окне 4 (h4any — также 2 / 8);
    паттерн как условие последней ноги / докупки (last_cond pin, add_cond candle). 4h — только биржевые свечи. Плацебо «случайный бар той же доли» — ступень 2
    (узлы, прошедшие ось)."""
    tag = {"F1a": "s_4a1", "GW1": "s_4a9", "F4b": "s_4b0", "GW4": "s_4b9"}
    for key, (tf, lab, nd) in OPORY.items():
        nodes, tags = [nd], [f"{lab} — опора (без подтверждения)"]
        wins = (0, 1, 2, 4) if tf == "1h" else (0, 1, 2)
        for p in ("pin", "ppr", "ob", "eng", "tb", "ib", "fb"):
            for w in wins:
                nodes.append(dict(nd, pat=p, pat_win=w))
                tags.append(f"{lab} — {PAT_RU[p]}, окно {w}" + (" (на сигнальном баре)" if w == 0 else f" бар{'а' if w < 5 else ''}"))
        nodes.append(dict(nd, pat="any", pat_win=1 if tf == "4h" else 2))
        tags.append(f"{lab} — {PAT_RU['any']}, окно {1 if tf == '4h' else 2}")
        if tf == "1h":
            for p in ("h2pin", "h2any", "h4pin", "h4ppr", "h4ob", "h4eng", "h4any"):
                nodes.append(dict(nd, pat=p, pat_win=4))
                tags.append(f"{lab} — паттерн бара {p[1]}h ({PAT_RU[p[2:]]}), окно 4 ч")
            for w in (2, 8):
                nodes.append(dict(nd, pat="h4any", pat_win=w))
                tags.append(f"{lab} — паттерн бара 4h ({PAT_RU['any']}), окно {w} ч")
        nodes.append(dict(nd, last_cond="pin"))
        tags.append(f"{lab} — последняя нога решётки только по пин-бару")
        nodes.append(dict(nd, add_cond="candle"))
        tags.append(f"{lab} — докупки только по паттерну (pin | PPR | внешний бар) у уровня")
        write(tag[key], nodes, tags)


def s_5() -> None:
    """Блок S, часть а (бриф §2.4; оси, не зависящие от итогов P): четыре группы на каждой опоре (узел 0 — опора):
    f — фильтры сторон (контроль sub: та же доля из сигналов без фильтров): ранг шорта 0.9 / 0.95 (лонг 0.8); ATR % портфеля 30 / 40 / 50 % (обе) и 40 % только у лонга / шорта;
        сторона по дневной EMA200 (по / против); растянутость от дневной EMA20 по сторонам ±1.0 / ±1.6; фандинг как фильтр стороны;
    e — исполнение (без плацебо, плато): стоп шорта 2.5 / +1 / +1.5 ATR; стоп лонга 2.5 / +1.5; цель шорта SMA ∓ 0.5 ATR; цель обеих SMA + 0.5 / 1.0 ATR; докупок 1 / 2; шаг 1.0 / 1.25 %;
    o — «ИЛИ» сетапов (контроль combo — случайные бары той же частоты): + край канала (E4), + ложный пробой, + оба;
    r — перезаход после стопа 24 / 48 ч (контроль reentry — случайные входы)."""
    sfx = {"F1a": "a1", "GW1": "a9", "F4b": "b0", "GW4": "b9"}
    for key, (tf, lab, nd) in OPORY.items():
        sl0 = float(nd["sl"])
        f = [(nd, f"{lab} — опора")]
        for v in (0.9, 0.95):
            f.append((dict(nd, vol_min_short=v), f"{lab} — ранг ATR % шорта ≥ {v} (лонг 0.8)"))
        for q in (0.3, 0.4, 0.5):
            f.append((dict(nd, pf_atr_q=q), f"{lab} — ATR % выше {int(q * 100)} % сигналов портфеля (обе стороны)"))
        for s, ru in (("long", "только лонг"), ("short", "только шорт")):
            f.append((dict(nd, pf_atr_q=0.4, pf_atr_side=s), f"{lab} — ATR % выше 40 % сигналов портфеля ({ru})"))
        f.append((dict(nd, htf200="with"), f"{lab} — лонг над / шорт под дневной EMA200"))
        f.append((dict(nd, htf200="against"), f"{lab} — лонг под / шорт над дневной EMA200 (зеркально)"))
        for side_k, ru in (("htf_dist_l", "лонг"), ("htf_dist_s", "шорт")):
            for v in (1.0, 1.6, -1.0, -1.6):
                f.append((dict(nd, **{side_k: v}), f"{lab} — {ru}: " + (f"растянут от дневной EMA20 ≥ {v}" if v > 0 else f"не растянут (< {abs(v)})") + " дн. ATR"))
        f.append((dict(nd, fund=1), f"{lab} — фандинг: лонг при ставке < 0, шорт при > 0"))
        e = [(nd, f"{lab} — опора")]
        for v in (2.5, sl0 + 1.0, sl0 + 1.5):
            e.append((dict(nd, sl_short=v), f"{lab} — стоп шорта {v} ATR (лонг {sl0})"))
        for v in (2.5, sl0 + 1.5):
            e.append((dict(nd, sl=v, sl_short=sl0), f"{lab} — стоп лонга {v} ATR (шорт {sl0})"))
        for v in (-0.5, 0.5):
            e.append((dict(nd, base_tp_atr_short=v), f"{lab} — цель шорта SMA {'−' if v > 0 else '+'} {abs(v)} ATR"))
        for v in (0.5, 1.0):
            e.append((dict(nd, base_tp_atr=v), f"{lab} — цель SMA ± {v} ATR (обе стороны)"))
        for v in (1, 2):
            e.append((dict(nd, max_adds=v), f"{lab} — докупок {v}"))
        for v in (1.0, 1.25):
            e.append((dict(nd, step=v), f"{lab} — шаг решётки {v} %"))
        o = [(nd, f"{lab} — опора"), (dict(nd, combo="core+edge"), f"{lab} — ИЛИ край канала (E4)"),
             (dict(nd, combo="core+fb"), f"{lab} — ИЛИ ложный пробой границы области"), (dict(nd, combo="core+edge+fb"), f"{lab} — ИЛИ край канала ИЛИ ложный пробой")]
        r = [(nd, f"{lab} — опора")] + [(dict(nd, reentry=w), f"{lab} — перезаход после стопа в окне {w} ч") for w in (24, 48)]
        for g, lst in (("f", f), ("e", e), ("o", o), ("r", r)):
            write(f"s_5{g}{sfx[key]}", [x[0] for x in lst], [x[1] for x in lst])


def s_4p2() -> None:
    """Блок P, ступень 2: плацебо «случайный бар той же доли» (--placebo-kind pat) для узлов ступени 1 с осью ≥ 3 / 3 и ≥ 30 сделок/год (обе стороны):
    1h-б GW8 — поглощение окно 1 / 2 (s_4a9 #14 / #15), двухсвечной разворот окно 2 (#19), пин-бар бара 2h окно 4 ч (#30); 4h F4б и 4h-б GW8 — пин-бар на сигнальном баре (#1).
    Узел 0 — опора."""
    for src, dst, idx in (("s_4a9", "s_4pa9", (0, 14, 15, 19, 30)), ("s_4b0", "s_4pb0", (0, 1)), ("s_4b9", "s_4pb9", (0, 1))):
        nodes = json.load(open(f"{B}nodes_{src}.json"))
        tags = json.load(open(f"{B}nodes_{src}_tags.json"))
        write(dst, [nodes[k] for k in idx], [tags[k] for k in idx])


def s_6() -> None:
    """Блок S, часть б (бриф §2.4): (c) «И» из осей, прошедших правило (контроль sub — та же доля из сигналов опоры): 1h-б GW8 — W «ширина ≥ 5 ATR», V «сдвиг POC ≥ q50 (6.0)»,
    H «шорт при растянутости ≥ 1.6» попарно и втроём; 1h F1а — V «сдвиг POC ≥ 5.5», R «объём / 30 дн ≥ 1.44», W «ширина ≥ 5»; (e) исполнение без плацебо — плато цели SMA ± k ATR
    (1h 0.75 / 1.25 / 1.5; 4h 0.25 / 0.75), стоп лонга ± 0.5 ATR от прошедшего, исправленная цель шорта «SMA + 0.5 ATR» (выход раньше средней; s·5 — дефект метки), исполнение поверх
    фильтров (цель 1 ATR + V / W / H на 1h; перезаход + шаг 1.0 / цель 0.5 / стоп лонга на 4h). Узел 0 — опора."""
    f1, gw1, f4, gw4 = (OPORY[k][2] for k in ("F1a", "GW1", "F4b", "GW4"))
    W, V9, H = "va_w:5.0:", "poc_drift:6.0:", {"htf_dist_s": 1.6}
    V1, R1 = "poc_drift:5.5:", "vol_rel30:1.44:"
    c9 = [(gw1, "1h-б GW8 обе — опора"), (dict(gw1, mfilt=W), "GW8 1h — W ширина ≥ 5"), (dict(gw1, mfilt=V9), "GW8 1h — V сдвиг POC ≥ 6.0"),
          (dict(gw1, **H), "GW8 1h — H шорт при растянутости ≥ 1.6"), (dict(gw1, mfilt=W, **H), "GW8 1h — W И H"), (dict(gw1, mfilt=V9, **H), "GW8 1h — V И H"),
          (dict(gw1, mfilt=f"{W}+{V9}"), "GW8 1h — W И V"), (dict(gw1, mfilt=f"{W}+{V9}", **H), "GW8 1h — W И V И H")]
    c1 = [(f1, "1h-а F1а обе — опора"), (dict(f1, mfilt=V1), "F1а — V сдвиг POC ≥ 5.5"), (dict(f1, mfilt=R1), "F1а — R объём / 30 дн ≥ 1.44"),
          (dict(f1, mfilt=f"{V1}+{R1}"), "F1а — V И R"), (dict(f1, mfilt=f"va_w:5.0:+{V1}"), "F1а — W И V"), (dict(f1, mfilt=f"va_w:5.0:+{R1}"), "F1а — W И R")]
    e1 = [(f1, "1h-а F1а обе — опора")] + [(dict(f1, base_tp_atr=v), f"F1а — цель SMA ± {v} ATR") for v in (0.75, 1.0, 1.25, 1.5)] + \
         [(dict(f1, sl=v, sl_short=3.5), f"F1а — стоп лонга {v} ATR (шорт 3.5)") for v in (4.5, 5.5)] + \
         [(dict(f1, base_tp_atr_short=-0.5), "F1а — цель шорта SMA + 0.5 ATR (выход раньше средней; исправлено)"),
          (dict(f1, base_tp_atr_short=1.0), "F1а — цель шорта SMA − 1.0 ATR"),
          (dict(f1, base_tp_atr=1.0, mfilt=V1), "F1а — цель 1 ATR И V сдвиг POC ≥ 5.5"), (dict(f1, base_tp_atr=1.0, mfilt="va_w:5.0:"), "F1а — цель 1 ATR И W ширина ≥ 5"),
          (dict(f1, base_tp_atr=1.0, sl=5.0, sl_short=3.5), "F1а — цель 1 ATR И стоп лонга 5.0")]
    e9 = [(gw1, "1h-б GW8 обе — опора")] + [(dict(gw1, base_tp_atr=v), f"GW8 1h — цель SMA ± {v} ATR") for v in (1.0, 1.5)] + \
         [(dict(gw1, sl=v, sl_short=3.5), f"GW8 1h — стоп лонга {v} ATR (шорт 3.5)") for v in (4.5, 5.5)] + \
         [(dict(gw1, base_tp_atr_short=-0.5), "GW8 1h — цель шорта SMA + 0.5 ATR (исправлено)"),
          (dict(gw1, base_tp_atr=1.0, mfilt=W), "GW8 1h — цель 1 ATR И W"), (dict(gw1, base_tp_atr=1.0, mfilt=V9), "GW8 1h — цель 1 ATR И V"),
          (dict(gw1, base_tp_atr=1.0, **H), "GW8 1h — цель 1 ATR И H")]
    e0 = [(f4, "4h-б F4б обе — опора")] + [(dict(f4, base_tp_atr=v), f"F4б — цель SMA ± {v} ATR") for v in (0.25, 0.5, 0.75)] + \
         [(dict(f4, sl=v, sl_short=5.0), f"F4б — стоп лонга {v} ATR (шорт 5.0)") for v in (6.0, 7.0)] + \
         [(dict(f4, base_tp_atr_short=-0.5), "F4б — цель шорта SMA + 0.5 ATR (исправлено)"),
          (dict(f4, reentry=48, step=1.0), "F4б — перезаход 48 ч И шаг 1.0 %"), (dict(f4, reentry=48, base_tp_atr=0.5), "F4б — перезаход 48 ч И цель 0.5 ATR"),
          (dict(f4, reentry=48, step=1.0, base_tp_atr=0.5), "F4б — перезаход 48 ч И шаг 1.0 И цель 0.5")]
    e4 = [(gw4, "4h-б GW8 обе — опора")] + [(dict(gw4, base_tp_atr=v), f"GW8 4h — цель SMA ± {v} ATR") for v in (0.25, 0.75)] + \
         [(dict(gw4, sl=v, sl_short=3.5), f"GW8 4h — стоп лонга {v} ATR (шорт 3.5)") for v in (4.5, 5.5)] + \
         [(dict(gw4, base_tp_atr_short=-0.5), "GW8 4h — цель шорта SMA + 0.5 ATR (исправлено)"),
          (dict(gw4, reentry=24, sl=5.0, sl_short=3.5), "GW8 4h — перезаход 24 ч И стоп лонга 5.0"),
          (dict(gw4, reentry=48, sl=5.0, sl_short=3.5), "GW8 4h — перезаход 48 ч И стоп лонга 5.0"),
          (dict(gw4, reentry=24, sl=5.0, sl_short=3.5, base_tp_atr=0.5), "GW8 4h — перезаход 24 ч И стоп лонга 5.0 И цель 0.5")]
    for tag, lst in (("s_6ca9", c9), ("s_6ca1", c1), ("s_6ea1", e1), ("s_6ea9", e9), ("s_6eb0", e0), ("s_6eb9", e4)):
        write(tag, [x[0] for x in lst], [x[1] for x in lst])


def s_10() -> None:
    """S2 (бриф §2.5 шаг 3): правила блока T с явными порогами как сетапы «И» (ключ стенда xfilt — признаки кэша Feature Lab на сигнальном баре), соседи-пороги (плато),
    контроль sub (та же доля сигналов опоры). Правила (лист s·7, обучение 2022–2024, hold-out 2025 ✓): 1h F1а — шорт при volatility__gk_vol_30 > 0.02536, лонг при
    mk__btc_ret24_atr ≤ −0.9378; 4h F4б — шорт при momentum__rsi_21 ≤ 53.21; 4h-б GW8 — шорт при mr_geometry__htf_age ≤ 0.8351. Узел 0 — опора."""
    f1, f4, gw4 = OPORY["F1a"][2], OPORY["F4b"][2], OPORY["GW4"][2]
    a1 = [(f1, "1h-а F1а обе — опора")]
    for v in (0.022, 0.02536, 0.029):
        a1.append((dict(f1, xfilt=f"S.volatility__gk_vol_30:{v}:"), f"F1а — шорт только при GK-vol 30 ≥ {v} (лист T)"))
    for v in (-0.5, -0.9378, -1.5):
        a1.append((dict(f1, xfilt=f"L.mk__btc_ret24_atr::{v}"), f"F1а — лонг только при доходности BTC за 24 ч ≤ {v} ATR (лист T)"))
    a1.append((dict(f1, xfilt="S.volatility__gk_vol_30:0.02536:+L.mk__btc_ret24_atr::-0.9378"), "F1а — оба правила T"))
    a1.append((dict(f1, base_tp_atr=1.0, mfilt="va_w:5.0:", xfilt="S.volatility__gk_vol_30:0.02536:"), "F1а — цель 1 ATR И ширина ≥ 5 И шорт при GK-vol ≥ 0.02536"))
    b0 = [(f4, "4h-б F4б обе — опора")] + [(dict(f4, xfilt=f"S.momentum__rsi_21::{v}"), f"F4б — шорт только при RSI21 ≤ {v} (лист T)") for v in (50.0, 53.21, 56.0)]
    b9 = [(gw4, "4h-б GW8 обе — опора")] + [(dict(gw4, xfilt=f"S.mr_geometry__htf_age::{v}"), f"GW8 4h — шорт только при htf_age ≤ {v} (лист T)") for v in (0.75, 0.8351, 0.92)]
    for tag, lst in (("s_10a1", a1), ("s_10b0", b0), ("s_10b9", b9)):
        write(tag, [x[0] for x in lst], [x[1] for x in lst])


def s_9() -> None:
    """Блок R, freqtrade: узлы финалистов для сверки стенда (GRID_SLIP=0) с freqtrade — 1h F1а и 1h-б GW8 «цель 1 ATR И ширина ≥ 5» (s_6ea1 #10, s_6ea9 #6);
    4h F4б «цель 0.5 ATR» (s_6eb0 #2), 4h-б GW8 «стоп лонга 5.0» (s_5eb9 #5)."""
    for tag, src in (("s_9r1", (("s_6ea1", 10), ("s_6ea9", 6))), ("s_9r4", (("s_6eb0", 2), ("s_5eb9", 5)))):
        nodes = [json.load(open(f"{B}nodes_{t}.json"))[k] for t, k in src]
        tags = [json.load(open(f"{B}nodes_{t}_tags.json"))[k] for t, k in src]
        write(tag, nodes, tags)


def s_11() -> None:
    """Блок R: плато 3 × 3 финалистов 1h «цель SMA ± k ATR И ширина области ≥ w ATR» — k {0.75, 1.0, 1.25} × w {4.5, 5.0, 5.5} на F1а и 1h-б GW8 (узел 0 — опора); плацебо режима
    (случайные флаги состояния той же доли, 50) для финалистов и варианта F1а «… И шорт при GK-vol ≥ 0.0254» — отдельный файл s_11p."""
    f1, gw1 = OPORY["F1a"][2], OPORY["GW1"][2]
    for tag, nd, lab in (("s_11a1", f1, "F1а"), ("s_11a9", gw1, "GW8 1h")):
        nodes, tags = [nd], [f"{lab} — опора"]
        for k in (0.75, 1.0, 1.25):
            for w in (4.5, 5.0, 5.5):
                nodes.append(dict(nd, base_tp_atr=k, mfilt=f"va_w:{w}:"))
                tags.append(f"{lab} — цель SMA ± {k} ATR И ширина ≥ {w} ATR")
        write(tag, nodes, tags)
    p = [(dict(f1, base_tp_atr=1.0, mfilt="va_w:5.0:"), "F1а — цель 1 ATR И ширина ≥ 5 (финалист)"),
         (dict(f1, base_tp_atr=1.0, mfilt="va_w:5.0:", xfilt="S.volatility__gk_vol_30:0.02536:"), "F1а — цель 1 ATR И ширина ≥ 5 И шорт при GK-vol ≥ 0.0254"),
         (dict(gw1, base_tp_atr=1.0, mfilt="va_w:5.0:"), "GW8 1h — цель 1 ATR И ширина ≥ 5 (финалист)")]
    write("s_11p", [x[0] for x in p], [x[1] for x in p])


if __name__ == "__main__":
    {"s_0": s_0, "s_1": s_1, "s_2": s_2, "s_3": s_3, "s_4": s_4, "s_4p2": s_4p2, "s_5": s_5, "s_6": s_6, "s_9": s_9, "s_10": s_10, "s_11": s_11}[sys.argv[1]]()
