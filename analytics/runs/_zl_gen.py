#!/usr/bin/env python3
"""ZEC 2h × плечо 3 / 5 / 10 × каденция ML 7 / 30 (запрос пользователя 21.10.2026). Только VPS-2.

Конфиги `configs/pairs/m2h/zl_<вариант>[_c<каденция>]_L<плечо>.json`; кошелёк 10 000 (не ограничивает входы при плече 10);
identifier ML = `zl_<вариант>_c<каденция>` ОДИН на все плечи → предсказания walk-forward считаются на L3 и переиспользуются на L5 / L10
(входы одинаковые, разница — только плечо). Очереди: run_queue_zl_L3.tsv (сначала), run_queue_zl_L510.tsv.
ЗАПУСК: python3 _zl_gen.py
"""
import copy, json
from pathlib import Path

C = Path("/root/freqtrade-ai/configs/pairs/m2h")
Q = Path("/root/freqtrade-ai")


def load(n: str) -> dict:
    return json.loads((C / f"{n}.json").read_text())


base = {}
b0 = load("z10_base_tr25"); b0["macross"].pop("runner_mode"); b0["macross"].pop("runner_trail_atr")
base["n0_base"] = b0                                              # голая база e5/20 3/6 барьер 36
b3 = copy.deepcopy(b0); b3["macross"]["max_bars"] = 72; base["n3_hb72"] = b3
base["n1_intra"] = load("z10_base_i35m20")
base["n2_tr25"] = load("z10_base_tr25")
base["n4_zbl_k5"] = load("zbl_k5")
base["n5_zbl_k4"] = load("zbl_k4")
ml = {f"m_{v}": load(f"zcb_{v}") for v in ("B_k1", "B_k4", "A_k4", "A_k1", "A_k2", "A_k5", "B_k2", "B_k5")}

q3, q510 = [], []
for name, c0 in base.items():
    for lev in (3, 5, 10):
        c = copy.deepcopy(c0); c["macross"]["leverage"] = lev; c["dry_run_wallet"] = 10000
        n = f"zl_{name}_L{lev}"; c["bot_name"] = n
        (C / f"{n}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
        (q3 if lev == 3 else q510).append(f"ZL\tm2h/{n}\t-\tbase")
for name, c0 in ml.items():
    for cad in (7, 30):
        for lev in (3, 5, 10):
            c = copy.deepcopy(c0); c["macross"]["leverage"] = lev; c["dry_run_wallet"] = 10000
            c["freqai"]["identifier"] = f"zl_{name}_c{cad}"
            c["freqai"]["backtest_period_days"] = cad; c["freqai"]["live_retrain_hours"] = cad * 24
            n = f"zl_{name}_c{cad}_L{lev}"; c["bot_name"] = n
            (C / f"{n}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
            (q3 if lev == 3 else q510).append(f"ZL\tm2h/{n}\t-\tXGBoostMultiMACross")
(Q / "run_queue_zl_L3.tsv").write_text("\n".join(q3) + "\n")
(Q / "run_queue_zl_L510.tsv").write_text("\n".join(q510) + "\n")
print(f"L3: {len(q3)} конфигов, L5/L10: {len(q510)} конфигов")
