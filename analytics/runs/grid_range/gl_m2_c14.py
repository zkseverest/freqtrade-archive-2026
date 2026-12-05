"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.4): каденция переобучения 14 дней против 30.

    ctrl  --dump m2_c14_s42        контроль: первые 14 дней предсказаний (то же окно обучения) = дампы каденции 30 (m1_A_mae / hold / eo, m1_E7) → CTRL_OK / CTRL_FAIL;
                                   do_predict дампа = do_predict сводного дампа m2_top15 (популяции сравнимы)
    table --c14 m2_c14 --c30 m2_s  ML-узлы № 6–15: PF по годам, Σ IS, мин. PF, maxDD, 2026 — 14 против 30; размах сидов 42 / 44 / 46 каденции 30 (m2_s + m1_G_s44 / s46,
                                   m1_E7_S44 / S46 по (носитель, гейт); нет — медиана семьи голов); «улучшение» = ΔΣ IS > 0, Δ мин. PF ≥ 0, ΔΣ > размаха
Запуск: bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_c14.py <режим> …
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_digest import node_row  # noqa: E402
from gl_m2_nodes import C14_NODES, _top  # noqa: E402

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
PRED = "/home/dev/trade/analytics/runs/grid_range/pred"
SRC30 = {"mae_13": "m1_A_mae_s42", "maes_13": "m1_A_mae_s42", "hold_13": "m1_A_hold_s42", "holds_13": "m1_A_hold_s42",
         "ext_12": "m1_A_eo_s42", "ext_3": "m1_E7_ext_s42"}
SEED_RUNS = ["m1_G_s44", "m1_G_s46", "m1_E7_S44", "m1_E7_S46"]


def _read(path: str) -> pd.DataFrame:
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.drop_duplicates("date").set_index("date").sort_index()


def mode_ctrl(a: argparse.Namespace) -> None:
    t0, t1 = pd.Timestamp("2021-07-01", tz="UTC"), pd.Timestamp("2021-07-15", tz="UTC")
    d14 = os.path.join(PRED, a.dump)
    pairs = sorted(f[:-8] for f in os.listdir(d14) if f.endswith(".feather"))
    worst: Dict[str, float] = {}
    nfin: Dict[str, int] = {}
    dp_bad = []
    for p in pairs:
        x = _read(os.path.join(d14, f"{p}.feather"))
        top = _read(os.path.join(PRED, "m2_top15", f"{p}.feather"))
        u = x.index.union(top.index)
        if not np.array_equal(x["do_predict"].reindex(u).fillna(0).values, top["do_predict"].reindex(u).fillna(0).values):
            dp_bad.append(p)
        for h, src in SRC30.items():
            y = _read(os.path.join(PRED, src, f"{p}.feather"))
            m = (x.index >= t0) & (x.index < t1)
            v14 = x.loc[m, f"&-{h}"].astype(float)
            v30 = y[f"&-{h}"].reindex(v14.index).astype(float)
            ok = np.isfinite(v14.values) & np.isfinite(v30.values)
            diff = float(np.max(np.abs(v14.values[ok] - v30.values[ok]))) if ok.any() else 0.0
            worst[h] = max(worst.get(h, 0.0), diff)
            nfin[h] = nfin.get(h, 0) + int(ok.sum())
    print(json.dumps({"window": "2021-07-01 … 07-14", "max_abs_diff": worst, "n_compared": nfin, "do_predict_mismatch_vs_m2_top15": dp_bad},
                     ensure_ascii=False))
    print("CTRL_OK" if all(v <= 1e-6 for v in worst.values()) and all(n > 0 for n in nfin.values()) else "CTRL_FAIL")


def _seed_rows() -> Dict[str, List[Dict]]:
    """(носитель|гейт) → строки digest прогонов сидов 44 / 46 каденции 30."""
    out: Dict[str, List[Dict]] = {}
    for run in SEED_RUNS:
        p = os.path.join(OUT_DIR, run, "digest.csv")
        if not os.path.exists(p):
            continue
        for _, r in pd.read_csv(p).iterrows():
            out.setdefault(f"{r['carrier']}|{r['ml']}", []).append({"run": run, "S_IS": float(r["S_IS"]), "PFmin": float(r["PFmin"])})
    return out


def mode_table(a: argparse.Namespace) -> None:
    t14 = pd.read_feather(os.path.join(OUT_DIR, a.c14, "trades.feather"))
    t30 = pd.read_feather(os.path.join(OUT_DIR, a.c30, "trades.feather"))
    seeds = _seed_rows()
    rows = []
    for k, num in enumerate(C14_NODES):
        _, car, ml, words = _top(num)
        r30 = node_row(t30[t30["node"] == num - 1])
        r14 = node_row(t14[t14["node"] == k])
        tag = f"{car}|{ml}"
        sr = seeds.get(tag, [])
        spread_s = spread_pf = float("nan")
        if len(sr) >= 2:
            ss = [r30["S_IS"]] + [x["S_IS"] for x in sr]
            pp = [r30["PFmin"]] + [x["PFmin"] for x in sr]
            spread_s, spread_pf = max(ss) - min(ss), max(pp) - min(pp)
        rows.append({"num": num, "words": words, "tag": tag, "fam": "ext" if "ext_" in ml else "mae", "r30": r30, "r14": r14,
                     "spread_S": spread_s, "spread_PF": spread_pf, "seeds_found": len(sr)})
    for fam in ("mae", "ext"):
        med = np.nanmedian([x["spread_S"] for x in rows if x["fam"] == fam] or [np.nan])
        medp = np.nanmedian([x["spread_PF"] for x in rows if x["fam"] == fam] or [np.nan])
        for x in rows:
            if x["fam"] == fam and not np.isfinite(x["spread_S"]):
                x["spread_S"], x["spread_PF"], x["spread_src"] = med, medp, "медиана семьи"
    L = [f"# Grid-Range m2 §9.4 — каденция переобучения 14 против 30 дней (стенд {a.c14} против {a.c30}, сид 42, slip 0.02 %)", "",
         "| № | узел | каденция | PF 22 / 23 / 24 / 25 | мин | Σ IS | N/год | maxDD | 2026 | M | ΔΣ / Δ мин. PF | размах сидов (Σ / мин. PF) | улучшение |",
         "|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|"]
    out = []
    for x in rows:
        r30, r14 = x["r30"], x["r14"]
        dS, dP = r14["S_IS"] - r30["S_IS"], r14["PFmin"] - r30["PFmin"]
        imp = bool(dS > 0 and dP >= 0 and np.isfinite(x["spread_S"]) and dS > x["spread_S"])
        for lab, r in (("30", r30), ("14", r14)):
            L.append(f"| {x['num']} | {x['words'] if lab == '30' else ''} | {lab} | {r['PF2022']:.2f} / {r['PF2023']:.2f} / {r['PF2024']:.2f} / {r['PF2025']:.2f} | "
                     f"{r['PFmin']:.2f} | {r['S_IS']:+.0f} | {r['N_yr']:.0f} | {r['DD']:.0f} | {r['S2026']:+.0f} | {'✓' if r['gateM'] else '✗'} | "
                     + (f"{dS:+.0f} / {dP:+.2f} | {x['spread_S']:.0f} / {x['spread_PF']:.2f}{' (' + x.get('spread_src', 'сиды') + ')' if lab == '14' else ''} | "
                        f"{'✓' if imp else '✗'} |" if lab == "14" else " |  |  |"))
        out.append({"num": x["num"], "tag": x["tag"], "S30": r30["S_IS"], "S14": r14["S_IS"], "PFmin30": r30["PFmin"], "PFmin14": r14["PFmin"],
                    "DD30": r30["DD"], "DD14": r14["DD"], "S2026_30": r30["S2026"], "S2026_14": r14["S2026"], "dS": dS, "dPFmin": dP,
                    "spread_S": x["spread_S"], "spread_PF": x["spread_PF"], "improve": imp})
    df = pd.DataFrame(out)
    os.makedirs(os.path.join(OUT_DIR, "m2"), exist_ok=True)
    df.to_csv(os.path.join(OUT_DIR, "m2", f"c14_table_{a.c14}.csv"), index=False)
    L.append("")
    L.append(f"Улучшение по правилу §9.4: {int(df['improve'].sum())} из {len(df)}; Σ IS выше у {int((df['dS'] > 0).sum())}, мин. PF не ниже у {int((df['dPFmin'] >= 0).sum())}, "
             f"maxDD не выше у {int((df['DD14'] <= df['DD30']).sum())}, 2026 выше у {int((df['S2026_14'] > df['S2026_30']).sum())}.")
    md = "\n".join(L)
    open(os.path.join(OUT_DIR, "m2", f"c14_table_{a.c14}.md"), "w").write(md)
    print(md)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["ctrl", "table"])
    ap.add_argument("--dump", default="m2_c14_s42")
    ap.add_argument("--c14", default="m2_c14")
    ap.add_argument("--c30", default="m2_s")
    a = ap.parse_args()
    (mode_ctrl if a.mode == "ctrl" else mode_table)(a)


if __name__ == "__main__":
    main()
