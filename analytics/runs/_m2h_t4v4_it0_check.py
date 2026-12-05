#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §15.1 — проверка Итерации 0 v4 (хост VPS-2, только stdlib):
  1) регрессия: копия движка `_lev` без ключа плеча (`t4v4i0L3_<конфиг>`) против zip v1 `<конфиг>_2024.zip` — посделочно (вход, выход, сторона, profit_abs до 1e-6, причина выхода);
  2) плечо 5 (`t4v4i0L5_<конфиг>`): у каждой сделки leverage = 5, позиция = маржа × 5 (amount × open_rate / stake_amount), маржа базы 100 → позиция 500;
     у L3 — позиция = маржа × 3;
  3) первая ML-дата — строка «Backtesting with data from» логов L3 / L5 против ML_START_MS OP (2023-12-18 14:00 UTC, `_m2h_t4_gate_decomp.py`).
Запуск: python3 analytics/runs/_m2h_t4v4_it0_check.py
"""
from __future__ import annotations

import glob
import json
import re
import zipfile
from pathlib import Path

B = Path("/root/freqtrade-ai")
Z = B / "backtest_results/m2h/m2h"
CFGS = {"t4p1_op_e10_40_s3t6_h48": "base", "t4p4c_op_tp24_c25_em60_C1": "ml"}


def trades(z: Path) -> list[dict]:
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [t for s in d["strategy"].values() for t in s["trades"]]


def key(t: dict) -> tuple:
    return (t["open_timestamp"], t["close_timestamp"], t["is_short"], round(float(t["profit_abs"]), 6), t["exit_reason"])


def main() -> None:
    for cfg, cls in CFGS.items():
        v1, l3, l5 = trades(Z / f"{cfg}_2024.zip"), trades(Z / f"t4v4i0L3_{cfg}_2024.zip"), trades(Z / f"t4v4i0L5_{cfg}_2024.zip")
        a, b = [key(t) for t in v1], [key(t) for t in l3]
        same = a == b
        diff = len(set(a) ^ set(b))
        s1, s3, s5 = (sum(float(t["profit_abs"]) for t in x) for x in (v1, l3, l5))
        print(f"РЕГРЕССИЯ {cfg} 2024: v1 {len(v1)} сделок Σ {s1:+.2f} | L3 {len(l3)} Σ {s3:+.2f} → посделочно {'СОВПАДАЕТ' if same else f'НЕ совпадает (различий {diff})'}")
        for name, x, lev in (("L3", l3, 3.0), ("L5", l5, 5.0)):
            levs = sorted({float(t.get("leverage") or 0) for t in x})
            ratio = [float(t["amount"]) * float(t["open_rate"]) / float(t["stake_amount"]) for t in x if float(t["stake_amount"]) > 0]
            stakes = sorted({round(float(t["stake_amount"]), 2) for t in x})
            bad = sum(1 for r in ratio if abs(r - lev) > 0.02 * lev)
            pos100 = sorted({round(float(t["amount"]) * float(t["open_rate"]), 1) for t in x if abs(float(t["stake_amount"]) - 100) < 0.01})
            liq = sum(1 for t in x if "liquid" in str(t.get("exit_reason", "")).lower())
            print(f"  {name}: leverage {levs}; позиция/маржа ∈ [{min(ratio):.3f}, {max(ratio):.3f}] (отклонений > 2 %: {bad}); маржа (первая нога) {stakes[:8]}; "
                  f"позиция при марже 100: {pos100[:6]}; ликвидаций {liq}; Σ {sum(float(t['profit_abs']) for t in x):+.2f}")
        print(f"  Σ L5 / Σ L3 = {s5 / s3:.3f} (×{5 / 3:.3f} ожидается при 0 ликвидаций, без поправок на фандинг / комиссии / округление)" if s3 else "")
        if cls == "ml":
            for lv in ("L3", "L5"):
                for f in glob.glob(str(B / f"runs/t4v4_it0_ml/m2h/t4v4i0{lv}_{cfg}_2024.txt")):
                    txt = Path(f).read_text(errors="ignore")
                    m = re.search(r"Backtesting with data from (\S+ \S+)", txt)
                    print(f"  {lv}: «Backtesting with data from» {m.group(1) if m else 'нет строки'} (ожидается 2023-12-18 14:00); обучений {txt.count('Starting training')}; "
                          f"trade_from {'да' if 'trade_from=2024-01-01' in txt else 'НЕТ'}")


if __name__ == "__main__":
    main()
