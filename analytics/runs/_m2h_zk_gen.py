#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 1 плана пользователя (21.09.2026): АНСАМБЛЬ СИДОВ для двух отобранных конфигов.

Конфиги (лучшие по медиане и худшему сиду в батче `zseed`, §29.11.1):
  A `zd_r24c25_m12c40` — схема Ишимоку: исход в R H24 отсечь 25 % И MAE H12 отсечь 40 % (Σ IS по сидам 615/649/829)
  B `zvt_mae12_c40`    — MAE-голова соло H12, отсечь 40 % (648/829/613)

Ансамбль: `freqai.model_training_parameters.seed_ensemble_k = K` → на КАЖДУЮ голову обучается K регрессоров
с сидами base…base+K−1, предсказание = среднее по K (`_MultiHeadModel.predict`).

⚠️ Ошибка #40: при K базовые сиды для оценки разброса брать с шагом ≥ K, иначе прогоны делят под-модели
и разброс занижен. Поэтому: K=3 → базы 42/45/48; K=5 → базы 42/47/52. Контроль K=1 уже посчитан на 42/44/46.

ЗАПУСК (VPS-2, docker): python _m2h_zk_gen.py [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zk"
CFGS = ("zd_r24c25_m12c40", "zvt_mae12_c40")
PLAN = {3: (42, 45, 48), 5: (42, 47, 52)}          # K → базовые сиды (шаг ≥ K, под-модели не пересекаются)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    q3, q5 = [], []
    for cfg in CFGS:
        src = json.loads((CDIR / f"{cfg}.json").read_text())
        for k, seeds in PLAN.items():
            for seed in seeds:
                c = copy.deepcopy(src)
                mtp = c["freqai"]["model_training_parameters"]
                mtp["seed"], mtp["seed_ensemble_k"] = seed, k
                name = f"zk{k}s{seed}_{cfg}"
                c["freqai"]["identifier"] = name
                c["bot_name"] = f"MACross-2H-{name}"
                if a.write:
                    (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
                (q3 if k == 3 else q5).append(f"ZK\tm2h/{name}\t-\tXGBoostMultiMACross\n")
    if a.write:
        (OUT / "run_queue_zk3.tsv").write_text("".join(q3))
        (OUT / "run_queue_zk5.tsv").write_text("".join(q5))
    print(f"K=3: {len(q3)} конфигов × 5 лет = {len(q3) * 5} прогонов (базы {PLAN[3]})")
    print(f"K=5: {len(q5)} конфигов × 5 лет = {len(q5) * 5} прогонов (базы {PLAN[5]})")


if __name__ == "__main__":
    main()
