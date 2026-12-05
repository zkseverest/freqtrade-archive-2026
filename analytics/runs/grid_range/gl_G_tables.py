"""
Grid-Range M, блок Г — сводные таблицы устойчивости (бриф §5 Г, §6, §8):
  1) сиды 42 / 44 / 46 → медиана по годам IS (PF), Σ IS, DD, 2026 (`out/m1_G_s<сид>/digest.csv`), гейт M по медиане сидов, размах Σ;
  2) две фазы свечей: фаза 0 (сид 42, `m1_G_s42`) против фазы 1 (`m1_G_p1`; свечи 2h из 1h со сдвигом 1 ч) — PF по годам, правило «PF ≥ 1.2 ∀ год в обеих фазах»;
  3) плато по абсолютному порогу h (`m1_G_h`): мин. PF · USDT/год · доля по H × h;
  4) плацебо сочетаний (`m1_P2`, `m1_P3` placebo_ml.csv) — перцентиль Σ по годам и IS;
  5) персистентность ранга строк блока А (`m1_A1_<носитель>`): Спирмен PF (среднее 2022–23) против PF (среднее 2024–25) по ML-узлам носителя.

    bash runs/run_py.sh analytics/runs/grid_range/gl_G_tables.py
Выход: out/m1_G_tables.md
"""
from __future__ import annotations

import json
import os
from typing import List

import numpy as np
import pandas as pd

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
TAGS_DIR = "/home/dev/trade/analytics/runs/grid_range"
YRS = [2022, 2023, 2024, 2025]


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def load(tag: str) -> pd.DataFrame:
    p = os.path.join(OUT_DIR, tag, "digest.csv")
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()


def main() -> None:
    out: List[str] = []
    # 1) сиды
    seeds = {s: load(f"m1_G_s{s}") for s in (42, 44, 46)}
    if all(not d.empty for d in seeds.values()):
        rows = []
        key = ["carrier", "ml"]
        base = seeds[42][key]
        for _, k in base.iterrows():
            vals = {s: d[(d["carrier"] == k["carrier"]) & (d["ml"] == k["ml"])].iloc[0] for s, d in seeds.items()}
            pfs = {y: float(np.median([vals[s][f"PF{y}"] for s in vals])) for y in YRS}
            pf_arr = np.array(list(pfs.values()))
            sums = [float(vals[s]["S_IS"]) for s in vals]
            gate = bool((pf_arr >= 1.2).all() and (pf_arr >= 1.5).sum() >= 3)
            rows.append({"носитель": k["carrier"], "гейт": k["ml"], **{f"PF{y} мед": round(pfs[y], 2) for y in YRS},
                         "мин мед": round(float(pf_arr.min()), 2), "Σ IS мед": round(float(np.median(sums)), 0),
                         "Σ IS min–max": f"{min(sums):+.0f} … {max(sums):+.0f}", "DD мед": round(float(np.median([vals[s]['DD'] for s in vals])), 0),
                         "2026 мед": round(float(np.median([vals[s]['S2026'] for s in vals])), 0),
                         "доля мед": round(float(np.median([vals[s]['N_share'] for s in vals])), 2),
                         "гейт M (медиана)": gate,
                         "против носителя (сидов из 3)": int(sum(str(vals[s]["vs_pass"]) == "True" for s in vals))})
        out.append("## 1. Сиды 42 / 44 / 46 — медианы (гейт M — по медиане PF каждого года IS; размах Σ — min … max по сидам)\n")
        out.append(md(pd.DataFrame(rows)))
    # 2) две фазы
    p0, p1 = seeds.get(42, pd.DataFrame()), load("m1_G_p1")
    if not p1.empty:
        rows = []
        for _, r in p1.iterrows():
            r0 = p0[(p0["carrier"] == r["carrier"]) & (p0["ml"] == r["ml"])] if not p0.empty else pd.DataFrame()
            if r0.empty:
                a1 = load(f"m1_A1_{r['carrier']}")
                for extra in (a1, load(f"m1_A2_{r['carrier']}"), load("m1_V8")):
                    if not extra.empty:
                        r0 = extra[(extra["carrier"] == r["carrier"]) & (extra["ml"] == r["ml"])]
                        if not r0.empty:
                            break
            f0 = " / ".join(f"{r0.iloc[0][f'PF{y}']:.2f}" for y in YRS) if not r0.empty else ""
            f1 = " / ".join(f"{r[f'PF{y}']:.2f}" for y in YRS)
            ok0 = bool(not r0.empty and all(r0.iloc[0][f"PF{y}"] >= 1.2 for y in YRS))
            ok1 = bool(all(r[f"PF{y}"] >= 1.2 for y in YRS))
            rows.append({"носитель": r["carrier"], "гейт": r["ml"], "PF фаза 0": f0, "PF фаза 1": f1, "мин ф1": r["PFmin"],
                         "USDT/год ф0": (r0.iloc[0]["usd_yr"] if not r0.empty else np.nan), "USDT/год ф1": r["usd_yr"], "DD ф1": r["DD"],
                         "2026 ф1": r["S2026"], "доля ф1": r["N_share"], "PF ≥ 1.2 ∀ год в обеих": ok0 and ok1})
        out.append("\n## 2. Две фазы свечей (фаза 1 — бары 2h со сдвигом 1 ч; модель обучена заново на сдвинутых свечах, наборы признаков те же)\n")
        out.append(md(pd.DataFrame(rows)))
    # 3) плато по h
    h = load("m1_G_h")
    if not h.empty:
        rows = []
        for c in h["carrier"].unique():
            dc = h[h["carrier"] == c].set_index("ml")
            for H, hs in ((8, (0.75, 1.0, 1.25)), (13, (1.25, 1.5, 1.75, 2.0)), (24, (1.25, 1.5, 1.75, 2.0))):
                r = {"носитель": c, "H": H}
                for x in hs:
                    k = f"abs:mae_{H}:{x}"
                    if k in dc.index:
                        q = dc.loc[k]
                        r[f"h {x}"] = (f"{q['PFmin']:.2f} · {q['usd_yr']:+.0f} · {q['N_share']:.2f}"
                                       + (" ✓" if str(q["gateM"]) == "True" and str(q["vs_pass"]) == "True" else (" M" if str(q["gateM"]) == "True" else "")))
                rows.append(r)
        out.append("\n## 3. Плато по абсолютному порогу h (мин. PF · USDT/год · доля; ✓ — оба правила, M — гейт M)\n")
        out.append(md(pd.DataFrame(rows)))
    # 4) плацебо сочетаний
    for tag in ("m1_P2", "m1_P3"):
        p = os.path.join(OUT_DIR, tag, "placebo_ml.csv")
        tg = os.path.join(TAGS_DIR, f"nodes_{tag}_tags.json")
        if os.path.exists(p) and os.path.exists(tg):
            pl = pd.read_csv(p)
            tags = json.load(open(tg))
            rows = []
            for k in sorted(pl["node"].unique()):
                q = pl[pl["node"] == k].set_index("period")
                r = {"узел": tags[int(k)]}
                for y in [str(x) for x in YRS] + ["IS"]:
                    if y in q.index.astype(str):
                        qq = q.loc[q.index.astype(str) == y].iloc[0]
                        r[y] = f"{qq['sum_rank']:.3f}"
                yrs_ok = sum(1 for y in YRS if str(y) in r and float(r[str(y)]) > 0.95)
                r["> p95 лет"] = yrs_ok
                r["итог"] = "✓" if yrs_ok >= 3 and float(r.get("IS", 0)) > 0.95 else "✗"
                rows.append(r)
            out.append(f"\n## 4. Плацебо ml {tag} (перцентиль реального Σ среди 1000 случайных вето той же доли)\n")
            out.append(md(pd.DataFrame(rows)))
    # 5) персистентность ранга строк
    from scipy.stats import spearmanr
    rows = []
    for c in ("g", "k1", "k3", "gw", "gn", "k6"):
        d = load(f"m1_A1_{c}")
        if d.empty:
            continue
        d = d[~d["family"].isin(["none", "base_dp"])].replace([np.inf, -np.inf], np.nan)
        a = d[["PF2022", "PF2023"]].mean(axis=1)
        b = d[["PF2024", "PF2025"]].mean(axis=1)
        ok = a.notna() & b.notna()
        rho = spearmanr(a[ok], b[ok]).correlation if ok.sum() > 5 else np.nan
        ml = d["family"] != "правило"
        rho_ml = spearmanr(a[ok & ml], b[ok & ml]).correlation if (ok & ml).sum() > 5 else np.nan
        rows.append({"носитель": c, "узлов": int(ok.sum()), "Спирмен PF 22–23 → 24–25 (все)": round(float(rho), 2),
                     "только ML": round(float(rho_ml), 2)})
    out.append("\n## 5. Персистентность ранга строк блока А (Спирмен среднего PF 2022–23 и 2024–25 по узлам носителя)\n")
    out.append(md(pd.DataFrame(rows)))
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_G_tables.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
