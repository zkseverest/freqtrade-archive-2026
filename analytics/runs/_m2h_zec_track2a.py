#!/usr/bin/env python3
"""Трек ZEC — конструкции выхода на лучшей по Σ версии шага 1 (задание пользователя 10.09.2026):
трейлинг на разных размерах отката и выход по N подряд свечам против позиции.

База: `z1_zec_e520_s3_h36` — EMA 5/20, стоп 3 / тейк 6 ATR14, тайм-барьер 36 свечей (72 ч);
шаг 1 дал Σ IS +276, мин PF 0.60, 2023 −268 / 0.60, 2026 +198 / 1.41.

Группы конфигов `z2_zec_<код>`:
  T  trail<D>   — runner_mode "trailc": тейк и тайм-барьер заменены трейлом по закрытиям,
                  откат D ∈ {0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0} ATR от закрытого пика
  H  th         — runner_mode "th" (держать, пока тренд жив) и "both" (гибрид) для сравнения
  A  ag<N>      — выход по N ∈ {2, 3} подряд закрытым свечам против позиции (родные выходы сохранены)
  C  комбо      — трейл × «2 свечи против» на трёх откатах
Контроль — сама база шага 1 (уже посчитана в батче `z1`).

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track2a.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

TRAILS = (0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0)
AGAINST = (2, 3)
COMBO_TRAILS = (1.0, 1.5, 2.0)


def tag(x: float) -> str:
    return str(x).replace(".", "")


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC: трейл и выход по свечам против")
    ap.add_argument("--base", default="/freqtrade/configs/pairs/m2h/z1_zec_e520_s3_h36.json")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    base = json.loads(Path(args.base).read_text())
    cdir, out = Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    queue, rows = [], []

    def add(code: str, patch: dict, desc: str) -> None:
        c = copy.deepcopy(base)
        c["macross"].update(patch)
        name = f"z2_zec_{code}"
        c["bot_name"] = f"MACross-2H-{name}"
        if args.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\tbase")
        rows.append({"cfg": name, "группа": code[:2], "описание": desc})

    for d in TRAILS:                                    # T: трейл по закрытиям
        add(f"trail{tag(d)}", {"runner_mode": "trailc", "runner_trail_atr": d},
            f"трейл по закрытиям, откат {d} ATR (тейк и тайм-барьер заменены)")
    add("th", {"runner_mode": "th"}, "держать, пока тренд жив (без трейла)")
    for d in (1.0, 2.0):                                # гибрид
        add(f"both{tag(d)}", {"runner_mode": "both", "runner_trail_atr": d},
            f"гибрид: тренд жив + трейл {d} ATR")
    for n in AGAINST:                                   # A: свечи против
        add(f"ag{n}", {"exit_n_against": n}, f"выход по {n} подряд свечам против позиции (родные выходы целы)")
    for d in COMBO_TRAILS:                              # C: комбо
        add(f"trail{tag(d)}ag2", {"runner_mode": "trailc", "runner_trail_atr": d, "exit_n_against": 2},
            f"трейл {d} ATR + выход по 2 свечам против")
    if args.write:
        (out / "run_queue_z2.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame([{"pair": "ZEC", "champion": "z1_zec_e520_s3_h36",
                       "version": "e5/20 3.0/6.0 hb36 (шаг 1)", "note": "контроль трека: Σ 276, мин PF 0.60",
                       "configs": len(queue), "emv": True}]).to_csv(out / "v2_champions_z2.csv", index=False)
        pd.DataFrame(rows).to_csv(out / "z2_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 6 лет = {len(queue) * 6}")
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
