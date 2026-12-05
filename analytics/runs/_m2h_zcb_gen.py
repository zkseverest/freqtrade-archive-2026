#!/usr/bin/env python3
"""
Трек ZEC 2h: КОМБО четырёх слоёв (22.09.2026, запрос пользователя) — сайзинг + интра + тайм-барьер + тейк-трейл.

Носители: A `zd_r24c25_m12c40` (гейт and_up: голова `r` H24 отсечь 25 % И голова `mae` H12 отсечь 40 %),
          B `zvt_mae12_c40` (гейт score λ=0: голова `mae` H12 отсечь 40 %).
Слои и их одиночный эффект (доход на вложенный капитал / PF мин / PF ср / 2026, A и B):
  сайзинг «недельный тренд ×2.0 вверх, ×0.5 вниз»   A 4.26 / 0.80 / 1.41 / −94   B 4.29 / 0.61 / 1.44 / +285
  тайм-барьер 72 бара                                A 7.86 / 0.51 / 1.74 / +152  B 8.31 / 0.55 / 1.77 / +463
  тайм-барьер 48 баров                               A 6.37 / 0.79 / 1.71 / +197  B 5.88 / 0.61 / 1.60 / +454
  тейк-трейл 0.5 (тейк взводит замок «пик − 0.5 ATR») A 4.76 / 0.80 / 1.48 / −110 B 4.79 / 0.67 / 1.52 / +222
  интра k 0.35 / m 2.0, триггер rate                 A 3.74 / 0.89 / 1.39 / −50   B 3.58 / 0.74 / 1.38 / +407
  интра k 0.35 / m 2.5, триггер closed_bar           A 3.42 / 0.85 / 1.34 / −5    B 3.09 / 0.73 / 1.29 / +492

Замысел комбинаций: тайм-барьер даёт основной прирост дохода, но роняет минимальный годовой PF (0.80 → 0.51 у A);
интра единственный слой, который минимальный PF поднимает (до 0.89 у A, 0.74 у B) — проверяем, компенсирует ли он
провал худшего года; тейк-трейл при длинном удержании работает на выросшем числе тейков (11 против 6 в 2025 у A);
сайзинг у B улучшает 2026, у A ухудшает — поэтому есть комбо без сайзинга.

ЗАПУСК (VPS-2, docker): python _m2h_zcb_gen.py [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zcb"
BASE = {"A": "zd_r24c25_m12c40", "B": "zvt_mae12_c40"}          # чистые носители (без слоёв)
SIZING = {"wtrend": {"up": 2.0, "down": 0.5}}
INTRA_R = {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0, "trigger": "rate"}
INTRA_C = {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.5}
TT = 0.5

# имя → (сайзинг?, интра, тайм-барьер, тейк-трейл?)
COMBOS = {
    "k1": (True, INTRA_R, 72, True),    # полный стек, длинный
    "k2": (True, INTRA_R, 48, True),    # полный стек, умеренный
    "k4": (True, INTRA_R, 72, False),   # длинный + интра, без тейк-трейла
    "k5": (True, INTRA_R, 48, False),   # умеренный + интра, без тейк-трейла
    "k6": (True, INTRA_C, 72, True),    # интра-вариант с лучшим 2026 (closed_bar, цель 2.5)
    "k7": (False, INTRA_R, 72, True),   # без сайзинга — проверка его вклада (у A он портит 2026)
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue, made = [], []

    for tag, base in BASE.items():
        src = json.loads((CDIR / f"{base}.json").read_text())
        for key, (sizing, intra, mb, tt) in COMBOS.items():
            c = copy.deepcopy(src)
            m = c["macross"]
            if sizing:
                m["sizing"] = copy.deepcopy(SIZING)
            if intra:
                m["intra"] = copy.deepcopy(intra)
                c["position_adjustment_enable"] = True
            m["max_bars"] = mb
            if tt:
                m["tp_trail_atr"] = TT
            name = f"zcb_{tag}_{key}"
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZCB\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            made.append((name, "сайзинг" if sizing else "—",
                         f"интра k{intra['pullback_atr']}/m{intra['target_atr']}"
                         f"{'/rate' if intra.get('trigger') == 'rate' else ''}",
                         f"mb{mb}", f"tt{TT}" if tt else "—"))
    if a.write:
        (OUT / "run_queue_zcb.tsv").write_text("".join(queue))
    print(f"комбо: {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов")
    for n, s, i, mb, tt in made:
        print(f"  {n:12s} | {s:8s} | {i:24s} | {mb:5s} | {tt}")


if __name__ == "__main__":
    main()
