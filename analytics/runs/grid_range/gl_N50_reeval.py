"""
Grid-Range M, итерация 8 (решение пользователя 14.10: условие «ML-вариант оставляет ≥ 50 % сделок носителя» снято):
переоценка всех выжимок стенда `out/m1_*/digest.csv` — «против носителя» без N (3 из 4 метрик не хуже, ни одна хуже > 10 %),
список строк, у которых единственным ✗ была доля сделок (гейт M ✓, прежнее vs_pass ✗, новое ✓).

    bash runs/run_py.sh analytics/runs/grid_range/gl_N50_reeval.py
Выход: out/m1_N50_reeval.md, out/m1_N50_reeval.csv
"""
from __future__ import annotations

import glob
import os

import numpy as np
import pandas as pd

OUT_DIR = os.environ.get("GL_OUT", "/home/dev/trade/analytics/runs/grid_range/out")
YRS = [2022, 2023, 2024, 2025]


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def main() -> None:
    rows, per_tag = [], []
    for p in sorted(glob.glob(os.path.join(OUT_DIR, "m1_*", "digest.csv"))):
        tag = os.path.basename(os.path.dirname(p))
        d = pd.read_csv(p)
        if "vs_ok" not in d.columns:
            continue
        old = d["vs_pass"].astype(str) == "True"
        if "vs_pass_n50" in d.columns:                      # выжимка уже по новому правилу: прежнее — vs_pass_n50
            old = d["vs_pass_n50"].astype(str) == "True"
        new = (d["vs_ok"] >= 3) & (d["vs_worst"] >= -0.10)
        m = d["gateM"].astype(str) == "True"
        gain = m & new & ~old & ~d["ml"].isin(["none", "base_dp"])
        per_tag.append({"прогон": tag, "узлов": len(d), "M + носитель (N ≥ 50 %)": int((m & old).sum()), "M + носитель (без N)": int((m & new).sum()),
                        "прибавилось": int(gain.sum())})
        for _, r in d[gain].iterrows():
            rows.append({"прогон": tag, "носитель": r["carrier"], "гейт": r["ml"], "PF 2022 / 23 / 24 / 25": " / ".join(f"{r[f'PF{y}']:.2f}" for y in YRS),
                         "мин": r["PFmin"], "USDT/год": f"{r['usd_yr']:+.0f}", "DD": int(r["DD"]), "доход %/год": r["roc"], "доля": r["N_share"],
                         "метрик не хуже": int(r["vs_ok"]), "худшая": f"{r['vs_worst']:+.1%}", "2026": f"{r['S2026']:+.0f}"})
    out = ["## Переоценка «против носителя» без условия N ≥ 50 % (решение пользователя 14.10)\n", md(pd.DataFrame(per_tag)),
           "\n## Строки, где единственным ✗ была доля сделок (гейт M ✓; ML-узлы)\n", md(pd.DataFrame(rows)) if rows else "нет"]
    pd.DataFrame(rows).to_csv(os.path.join(OUT_DIR, "m1_N50_reeval.csv"), index=False)
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_N50_reeval.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
