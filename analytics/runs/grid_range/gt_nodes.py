"""
Grid TF (фабрика Grid_TF_Compare, бриф `agent/factory/briefs/Grid_TF_Compare_2026-10.md` §2): генератор узлов стенда — носители × параметризация окон × оси.

Носители (паспорта 2h, бриф §2.2; GN8 = GW8 — один и тот же узел, журнал Grid_Range_ML §… «GN8 = GW8»):
    G     — лента 20 / 2σ, возврат внутрь при цене в области стоимости 50 баров, ранг ATR % ≥ 0.5, пин-бар в окне 2 бара, решётка 3 × 0.75 %, выход SMA20,
            стоп 3.5 ATR от первого входа, барьер 96 ч, обе стороны;
    K1    — G + ранг 0.65;  K3 — K1 с решёткой 2 × 1.25 %;  K6 — лонг, без пин-бара, ранг 0.65;  K6_8 — K6 с рангом 0.8;  GW8 — обе стороны, без пин-бара, ранг 0.8.
    FA50  — только для регрессии против `out/f1_fin_s0` (G без решётки, стоп 2.5 ATR, выход prev).
Параметризации (бриф §2.1): a — «окна в барах» (как на 2h); b — «окна во времени» (те же часы, что на 2h):
    1h: лента 40, средняя SMA40 (mean_mode bbmid = SMA(bb_n)), область 100, ATR28 (atr_n), канал 200, возраст 48, окно пин-бара × 2;
    4h: лента 10, SMA10, область 25, ATR7, канал 50, возраст 12, окно пин-бара / 2.  На 2h a = b.
Оси (бриф §2.3) — `--set ключ=значение` поверх носителя (значение — JSON), несколько узлов — `--axis ключ=v1,v2,...`.
    python analytics/runs/grid_range/gt_nodes.py --tag t_1 --tf 1h --param b --carriers G K1 K3 K6 K6_8 GW8 [--set sl=5.0] [--axis vol_min=0.5,0.8]
Выход: analytics/runs/grid_range/nodes_<tag>.json и nodes_<tag>_tags.json (теги словами).
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))

G: Dict = {"trigger": "bb", "regime": "va", "mean_mode": "sma20", "confirm": "pin", "confirm_win": 2, "vol_min": 0.5, "vp_n": 50, "unit": "pct",
           "step": 0.75, "max_adds": 3, "aux_exit": "hold", "add_cond": "always", "level_mode": "step", "sl_mode": "atr", "sl": 3.5, "hb": 96}
CARRIERS: Dict[str, Dict] = {
    "G": dict(G),
    "K1": dict(G, vol_min=0.65),
    "K3": dict(G, vol_min=0.65, step=1.25, max_adds=2),
    "K6": dict(G, confirm="off", confirm_win=0, vol_min=0.65, sides="long"),
    "K6_8": dict(G, confirm="off", confirm_win=0, vol_min=0.8, sides="long"),
    "GW8": dict(G, confirm="off", confirm_win=0, vol_min=0.8),
    "FA50": {"trigger": "bb", "regime": "va", "mean_mode": "sma20", "confirm": "pin", "confirm_win": 2, "vol_min": 0.5, "vp_n": 50,
             "max_adds": 0, "sl_mode": "atr", "sl": 2.5, "hb": 96},
}
WORDS: Dict[str, str] = {
    "G": "G (пин-бар, ранг 0.5, обе стороны)", "K1": "К1 (G + ранг 0.65)", "K3": "К3 (К1, решётка 2 × 1.25 %)",
    "K6": "К6 (лонг, без пин-бара, ранг 0.65)", "K6_8": "К6_8 (лонг, без пин-бара, ранг 0.8)", "GW8": "GW8 (обе стороны, без пин-бара, ранг 0.8)",
    "FA50": "F-A50 (G без решётки, стоп 2.5 ATR)",
}
# окна «во времени» по ТФ (бриф §2.1 б); множитель окна подтверждения пин-бара
TIME_WINDOWS: Dict[str, Dict] = {
    "1h": {"bb_n": 40, "mean_mode": "bbmid", "vp_n": 100, "atr_n": 28, "n": 200, "age_min": 48},
    "2h": {},
    "4h": {"bb_n": 10, "mean_mode": "bbmid", "vp_n": 25, "atr_n": 7, "n": 50, "age_min": 12},
}
CONFIRM_MULT: Dict[str, float] = {"1h": 2.0, "2h": 1.0, "4h": 0.5}


def parametrize(node: Dict, tf: str, param: str) -> Dict:
    """Окна узла по параметризации: a — как есть (в барах), b — те же часы, что на 2h (бриф §2.1)."""
    out = dict(node)
    if param == "a" or tf == "2h":
        return out
    if param != "b":
        raise ValueError(f"параметризация {param}")
    out.update(TIME_WINDOWS[tf])
    if int(out.get("confirm_win", 0)) > 0:
        out["confirm_win"] = max(1, int(round(int(out["confirm_win"]) * CONFIRM_MULT[tf])))
    return out


def axes_plan(base: Dict, tf: str, param: str) -> List[Tuple[str, Dict]]:
    """Однофакторный план осей бриф §2.3 вокруг носителя (после параметризации): по 2 значения на ось (редкая сетка), без опорного.
    ранг {0.5, 0.65, 0.8}; шаг × докупок {0.5, 0.75, 1.0} % × {2, 3}; стоп {2.5, 3.5, 5.0} ATR ТФ; область {в барах 50, во времени, × 1.5 (× 2 на 2h)};
    барьер {48, 96, 168} ч; окно пин-бара ± 1 бар (только у пин-узлов); стороны (лонг ↔ обе); выход SMA ТФ ↔ SMA «во времени» (не на 2h)."""
    out: List[Tuple[str, Dict]] = []
    for v in (0.5, 0.65, 0.8):
        if abs(float(base["vol_min"]) - v) > 1e-9:
            out.append((f"ранг {v}", {"vol_min": v}))
    for st, ad in ((0.5, 3), (1.0, 3), (0.5, 2), (0.75, 2), (1.0, 2)):
        out.append((f"шаг {st} % × {ad} докупки", {"step": st, "max_adds": ad}))
    for sl in (2.5, 5.0):
        out.append((f"стоп {sl} ATR", {"sl": sl}))
    vp0 = int(base["vp_n"])
    if tf == "2h":
        vps = [75, 100]
    elif param == "a":
        vps = [int(TIME_WINDOWS[tf]["vp_n"]), int(round(vp0 * 1.5))]
    else:
        vps = [50, int(round(vp0 * 1.5))]
    for v in vps:
        out.append((f"область {v} баров", {"vp_n": v}))
    for hb in (48, 168):
        out.append((f"барьер {hb} ч", {"hb": hb}))
    if str(base.get("confirm", "off")) != "off":
        cw = int(base["confirm_win"])
        for v in (cw - 1, cw + 1):
            if v >= 1:
                out.append((f"окно пин-бара {v}", {"confirm_win": v}))
    if str(base.get("sides", "both")) == "long":
        out.append(("стороны: обе", {"sides": "both"}))
    else:
        out.append(("стороны: лонг", {"sides": "long"}))
    if tf != "2h":
        if param == "a":
            out.append((f"выход SMA{TIME_WINDOWS[tf]['bb_n']} (во времени)", {"mean_mode": "sman", "mean_n": int(TIME_WINDOWS[tf]["bb_n"])}))
        else:
            out.append(("выход SMA20 (в барах)", {"mean_mode": "sman", "mean_n": 20}))
    return out


def parse_val(s: str):
    """Значение оси: JSON (число / строка в кавычках) или голая строка."""
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return s


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--tf", required=True, choices=["1h", "2h", "4h"])
    ap.add_argument("--param", default="a", choices=["a", "b"])
    ap.add_argument("--carriers", nargs="+", required=True)
    ap.add_argument("--set", nargs="*", default=[], help="ключ=значение поверх носителя (после параметризации)")
    ap.add_argument("--axis", nargs="*", default=[], help="ключ=v1,v2 — узел на каждое значение (оси перемножаются)")
    ap.add_argument("--append", action="store_true", help="дописать к существующему nodes_<tag>.json")
    ap.add_argument("--plan", default="", choices=["", "axes"], help="axes — носитель (узел 0) + однофакторный план осей §2.3")
    ap.add_argument("--variants", default="", help='JSON-список [{"lab": "…", "set": {…}}] поверх носителя (узел 0 — сам носитель); плато / сочетания')
    a = ap.parse_args()
    if a.variants:
        c = a.carriers[0]
        base = parametrize(CARRIERS[c], a.tf, a.param)
        base.update({kv.split("=", 1)[0]: parse_val(kv.split("=", 1)[1]) for kv in a.set})
        nodes = [base]
        tags = [f"{a.tf}-{a.param}:{c} — носитель {WORDS[c]}"]
        for v in json.loads(a.variants):
            nodes.append(dict(base, **v["set"]))
            tags.append(f"{a.tf}-{a.param}:{c} [{v['lab']}]")
        path = os.path.join(HERE, f"nodes_{a.tag}.json")
        json.dump(nodes, open(path, "w"), ensure_ascii=False, indent=0)
        json.dump(tags, open(os.path.join(HERE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=0)
        print(f"{path}: {len(nodes)} узлов")
        for i, t in enumerate(tags):
            print(f"  {i}: {t}")
        return
    if a.plan == "axes":
        nodes, tags = [], []
        for c in a.carriers:
            base = parametrize(CARRIERS[c], a.tf, a.param)
            nodes.append(base)
            tags.append(f"{a.tf}-{a.param}:{c} — носитель {WORDS[c]}")
            for lab, ov in axes_plan(base, a.tf, a.param):
                nodes.append(dict(base, **ov))
                tags.append(f"{a.tf}-{a.param}:{c} [{lab}]")
        path = os.path.join(HERE, f"nodes_{a.tag}.json")
        json.dump(nodes, open(path, "w"), ensure_ascii=False, indent=0)
        json.dump(tags, open(os.path.join(HERE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=0)
        print(f"{path}: {len(nodes)} узлов")
        for i, t in enumerate(tags):
            print(f"  {i}: {t}")
        return
    sets = {kv.split("=", 1)[0]: parse_val(kv.split("=", 1)[1]) for kv in a.set}
    axes = [(kv.split("=", 1)[0], [parse_val(v) for v in kv.split("=", 1)[1].split(",")]) for kv in a.axis]
    combos: List[Dict] = [{}]
    for k, vals in axes:
        combos = [dict(c, **{k: v}) for c in combos for v in vals]
    nodes: List[Dict] = []
    tags: List[str] = []
    for c in a.carriers:
        base = parametrize(CARRIERS[c], a.tf, a.param)
        base.update(sets)
        for cb in combos:
            nd = dict(base, **cb)
            nodes.append(nd)
            extra = "; ".join(f"{k}={v}" for k, v in {**sets, **cb}.items())
            tags.append(f"{a.tf}-{a.param}:{c}" + (f" [{extra}]" if extra else "") + f" — {WORDS[c]}")
    path = os.path.join(HERE, f"nodes_{a.tag}.json")
    tpath = os.path.join(HERE, f"nodes_{a.tag}_tags.json")
    if a.append and os.path.exists(path):
        nodes = json.load(open(path)) + nodes
        tags = json.load(open(tpath)) + tags
    json.dump(nodes, open(path, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(tpath, "w"), ensure_ascii=False, indent=0)
    print(f"{path}: {len(nodes)} узлов")
    for i, t in enumerate(tags):
        print(f"  {i}: {t}")


if __name__ == "__main__":
    main()
