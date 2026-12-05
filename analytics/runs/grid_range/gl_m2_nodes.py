"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9): узлы программы — 15 узлов сводки пользователя (`out/m1_interim_top15.md`), базы, сетка окна
области стоимости, узлы каденции 14 и узлы freqtrade (классы `GridM2_<№>` для движка `GridRangePredFile`).

    python3 gl_m2_nodes.py stand --out <nodes.json>            # 15 узлов + базы g / k1 / k3 / k6 (стенд m2_s / m2_s0)
    python3 gl_m2_nodes.py vp --out <nodes.json>               # §9.3: (базы + № 1, 3, 8, 9, 11, 15) × vp_n {12 … 60}
    python3 gl_m2_nodes.py c14 --out <nodes.json>              # §9.4: ML-узлы № 6–15
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_nodes.py ft   # (контейнер) out/m2/m2_ft_nodes.json + out/m2/GridM2Nodes.py
    python3 gl_m2_nodes.py grid --num 8                        # секция grid узла для gen_bt_config (из out/m2/m2_ft_nodes.json; 0 — регрессия G, ml none)
    python3 gl_m2_nodes.py cls --num 8                         # класс стратегии узла
Режимы stand / vp / c14 / grid / cls — только stdlib (хост ВПС3); ft импортирует стенд (pf_key) — в контейнере.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_nodes import CARRIER_NODES  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_C = "/home/dev/trade/analytics/runs/grid_range/out"          # пути в контейнерах (стенд / freqtrade)
PRED_C = "/home/dev/trade/analytics/runs/grid_range/pred"
DUMP = "m2_top15"

# (№, носитель, гейт стенда, узел словами) — сводка пользователя out/m1_interim_top15.md
TOP15: List[Tuple[int, str, str, str]] = [
    (1, "k1", "veto:ref_mae:0.4", "К1 + ATR % выше 40 % недавних сигналов портфеля"),
    (2, "k3", "veto:ref_mae:0.4", "К3 + ATR % выше 40 % сигналов портфеля"),
    (3, "g", "veto:ref_mae:0.5", "G + ATR % выше 50 % сигналов портфеля"),
    (4, "g8", "veto:ref_mae:0.3", "G8 (ранг ≥ 0.8) + ATR % выше 30 %"),
    (5, "k1", "veto:ref_mae:0.3+veto:ref_volrank:0.3", "К1 + ATR % 30 % + ранг волатильности 30 %"),
    (6, "k6", "veto:ref_rg_k6:0.3+veto:mae_13:0.3", "К6 + глубина сетапа 30 % + вето по прогнозу просадки 13 баров 30 %"),
    (7, "k6_8", "abs:mae_13:1.5", "К6_8 (ранг ≥ 0.8) + прогноз просадки 13 баров ≤ 1.5 ATR"),
    (8, "k6", "veto:ref_volrank:0.3+veto:mae_13:0.3", "К6 + ранг 30 % + вето по прогнозу просадки 30 %"),
    (9, "gw8", "abs:mae_13:1.5", "GW8 (обе стороны, ранг ≥ 0.8) + прогноз просадки ≤ 1.5 ATR"),
    (10, "k6_8", "veto:ref_volrank:0.3+veto:mae_13:0.4", "К6_8 + ранг 30 % + вето по прогнозу просадки 40 %"),
    (11, "k3", "seek:ext_12:0.3+veto:hold_13:0.4", "К3 + экстремум 12 (30 %) + «дно держится» 13 баров (40 %)"),
    (12, "k1", "seek:ext_12:0.3+veto:hold_13:0.4", "К1 + экстремум 12 (30 %) + «дно держится» 13 баров (40 %)"),
    (13, "k3", "seek:ext_12:0.3", "К3 + экстремум 12 (30 %)"),
    (14, "k1", "seek:ext_12:0.3", "К1 + экстремум 12 (30 %)"),
    (15, "k3", "seek:ext_3:0.3", "К3 + экстремум 3 (30 %)"),
]
BASES = ["g", "k1", "k3", "k6"]
VP = [12, 18, 24, 30, 36, 40, 50, 60]
VP_NODES = [1, 3, 8, 9, 11, 15]                                    # §9.3: по два лучших узла класса
C14_NODES = list(range(6, 16))                                     # §9.4: ML-узлы


def _top(num: int) -> Tuple[int, str, str, str]:
    return next(t for t in TOP15 if t[0] == num)


def _dump(nodes: List[Dict], tags: List[str], out: str) -> None:
    json.dump(nodes, open(out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов → {out}")


def mode_stand(out: str) -> None:
    tags = [f"{c}|{ml}" for _, c, ml, _ in TOP15] + [f"{c}|none" for c in BASES]
    nodes = [{**CARRIER_NODES[t.split("|")[0]], "ml": t.split("|", 1)[1]} for t in tags]
    _dump(nodes, tags, out)


def mode_vp(out: str) -> None:
    items = [(c, "none") for c in BASES] + [(_top(n)[1], _top(n)[2]) for n in VP_NODES]
    nodes, tags = [], []
    for v in VP:                                     # vp_n — внешний цикл: vp_n меняет таблицу индикаторов, кэш стенда держит ≤ 6 таблиц на пару
        for c, ml in items:
            nodes.append({**CARRIER_NODES[c], "vp_n": v, "ml": ml})
            tags.append(f"{c}|{ml}|{v}")
    _dump(nodes, tags, out)


def mode_c14(out: str) -> None:
    tags = [f"{_top(n)[1]}|{_top(n)[2]}" for n in C14_NODES]
    nodes = [{**CARRIER_NODES[t.split("|")[0]], "ml": t.split("|", 1)[1]} for t in tags]
    _dump(nodes, tags, out)


def mode_ft() -> None:
    """Узлы freqtrade: секция grid = узел стенда + ml + дамп + файл событий порога (ключ стенда `pf_key` при --pred-dir pred/m2_top15)."""
    import grid_stand as gs
    from analytics.signals import grid_gate
    gs.PRED_DIRS = [os.path.join(PRED_C, DUMP)]
    rows = [{"num": 0, "cls": "GridRangePredFile", "tag": "g|none", "words": "регрессия: G без гейта (= GridRangeBaseline)",
             "grid": {**CARRIER_NODES["g"], "ml": "none"}}]
    for num, c, ml, words in TOP15:
        nd = gs.norm_node({**CARRIER_NODES[c], "ml": ml})
        spec, o = gs.parse_ml(ml)
        ev = ""
        if o["pf"] > 0 and grid_gate.quantile_heads(spec):
            ev = gs.pf_events_path(OUT_C, gs.pf_key(nd))
            if not os.path.exists(ev):
                raise RuntimeError(f"№ {num}: нет файла событий {ev} — сначала стенд m2_s с --pred-dir pred/{DUMP}")
        grid = {**CARRIER_NODES[c], "ml": ml, "ml_pred_dir": os.path.join(PRED_C, DUMP), "ml_pf_events": ev}
        rows.append({"num": num, "cls": f"GridM2_{num:02d}", "tag": f"{c}|{ml}", "words": words, "grid": grid})
    d = os.path.join(OUT_C, "m2")
    os.makedirs(d, exist_ok=True)
    json.dump(rows, open(os.path.join(d, "m2_ft_nodes.json"), "w"), ensure_ascii=False, indent=1)
    lines = ['"""',
             "Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.1): 15 узлов сводки пользователя — классы поверх `GridRangePredFile`",
             "с параметрами узла по умолчанию (`NODE`; у вьюера FreqUI секции `grid` нет, в бэктесте секция `grid` конфига — те же значения).",
             "Файл сгенерирован `analytics/runs/grid_range/gl_m2_nodes.py ft` на ВПС3 (ключи файлов событий порога — `grid_stand.pf_key`); вручную не править.",
             '"""',
             "from __future__ import annotations",
             "",
             "import os",
             "import sys",
             "",
             "if os.path.dirname(os.path.abspath(__file__)) not in sys.path:",
             "    sys.path.append(os.path.dirname(os.path.abspath(__file__)))",
             "sys.modules.pop(\"GridRangePredFile\", None)   # вьюер FreqUI: свежий код движка при каждой загрузке узла (без рестарта вьюера)",
             "",
             "from GridRangePredFile import GridRangePredFile, plot_with  # noqa: E402",
             ""]
    for r in rows[1:]:
        spec = r["grid"]["ml"].split("@")[0]
        cols = []
        for k, h, _ in grid_gate.parse_spec(spec):
            cols.append(h if h.startswith(("ref_", "nref_")) else f"&-{h}")
        cols = [c.replace("nref_", "ref_") for c in cols]
        lines += ["", f"class {r['cls']}(GridRangePredFile):",
                  f'    """№ {r["num"]} · {r["words"]} [{r["tag"].replace("|", " · ")}]"""',
                  f"    NODE = {json.dumps(r['grid'], ensure_ascii=False)}",
                  f"    plot_config = plot_with({json.dumps(sorted(set(cols)))})", ""]
    open(os.path.join(d, "GridM2Nodes.py"), "w").write("\n".join(lines).rstrip() + "\n")
    print(f"{len(rows)} узлов freqtrade → {d}/m2_ft_nodes.json, GridM2Nodes.py")


def _ft_row(num: int) -> Dict:
    """Строка узла freqtrade: на хосте ВПС3 — $R/out/m2 (каталог out стенда), иначе — out/ рядом со скриптом."""
    base = os.path.join(os.environ["R"], "out") if os.environ.get("R") else os.path.join(HERE, "out")
    rows = json.load(open(os.path.join(base, "m2", "m2_ft_nodes.json")))
    return next(r for r in rows if r["num"] == num)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["stand", "vp", "c14", "ft", "grid", "cls", "words"])
    ap.add_argument("--out", default=None)
    ap.add_argument("--num", type=int, default=0)
    a = ap.parse_args()
    if a.mode == "stand":
        mode_stand(a.out)
    elif a.mode == "vp":
        mode_vp(a.out)
    elif a.mode == "c14":
        mode_c14(a.out)
    elif a.mode == "ft":
        mode_ft()
    elif a.mode == "grid":
        print(json.dumps(_ft_row(a.num)["grid"], ensure_ascii=False))
    elif a.mode == "cls":
        print(_ft_row(a.num)["cls"])
    else:
        print(_ft_row(a.num)["words"])


if __name__ == "__main__":
    main()
