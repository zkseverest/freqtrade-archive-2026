"""
Grid 1h, часть 7, цикл 2, e·20 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 3): что отрезает правило «положение в канале» — сделки опоры (стенд `ge_stand.py`,
GRID_P4_COLS=1, колонка g_pos сигнального бара), попадающие под запрет при пороге t: лонг при g_pos > 1 − t, шорт при g_pos < t (NaN g_pos — под запретом, как у правила).
По опоре × порогу × стороне × году (2022–2025, 2026 отдельно): N всего / под запретом (доля), Σ и PF запрещённых и оставшихся. Без цепочки (перецепление — в прогонах узлов).
    python analytics/runs/grid_range/ge_gpos_dec.py --runs e_20a:0=F1а-фин e_20b:0=GW8-фин --out out/e_20/decomp
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025, 2026]
THRS = [0.3, 0.5, 0.7]


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def banned_mask(t: pd.DataFrame, thr: float) -> np.ndarray:
    """Запрет правила: лонг при g_pos > 1 − thr, шорт при g_pos < thr; NaN — запрет."""
    gp = t["g_pos"].values.astype(float)
    side = t["side"].values
    ok = np.where(side == 1, gp <= 1.0 - thr, gp >= thr)
    return ~(ok & np.isfinite(gp))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="<тег>:<узел>=<подпись>")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows: List[Dict] = []
    L = ["# e·20 — что отрезает правило g_pos (сделки опоры по g_pos сигнального бара, без перецепления)", "",
         "Порог t: лонг запрещён при g_pos > 1 − t, шорт — при g_pos < t. Ячейка: N под запретом / N всего (доля) · Σ запрещённых · PF запрещённых · PF оставшихся.", ""]
    for spec in a.runs:
        src, lab = spec.split("=", 1)
        tag, node = src.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[t["node"] == int(node)].reset_index(drop=True)
        if "g_pos" not in t.columns:
            raise SystemExit(f"{tag}: нет колонки g_pos (GRID_P4_COLS=1, ge_stand цикл 2)")
        L += [f"## {lab} ({tag}:{node}), сделок {len(t)}, g_pos NaN {int(t['g_pos'].isna().sum())}", "",
              "| порог | сторона | " + " | ".join(str(y) for y in YEARS) + " | IS 2022–25 Σ запр. / ост. |", "|---|---|" + "---|" * len(YEARS) + "---|"]
        for thr in THRS:
            b = banned_mask(t, thr)
            for sd, sname in ((1, "лонг"), (-1, "шорт")):
                cells = []
                for y in YEARS:
                    m = (t["side"].values == sd) & (t["year"].values == y)
                    nb, nt = int((m & b).sum()), int(m.sum())
                    xb, xk = t["pnl"].values[m & b], t["pnl"].values[m & ~b]
                    cells.append(f"{nb} / {nt} ({nb / nt:.0%}) · {xb.sum():+.0f} · {pf(xb):.2f} · {pf(xk):.2f}" if nt else "—")
                    rows.append({"carrier": lab, "thr": thr, "side": sname, "year": y, "n_ban": nb, "n_all": nt, "sum_ban": float(xb.sum()),
                                 "pf_ban": pf(xb), "sum_keep": float(xk.sum()), "pf_keep": pf(xk)})
                mis = (t["side"].values == sd) & (t["year"].values <= 2025)
                cells.append(f"{t['pnl'].values[mis & b].sum():+.0f} / {t['pnl'].values[mis & ~b].sum():+.0f}")
                L.append(f"| {thr} | {sname} | " + " | ".join(cells) + " |")
        L.append("")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    open(os.path.join(BASE, a.out + ".md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
