"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.1 п. 1): сводный дамп предсказаний для стенда и freqtrade — головы из нескольких дампов одной
модели в одном каталоге `pred/<out>/<пара>.feather` (date, do_predict, &-<голова>, ref_*). Порядок источников = порядок стенда (`--pred-dir` через запятую): ref_* берутся
из первого дампа, где они есть. Проверки: do_predict всех источников равны на общей сетке дат (как `grid_stand.load_preds`), общие ref_* равны.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_dump.py --out m2_top15 \
        --src m1_A_mae_s42:mae_13,maes_13 m1_A_hold_s42:hold_13,holds_13 m1_A_eo_s42:ext_12 m1_E7_ext_s42:ext_3
Выход: pred/<out>/<пара>.feather, pred/<out>/_meta.json (источники, проверки).
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

PRED = "/home/dev/trade/analytics/runs/grid_range/pred"


def _read(path: str) -> pd.DataFrame:
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.drop_duplicates("date").set_index("date").sort_index()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--src", nargs="+", required=True, help="<дамп>:<голова>,<голова>…")
    a = ap.parse_args()
    srcs: List[Tuple[str, List[str]]] = [(s.split(":")[0], s.split(":")[1].split(",")) for s in a.src]
    pairs = sorted(f[:-len(".feather")] for f in os.listdir(os.path.join(PRED, srcs[0][0])) if f.endswith(".feather"))
    out_dir = os.path.join(PRED, a.out)
    os.makedirs(out_dir, exist_ok=True)
    dp_bad: List[str] = []
    ref_diff: Dict[str, List[float]] = {}
    for p in pairs:
        parts = [(d, heads, _read(os.path.join(PRED, d, f"{p}.feather"))) for d, heads in srcs]
        idx = parts[0][2].index
        for _, _, df in parts[1:]:
            idx = idx.union(df.index)
        dp0 = parts[0][2]["do_predict"].reindex(idx).fillna(0.0).values
        out = pd.DataFrame(index=idx)
        out["do_predict"] = dp0
        for d, heads, df in parts:
            if not np.array_equal(dp0, df["do_predict"].reindex(idx).fillna(0.0).values):
                dp_bad.append(f"{p}:{d}")
            for h in heads:
                out[f"&-{h}"] = df[f"&-{h}"].reindex(idx).values
        for d, _, df in parts:
            for c in [c for c in df.columns if c.startswith("ref_")]:
                v = df[c].reindex(idx).values.astype(float)
                if c not in out.columns:
                    out[c] = v
                    continue
                u = out[c].values.astype(float)
                m = np.isfinite(u) & np.isfinite(v)
                r = ref_diff.setdefault(c, [0.0, 0])
                r[0] = max(r[0], float(np.max(np.abs(u[m] - v[m]))) if m.any() else 0.0)
                r[1] += int((np.isfinite(u) != np.isfinite(v)).sum())
        out.index.name = "date"
        out.reset_index().to_feather(os.path.join(out_dir, f"{p}.feather"))
    meta = {"id": a.out, "src": a.src, "pairs": len(pairs), "do_predict_mismatch": dp_bad,
            "ref_common_maxdiff_nanmismatch": ref_diff}
    json.dump(meta, open(os.path.join(out_dir, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(meta, ensure_ascii=False))
    print("DUMP_OK" if not dp_bad and all(v[0] == 0.0 and v[1] == 0 for v in ref_diff.values()) else "DUMP_CHECK_FAIL")


if __name__ == "__main__":
    main()
