#!/usr/bin/env python3
"""
§29.10 (18.09.2026, задача пользователя): ZEC 2h — блок D, «схема Ишимоку» для MACross (батч `zd`).

Схема: ДВЕ головы с РАЗНЫМИ горизонтами и ДВА независимых порога —
  голова 1 — исход тройного барьера на длинном горизонте (H = 24 бара): `tp` (тейк раньше стопа, 0/1) либо `r` (исход в R);
  голова 2 — MAE на коротком горизонте (H = 6 / 12 баров; стоп чаще всего выбивает в первые часы после входа);
  гейт `and_up`: вход по кресту, если голова 1 ВЫШЕ своей квантили И −MAE ВЫШЕ своей (= «мета > порога И MAE < порога»).
Движок: `macross.head_bars` (свой горизонт головы), голова `r`, гейт `and_up` — правка 18.09.2026, дефолты бит-в-бит.
У КАЖДОЙ метки свой набор признаков (правило #47): `zec7_e520_tpf_h24` (новый), `zec6_e520_r_h24`,
`zec4_e520_mae_h{6,12}`, `zec3_e520_slf` (H=24).

Сетка (`c<NN>` = доля ОТСЕКАЕМЫХ этой головой крестов):
  D-tp  `zd_tp24c{c1}_m{Hm}c{cm}`  and_up [tp H24, mae Hm]: c1 ∈ 25/50 × Hm ∈ 6/12 × cm ∈ 25/40/50   (12)
  D-r   `zd_r24c{c1}_m{Hm}c{cm}`   and_up [r  H24, mae Hm]: то же                                     (12)
  D-sl  `zd_s24c25_m{Hm}c{cm}`     and2   [mae Hm, sl H24]: «MAE выше своей квантили И P(стоп) ниже своей», cm ∈ 25/40 (4)
  соло  `zd_tp24_c{c}`, `zd_r24_c{c}` — новые головы по одной (score λ=0), c ∈ 25/50 — контроль «две головы против соло» (4)
  Соло MAE и соло sl — в батче zvt (`zvt_mae{6,12}_c*`, `zvt_sl24_c*`), база без ML — `z1_zec_e520_s3_h36_zvt`.

Режимы (docker): --mode fl — FL-конфиг нового набора + список; --mode ml — ML-конфиги + очередь `run_queue_zd.tsv`.
"""
from __future__ import annotations

import argparse
import copy
import json

import yaml

from _m2h_zvt_gen import BASE_ML, CDIR, CROSS, FL_DIR, ROOT, SL, TP, latest_set, ml_cfg

OUT = ROOT / "analytics/runs/m2h/zd"
H1 = 24
MAE_H = (6, 12)


def mode_fl(write: bool) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    tpl = yaml.safe_load((FL_DIR / "zec3_e520_slf.yaml").read_text())
    c = copy.deepcopy(tpl)
    c["name"] = "zec7_e520_tpf_h24"
    c["target"] = {"module": "ma_cross_outcome",
                   "params": {"horizon": H1, "sl_mult": SL, "tp_mult": TP, "cost_frac": 0.0012, "mode": "tp_first", **CROSS}}
    if write:
        (FL_DIR / "zec7_e520_tpf_h24.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        (OUT / "zd_fl_list.tsv").write_text("ZEC\tfeature_lab/configs/zec7_e520_tpf_h24.yaml\t5/20/ema\n")
    print("FL-конфигов zd: 1 — zec7_e520_tpf_h24")


def mode_ml(write: bool) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    base = json.loads((CDIR / f"{BASE_ML}.json").read_text())
    mae = {h: latest_set(f"zec4_e520_mae_h{h}") for h in MAE_H}
    sets1 = {"tp": latest_set("zec7_e520_tpf_h24"), "r": latest_set("zec6_e520_r_h24")}
    slf24 = latest_set("zec3_e520_slf")
    plan: list[tuple] = []
    miss: list[str] = []

    def add(name, gate, q, heads, cols, q2=None, lam=None, head_bars=None):
        if any(v is None for v in cols.values()):
            miss.append(name); return
        plan.append((name, gate, q, heads, cols, q2, lam, head_bars))

    for h1 in ("tp", "r"):
        # соло новой головы: score λ=0 — вход, если предсказание головы выше квантили `cut`
        for cut in (25, 50):
            add(f"zd_{h1}24_c{cut}", "score", cut / 100, [h1, "sl"], {f"&-{h1}": sets1[h1], "&-sl": sets1[h1]}, lam=0.0)
        # схема Ишимоку: голова тройного барьера H24 И MAE на коротком горизонте, два порога
        for c1 in (25, 50):
            for hm in MAE_H:
                for cm in (25, 40, 50):
                    add(f"zd_{h1}24c{c1}_m{hm}c{cm}", "and_up", c1 / 100, [h1, "mae"],
                        {f"&-{h1}": sets1[h1], "&-mae": mae[hm]}, q2=cm / 100, head_bars={"mae": hm})
    # MAE короткий + прежняя стоп-голова H24 (and2: mae выше своей квантили И P(стоп) ниже своей — без инверсии #48)
    for hm in MAE_H:
        for cm in (25, 40):
            add(f"zd_s24c25_m{hm}c{cm}", "and2", cm / 100, ["mae", "sl"],
                {"&-mae": mae[hm], "&-sl": slf24}, q2=0.75, head_bars={"mae": hm})

    queue = []
    for name, gate, q, heads, cols, q2, lam, hb in plan:
        if write:
            cfg = ml_cfg(base, name, gate, q, heads, cols, H1, q2, lam, hb)
            (CDIR / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
        queue.append(f"ZD\tm2h/{name}\t-\tXGBoostMultiMACross\n")
    if write:
        (OUT / "run_queue_zd.tsv").write_text("".join(queue))
    print(f"zd (блок D, схема Ишимоку): {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов")
    print(f"без набора (нужен отбор): {len(miss)} — {miss or 'нет'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["fl", "ml"], required=True)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    (mode_fl if a.mode == "fl" else mode_ml)(a.write)


if __name__ == "__main__":
    main()
