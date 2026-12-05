#!/usr/bin/env python3
"""
Трек ZEC 2h: сиды 44/46 для топ-N кандидатов батчей `zvt` + `zd` (21.09.2026, запрос пользователя).

Источник отбора — `batch_reports/zec_rank.csv` (скрипт `_m2h_zec_rank.py`): ранг по профиту, минимальному
и среднему годовому PF и перцентилю плацебо. Конфиг-источник копируется как есть, меняются только
`model_training_parameters.seed` и `freqai.identifier` → различие между строками = ТОЛЬКО сид.

Отдельно: соло-конфиги (гейт `score` с `score_lam` = 0) имеют вторую голову-балласт на наборе ПЕРВОЙ головы
(она не входит в гейт, но обучается). Для них дополнительно делается вариант `…_f` со своим набором второй
головы (`zec3_e520_slf`) на ВСЕХ сидах, включая 42, — проверка, что балласт не влияет на сделки.

Очередь — ОДНОЙ группой (урок батча r3seeds 18.09: группа = пара → оркестратор ждёт на границе группы
и держит 2 воркера из 5).

ЗАПУСК (VPS-2, docker): python _m2h_zseed_gen.py --top 15 [--seeds 44 46] [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zseed"
FL_RUNS = ROOT / "analytics/runs/feature_lab"
# наборы под метку «стоп раньше тейка» (`sl_first`) по горизонтам — для второй головы соло-конфигов:
# у соло гейт смотрит только на первую голову, но вторая обучается, и её набор должен быть под ЕЁ метку
# и ЕЁ горизонт (правило #47), а в конфигах-источниках ей подставлен набор первой головы.
SLF_BY_H = {6: "zec5_e520_slf_h6", 12: "zec5_e520_slf_h12", 24: "zec3_e520_slf", 36: "zec5_e520_slf_h36"}


def latest_set(name: str) -> list[str] | None:
    for r in sorted(FL_RUNS.glob(f"*_{name}"), reverse=True):
        p = r / "selected_features.yaml"
        if p.exists():
            feats = yaml.safe_load(p.read_text()).get("features") or []
            if feats:
                return [f"%-{f}" for f in feats]
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--seeds", type=int, nargs="+", default=[44, 46])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    rank = pd.read_csv(ROOT / "analytics/runs/m2h/batch_reports/zec_rank.csv").head(a.top)
    slf = {h: latest_set(n) for h, n in SLF_BY_H.items()}
    queue: list[str] = []
    made: list[tuple[str, str, int]] = []

    for cfg in rank["cfg"]:
        src = json.loads((CDIR / f"{cfg}.json").read_text())
        solo = str(src["macross"].get("gate")) == "score" and float(src["macross"].get("score_lam", 1.0)) == 0.0
        for seed in a.seeds:
            c = copy.deepcopy(src)
            c["freqai"]["model_training_parameters"]["seed"] = seed
            name = f"zs{seed}_{cfg}"
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZS\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            made.append((name, cfg, seed))
        if solo:
            # вторая голова соло-конфига — на СВОЁМ наборе (у источника стоит набор первой головы);
            # горизонт второй головы: `head_bars[<голова>]`, иначе общий `label_bars`
            heads = src["freqai"]["macross_heads"]
            h2 = int((src["macross"].get("head_bars") or {}).get(heads[1], 0)) or int(src["macross"]["label_bars"])
            if slf.get(h2) is None:
                print(f"  ⚠️ {cfg}: нет набора под метку sl_first H{h2} — вариант «свой набор» пропущен")
                continue
            for seed in [42] + list(a.seeds):
                c = copy.deepcopy(src)
                c["freqai"]["macross_head_cols"][f"&-{heads[1]}"] = slf[h2]
                c["freqai"]["model_training_parameters"]["seed"] = seed
                name = f"zs{seed}_{cfg}_f"
                c["freqai"]["identifier"] = name
                c["bot_name"] = f"MACross-2H-{name}"
                if a.write:
                    (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
                queue.append(f"ZS\tm2h/{name}\t-\tXGBoostMultiMACross\n")
                made.append((name, f"{cfg} (2-я голова ← {SLF_BY_H[h2]})", seed))
    if a.write:
        (OUT / "run_queue_zseed.tsv").write_text("".join(queue))
    print(f"конфигов: {len(queue)} × 5 лет = {len(queue) * 5} прогонов; сиды {a.seeds}; база отбора — топ-{a.top}")
    for n, src, s in made:
        print(f"  {n:38s} ← {src} · сид {s}")


if __name__ == "__main__":
    main()
