"""
Grid 1h / 4h, часть 2: файлы узлов стенда nodes_<тег>.json + nodes_<тег>_tags.json (теги словами) для итераций p·k.
Опоры: 1h F1а (nodes_h_4s1[0]), 4h F4в (nodes_h_4s4[1]); узел 0 каждого файла — опора без изменений.
    python3 analytics/runs/grid_range/gp_nodes.py L1 p_3     → nodes_p_3_1h.json, nodes_p_3_4h.json (+ _tags)
"""
from __future__ import annotations

import json
import os
import sys
from typing import Dict, List, Tuple

BASE = os.path.dirname(os.path.abspath(__file__))


def opora(tf: str) -> Dict:
    if tf == "1h":
        return json.load(open(os.path.join(BASE, "nodes_h_4s1.json")))[0]
    return json.load(open(os.path.join(BASE, "nodes_h_4s4.json")))[1]


OPORA_TAG = {"1h": "F1а (опора: 1h К6_8 + область 100, стоп 3.5 ATR14)", "4h": "F4в (опора: 4h во времени, решётка 1.0 × 3, стоп 5 ATR7)"}
CLOSER = {"1h": (2.5, 3.0), "4h": (3.5, 4.0)}


def set_L1(tf: str) -> List[Tuple[Dict, str]]:
    """Блок L, ось B — стоп у уровня (§2.2 L1) + контроли."""
    b = opora(tf)
    out = [(dict(b), OPORA_TAG[tf])]
    lvw = {"e50": "E50", "e20": "E20", "both": "both (E50, иначе E20)"}
    for kind in ("e50", "e20", "both"):
        for x in (1.0, 1.5, 2.0):
            out.append((dict(b, sl_mode="level", sl_lvl=kind, sl_x=x), f"стоп у уровня {lvw[kind]} − {x} ATR (прокол / у уровня)"))
    for s in CLOSER[tf]:
        out.append((dict(b, sl=s), f"контроль: безусловный стоп {s} ATR"))
    for kind in ("e50", "e20", "both"):
        for x in (1.0, 1.5, 2.0):
            out.append((dict(b, sl_mode="level", sl_lvl=kind, sl_x=x, lvl_shift=30), f"плацебо-уровень (сдвиг 30 дн): стоп у {lvw[kind]} − {x} ATR"))
    if tf == "1h":
        for x in (1.0, 1.5, 2.0):
            out.append((dict(b, sl_mode="level", sl_lvl="both", sl_x=x, lvl_shift=7), f"плацебо-уровень (сдвиг 7 дн): стоп у both − {x} ATR"))
    for kind in ("both", "e50"):
        for x in (1.0, 1.5, 2.0):
            out.append((dict(b, sl_mode="level", sl_lvl=kind, sl_x=x, sl_pierce=x), f"стоп у {lvw[kind]} − {x} ATR только при проколе мельче {x} ATR"))
    return out


def set_E1(tf: str) -> List[Tuple[Dict, str]]:
    """Блок E, входы (§2.4 E1–E7) при прочих условиях опоры (область стоимости, ранг ≥ 0.8, лонг)."""
    b = opora(tf)
    out = [(dict(b), OPORA_TAG[tf] + " — E1 возврат в ленту")]
    for lvl, k in (("both", 3), ("both", 6), ("e50", 3)):
        out.append((dict(b, ent_x="lvlreb", ent_lvl=lvl, ent_k=k), f"E2 отскок от прокола {lvl} (прокол за {k} баров, закрытие выше уровня) — вместо ленты"))
    for k in (3, 6):
        out.append((dict(b, ent_x="lvlreb_and", ent_lvl="both", ent_k=k), f"E2 лента И отскок от прокола both за {k} баров"))
    for d in (1.5, 2.0, 2.5):
        out.append((dict(b, trigger="dev", d0=d), f"E3 отклонение от средней ≥ {d} ATR"))
    for r in (0.25, 0.5, 1.0):
        out.append((dict(b, trigger="edge", edge_reb=r), f"E4 отскок от края канала ≥ {r} ATR"))
    for lo in (5.0, 10.0):
        out.append((dict(b, trigger="rsi2", rsi2_lo=lo), f"E5 RSI2 ≤ {lo:g}"))
    for lo in (15.0, 20.0):
        out.append((dict(b, trigger="rsi7", rsi7_lo=lo), f"E5 RSI7 ≤ {lo:g}"))
    for c in ("pin", "ppr", "ob"):
        out.append((dict(b, confirm=c), f"E6 лента + подтверждение {c} (биржевые свечи)"))
    for o in ((6, 12) if tf == "1h" else (3, 6)):
        out.append((dict(b, ent_x="extc", ent_o=o), f"E7 причинный минимум (окно {o} баров, подтверждён 2 барами)"))
    return out


def set_E1P(tf: str) -> List[Tuple[Dict, str]]:
    """Плацебо «случайный бар той же доли» (randm:core) для входов, прошедших правило оси в p·5: 1h — E4 отскок от края 0.5 ATR (20 сидов), E6 ob (20);
    4h — E6 pin (50). Узел 0 — сам вход."""
    b = opora(tf)
    out: List[Tuple[Dict, str]] = []
    specs = ((dict(trigger="edge", edge_reb=0.5), "E4 край 0.5", 20), (dict(confirm="ob"), "E6 ob", 20)) if tf == "1h" else ((dict(confirm="pin"), "E6 pin", 50),)
    for mod, name, n in specs:
        out.append((dict(b, **mod), f"{name} — вход"))
        for s in range(1, n + 1):
            out.append((dict(b, **mod, ent_x="randm:core", ent_seed=s), f"{name} — плацебо случайный бар той же доли, сид {s}"))
    return out


def set_X1(tf: str, mod: Dict | None = None, tag: str = "") -> List[Tuple[Dict, str]]:
    """Блок E, выходы X2–X6, X8 (§2.4) на входе mod (по умолчанию опора)."""
    b = dict(opora(tf), **(mod or {}))
    nm = tag or ("опора F1а" if tf == "1h" else "опора F4в")
    out = [(dict(b), f"{nm} — X1 выход за средней")]
    for tg in ("poc", "mix"):
        for ex in ("close", "touch"):
            out.append((dict(b, tgt=tg, tgt_exec=ex, tgt_k=0.5), f"{nm} — X2 цель {tg} ({'средняя + 0.5 × (VAH − средняя)' if tg == 'mix' else 'POC'}), исполнение {ex}"))
    for hb in (48, 168):
        out.append((dict(b, hb=hb), f"{nm} — X3 барьер {hb} ч"))
    for sp in ("legs", "frac"):
        out.append((dict(b, tgt="far", split=sp, split_frac=0.5), f"{nm} — X4 частичный выход {sp} по средней, остаток до VAH"))
    for tx in (1.0, 2.0):
        out.append((dict(b, trail_x=tx, trail_act=1.0), f"{nm} — X5 трейлинг {tx} ATR после хода ≥ 1 ATR"))
    out.append((dict(b, va_exit=0.5), f"{nm} — X6 выход за границей области ≥ 0.5 ATR (va_exit)"))
    out.append((dict(b, regime_exit="any"), f"{nm} — X6 выход по старту тренда против позиции (regime_exit any)"))
    for s in ((2.5, 4.5) if tf == "1h" else (4.0, 6.5)):
        out.append((dict(b, sl=s), f"{nm} — X8 стоп {s} ATR"))
    return out


def set_X1E4(tf: str) -> List[Tuple[Dict, str]]:
    return set_X1(tf, dict(trigger="edge", edge_reb=0.5), "E4 край 0.5")


def set_E4S(tf: str) -> List[Tuple[Dict, str]]:
    """Устойчивость кандидата 1h E4 (отскок от края канала): узел 0 — E4 0.5 / допуск 0.25; плато 3 × 3 edge_reb {0.25, 0.5, 1.0} × edge_tol {0.15, 0.25, 0.4};
    сочетания (≤ 2, бриф §2.4): E4 + X4 frac (частичный выход по средней, остаток до VAH), E4 + стоп у уровня E20 − 1.0 ATR."""
    b = opora(tf)
    e4 = dict(b, trigger="edge", edge_reb=0.5, edge_tol=0.25)
    out = [(dict(e4), "E4 край 0.5 / допуск 0.25 (центр)")]
    for reb in (0.25, 0.5, 1.0):
        for tol in (0.15, 0.25, 0.4):
            if reb == 0.5 and tol == 0.25:
                continue
            out.append((dict(b, trigger="edge", edge_reb=reb, edge_tol=tol), f"E4 плато: отскок {reb} ATR, допуск касания {tol} ATR"))
    out.append((dict(e4, tgt="far", split="frac", split_frac=0.5), "сочетание E4 + X4 frac (половина по средней, остаток до VAH)"))
    out.append((dict(e4, sl_mode="level", sl_lvl="e20", sl_x=1.0), "сочетание E4 + стоп у уровня E20 − 1.0 ATR"))
    return out


def set_M2G(tf: str) -> List[Tuple[Dict, str]]:
    """Блок M2.3 — гейты ML на стенде по головам-кандидатам скрина (файл m2_heads_<ТФ>.json: список голов): опора (none), base_dp; вето по квантили pf100
    q {0.3, 0.4, 0.5}; для sx — абсолютная вероятность P {0.3, 0.4, 0.5} (abs:<голова>:P — вход, если прогноз > −P); «И» — режим (cont / contx, q 0.4) × MAE (sx, P 0.4);
    правила вместо модели: вето высокого ATR % (nref_mae) и ранга волатильности (nref_volrank) той же квантили."""
    b = opora(tf)
    heads = json.load(open(os.path.join(BASE, f"m2_heads_{tf}.json")))
    out = [(dict(b), f"{OPORA_TAG[tf]} — без ML"), (dict(b, ml="base_dp"), "популяция do_predict (без вето)")]
    for h in heads:
        for q in (0.3, 0.4, 0.5):
            out.append((dict(b, ml=f"veto:{h}:{q}"), f"вето {h} нижние {int(q * 100)} % (pf100)"))
        if h.startswith("sx"):
            for p in (0.3, 0.4, 0.5):
                out.append((dict(b, ml=f"abs:{h}:{p}"), f"вето {h}: P(MAE ≥ порога) ≥ {p}"))
    conts = [h for h in heads if h.startswith("cont")]
    sxs = [h for h in heads if h.startswith("sx")]
    if conts and sxs:
        out.append((dict(b, ml=f"veto:{conts[0]}:0.4+abs:{sxs[0]}:0.4"), f"И: вето {conts[0]} 40 % + {sxs[0]} P ≥ 0.4"))
    for q in (0.3, 0.4, 0.5):
        out.append((dict(b, ml=f"veto:nref_mae:{q}"), f"правило: вето верхних {int(q * 100)} % ATR % (nref_mae)"))
        out.append((dict(b, ml=f"veto:nref_volrank:{q}"), f"правило: вето верхних {int(q * 100)} % ранга волатильности (nref_volrank)"))
    return out


def set_M2X(tf: str) -> List[Tuple[Dict, str]]:
    """Блок E, X7 (бриф §2.4) / M2.1: выход по прогнозу «режим сломается» — головы cont* из m2_heads_<ТФ>.json, порог P {0.3, 0.4, 0.5} (выход, если прогноз < P)."""
    b = opora(tf)
    heads = [h for h in json.load(open(os.path.join(BASE, f"m2_heads_{tf}.json"))) if h.startswith("cont")]
    out = [(dict(b), f"{OPORA_TAG[tf]} — без выхода по прогнозу")]
    for h in heads:
        for p in (0.3, 0.4, 0.5):
            out.append((dict(b, mlx_head=h, mlx_thr=p), f"X7 выход, если прогноз {h} < {p}"))
    return out


def set_M2P(tf: str) -> List[Tuple[Dict, str]]:
    """Блок M2.4 — плацебо ML (200 розыгрышей случайного вето той же доли, K2′ по розыгрышу) для кандидатов p·9: 1h вето contx 30 % / 40 %."""
    b = opora(tf)
    return [(dict(b, ml="veto:contx_k6t:0.3"), "вето contx_k6t нижние 30 % (pf100)"), (dict(b, ml="veto:contx_k6t:0.4"), "вето contx_k6t нижние 40 % (pf100)")]


def set_M2S(tf: str) -> List[Tuple[Dict, str]]:
    """Блок M2.4 — оси модели (сиды, окно обучения) и плато по q: опора и вето contx q {0.2, 0.3, 0.4, 0.5} на дампе оси."""
    b = opora(tf)
    out = [(dict(b), f"{OPORA_TAG[tf]} — без ML")]
    for q in (0.2, 0.3, 0.4, 0.5):
        out.append((dict(b, ml=f"veto:contx_k6t:{q}"), f"вето contx_k6t нижние {int(q * 100)} % (pf100)"))
    return out


def set_F1(tf: str) -> List[Tuple[Dict, str]]:
    """Блок F (freqtrade, 1h): узлы для сверки стенд slip 0 ↔ freqtrade — 0 F1а + стоп у уровня E20 − 1.0 ATR (L1), 1 E4 отскок от края 0.5 / допуск 0.25."""
    b = opora(tf)
    return [(dict(b, sl_mode="level", sl_lvl="e20", sl_x=1.0), "F1а + стоп у уровня E20 − 1.0 ATR (L1)"),
            (dict(b, trigger="edge", edge_reb=0.5, edge_tol=0.25), "E4 отскок от края канала 0.5 ATR")]


def set_C12(tf: str) -> List[Tuple[Dict, str]]:
    """Информация к финальному отчёту: сочетание узлов L1 (стоп у уровня E20 − 1.0) и ML (вето contx 30 %) на 1h F1а; опора и оба узла по отдельности."""
    b = opora(tf)
    lv = dict(sl_mode="level", sl_lvl="e20", sl_x=1.0)
    return [(dict(b), f"{OPORA_TAG[tf]}"), (dict(b, **lv), "стоп у уровня E20 − 1.0"), (dict(b, ml="veto:contx_k6t:0.3"), "вето contx 30 %"),
            (dict(b, **lv, ml="veto:contx_k6t:0.3"), "стоп у уровня E20 − 1.0 + вето contx 30 %")]


def set_M2P2(tf: str) -> List[Tuple[Dict, str]]:
    """Плацебо ML (K2′) для соседа плато q 0.2 (вне пре-регистрированной сетки — информация)."""
    return [(dict(opora(tf), ml="veto:contx_k6t:0.2"), "вето contx_k6t нижние 20 % (pf100)")]


def set_E1S(tf: str) -> List[Tuple[Dict, str]]:
    """Блок E, шорт-зеркала входов E1–E7 (справочно, без ML; бриф §2.4): те же узлы set_E1 со стороной short."""
    return [(dict(n, sides="short"), f"шорт-зеркало: {t}") for n, t in set_E1(tf)]


def set_M2R(tf: str) -> List[Tuple[Dict, str]]:
    """Блок M2.1, правила вместо модели (дополнение к p·9): ATR % по портфелю (вето нижних q ATR % = правило «ATR % выше q сигналов портфеля» линии 2H) и ref_hold."""
    b = opora(tf)
    out = [(dict(b), f"{OPORA_TAG[tf]} — без ML")]
    for q in (0.3, 0.4, 0.5):
        out.append((dict(b, ml=f"veto:ref_mae:{q}"), f"правило: ATR % выше {int(q * 100)} % сигналов портфеля (вето нижних, ref_mae)"))
        out.append((dict(b, ml=f"veto:ref_hold:{q}"), f"правило: вето нижних {int(q * 100)} % ref_hold (закрытие у дна паттерна)"))
    return out


SETS = {"L1": set_L1, "E1": set_E1, "E1P": set_E1P, "X1": set_X1, "X1E4": set_X1E4, "E4S": set_E4S, "M2G": set_M2G, "M2X": set_M2X,
        "M2P": set_M2P, "M2S": set_M2S, "F1": set_F1, "C12": set_C12, "M2P2": set_M2P2, "E1S": set_E1S, "M2R": set_M2R}


def main() -> None:
    name, tag = sys.argv[1], sys.argv[2]
    tfs = sys.argv[3].split(",") if len(sys.argv) > 3 else ["1h", "4h"]
    for tf in tfs:
        nodes = SETS[name](tf)
        p = os.path.join(BASE, f"nodes_{tag}_{tf}.json")
        json.dump([n for n, _ in nodes], open(p, "w"), ensure_ascii=False, indent=0)
        json.dump([f"{tf} {t}" for _, t in nodes], open(os.path.join(BASE, f"nodes_{tag}_{tf}_tags.json"), "w"), ensure_ascii=False, indent=0)
        print(f"{p}: {len(nodes)} узлов")


if __name__ == "__main__":
    main()
