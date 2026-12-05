"""
Grid 1h / 4h, часть 1, блок M3 (бриф §2.6): узлы стенда с ML-гейтом по дампу `gh_pooled` для носителей ТФ (`ml_carriers_h_<ТФ>.json`).
Файл на носителя: узел 0 — носитель без ML (колонка «против носителя»), далее гейты (порог по портфелю pf100, все 36 пар):
  вето прогноза просадки   veto:mae_H:q (H — сетка ТФ, q {0.3, 0.4, 0.5}; на шорт-событиях стенд берёт зеркальную maes_H);
  абсолютный порог MAE     abs:mae_H:h (h {1.0, 1.5, 2.0} ATR, только опорный H);
  MAE в долях стопа        abs:dg_<носитель>:h, h = доля {0.5, 0.8} × стоп носителя в ATR;
  исход решётки            veto:rg_<носитель>:q (q {0.3, 0.4, 0.5}), abs:rg_<носитель>:0 (прогноз исхода > 0);
  стоп внутри сделки       veto:st_<носитель>:q (q {0.2, 0.3, 0.4}); время до стопа veto:tts_<носитель>:q (q {0.2, 0.3});
  «И» двух голов           veto:mae_H:q + veto:rg_<носитель>:q (q 0.3 / 0.3, 0.4 / 0.3);
  стоп-кластер (портфель)  veto:sc24:q (q {0.1, 0.2, 0.3}); правило «пауза после ≥ 3 стопов за 24 ч» abs:ref_pstop24:2.5;
  правила вместо модели    veto:ref_mae:q (ATR % — m3 № 1, q {0.3, 0.4, 0.5}), veto:ref_volrank:q (q {0.3, 0.4}), veto:ref_rg_<носитель>:0.3 (глубина сетапа).
Головы, которых нет в дампе, пропускаются (--heads — список голов дампа).
    python3 analytics/runs/grid_range/gh_ml_nodes.py --tf 1h --H 11,17,26 --Hopt 17 --heads mae_17 rg_k6t ... --carriers k6t k6s --tag h_9_1h
"""
from __future__ import annotations

import argparse
import json
import os
from typing import List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE_WORD = {"long": "лонг", "short": "шорт", "both": "обе стороны"}
HEAD_OF = {"k6v": "k6t"}             # F4в: сетапы те же, что у F4б (отличается шаг решётки) — головы исхода носителя k6t


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tf", required=True)
    ap.add_argument("--H", required=True, help="сетка H через запятую (вето mae)")
    ap.add_argument("--Hopt", type=int, required=True, help="опорный H (abs и «И»)")
    ap.add_argument("--heads", nargs="+", required=True, help="головы, которые есть в дампе")
    ap.add_argument("--carriers", nargs="+", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--short", action="store_true", help="сокращённая сетка (варианты модели / окна / набора): опорные гейты")
    ap.add_argument("--no-rules", action="store_true",
                    help="h·12, оси модели: без правил вместо модели (ref_*, пауза после стопов) и без абсолютных порогов mae — правила от дампа не зависят, они уже в h·11")
    ap.add_argument("--ext-only", action="store_true",
                    help="h·17: только гейты экстремума ext_O (головы прошли скрин M1 — CANDIDATE) + носитель без ML и правило «позиция в окне» ref_ext_O")
    a = ap.parse_args()
    cars = json.load(open(os.path.join(HERE, f"ml_carriers_h_{a.tf}.json")))
    hs = [int(x) for x in a.H.split(",")]
    have = set(a.heads)
    for c_node in a.carriers:
        c = HEAD_OF.get(c_node, c_node)                  # носитель голов исхода
        base = dict(cars[c_node]["node"])
        sl = float(base.get("sl", 3.5))
        side = SIDE_WORD.get(str(base.get("sides", "both")), "обе стороны")
        specs: List[Tuple[str, str]] = [("none", "без ML"), ("base_dp", "без ML на популяции do_predict = 1")]
        mae_ok = lambda h: f"mae_{h}" in have  # noqa: E731
        if a.ext_only:
            for h in sorted(x for x in have if x.startswith("ext_")):
                specs += [(f"veto:{h}:{q}", f"вето прогноза экстремума {h[4:]} баров, нижние {int(q * 100)} %") for q in (0.3, 0.4, 0.5)]
                specs += [(f"veto:ref_{h}:0.3", f"правило: позиция в окне {h[4:]} баров, нижние 30 %")]
        elif not a.short:
            for h in hs:
                if mae_ok(h):
                    specs += [(f"veto:mae_{h}:{q}", f"вето прогноза просадки {h} баров, нижние {int(q * 100)} %") for q in (0.3, 0.4, 0.5)]
            if mae_ok(a.Hopt) and not a.no_rules:
                specs += [(f"abs:mae_{a.Hopt}:{x}", f"прогноз просадки {a.Hopt} баров мельче {x} ATR") for x in (1.0, 1.5, 2.0)]
            if f"dg_{c}" in have:
                specs += [(f"abs:dg_{c}:{round(fr * sl, 3)}", f"прогноз MAE сделки мельче {fr} × стоп") for fr in (0.5, 0.8)]
            if f"rg_{c}" in have:
                specs += [(f"veto:rg_{c}:{q}", f"вето прогноза исхода решётки, нижние {int(q * 100)} %") for q in (0.3, 0.4, 0.5)]
                specs += [(f"abs:rg_{c}:0", "прогноз исхода решётки > 0")]
            if f"st_{c}" in have:
                specs += [(f"veto:st_{c}:{q}", f"вето прогноза «стоп в сделке», нижние {int(q * 100)} %") for q in (0.2, 0.3, 0.4)]
            if f"tts_{c}" in have:
                specs += [(f"veto:tts_{c}:{q}", f"вето прогноза времени до стопа, нижние {int(q * 100)} %") for q in (0.2, 0.3)]
            if mae_ok(a.Hopt) and f"rg_{c}" in have:
                specs += [(f"veto:mae_{a.Hopt}:0.3+veto:rg_{c}:0.3", "И: вето MAE 30 % и исхода 30 %"),
                          (f"veto:mae_{a.Hopt}:0.4+veto:rg_{c}:0.3", "И: вето MAE 40 % и исхода 30 %")]
            if "sc24" in have:
                specs += [(f"veto:sc24:{q}", f"портфель: вето прогноза стоп-кластера, нижние {int(q * 100)} %") for q in (0.1, 0.2, 0.3)]
            if not a.no_rules:
                specs += [("abs:ref_pstop24:2.5", "правило: пауза после ≥ 3 пар со стопом за 24 ч")]
            # 4h: своя метка кластера почти пустая (sc24 без набора) — рыночная голова sx24 по стопам цепочки 1h F1а и её правило ref_pstop24_x (h·10)
            if "sx24" in have:
                specs += [(f"veto:sx24:{q}", f"портфель: вето прогноза стоп-кластера цепочки 1h, нижние {int(q * 100)} %") for q in (0.1, 0.2, 0.3)]
                if not a.no_rules:
                    specs += [("abs:ref_pstop24_x:2.5", "правило: пауза после ≥ 3 пар со стопом цепочки 1h за 24 ч")]
            if not a.no_rules:
                specs += [(f"veto:ref_mae:{q}", f"правило: ATR % выше {int(q * 100)} % сигналов портфеля") for q in (0.3, 0.4, 0.5)]
                specs += [(f"veto:ref_volrank:{q}", f"правило: ранг волатильности выше {int(q * 100)} %") for q in (0.3, 0.4)]
                specs += [(f"veto:ref_rg_{c}:0.3", "правило: глубина сетапа выше 30 %")]
        else:
            if mae_ok(a.Hopt):
                specs += [(f"veto:mae_{a.Hopt}:{q}", f"вето прогноза просадки {a.Hopt} баров, нижние {int(q * 100)} %") for q in (0.3, 0.4)]
            if f"rg_{c}" in have:
                specs += [(f"veto:rg_{c}:{q}", f"вето прогноза исхода решётки, нижние {int(q * 100)} %") for q in (0.3, 0.4)]
            if f"st_{c}" in have:
                specs += [(f"veto:st_{c}:0.3", "вето прогноза «стоп в сделке», нижние 30 %")]
            if "sc24" in have:
                specs += [("veto:sc24:0.2", "портфель: вето прогноза стоп-кластера, нижние 20 %")]
            if "sx24" in have:
                specs += [("veto:sx24:0.2", "портфель: вето прогноза стоп-кластера цепочки 1h, нижние 20 %")]
        nodes, tags = [], []
        for ml, lab in specs:
            nodes.append(dict(base, ml=ml))
            tags.append(f"{a.tf}:{c_node} ({side}) [{ml}] — {lab}")
        tg = f"{a.tag}_{c_node}"
        json.dump(nodes, open(os.path.join(HERE, f"nodes_{tg}.json"), "w"), ensure_ascii=False, indent=0)
        json.dump(tags, open(os.path.join(HERE, f"nodes_{tg}_tags.json"), "w"), ensure_ascii=False, indent=0)
        print(f"nodes_{tg}.json: {len(nodes)} узлов")


if __name__ == "__main__":
    main()
