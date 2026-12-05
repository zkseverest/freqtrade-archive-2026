#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 v2 §11.2 — блок M, шаг M4 «разложение MAE-гейтов v1» на OP.

Гейты `t4p3_op_mae{18,36}_c{25,40,60}` (голова `&-mae` H18 / H36, gate score λ 0 → вето c % крестов с наибольшим предсказанным MAE, порог по
100 прошлым крестам) против базы `t4p1_op_e10_40_s3t6_h48` по zip, окно ML 2024–2025 и 2026 (янв–авг, справочно).
Разложение по правилу п. 5 (`_m2h_t4_gate_decomp.py`): ключ — вход и сторона; оставлены / отвергнуты / слот / новые; «отбор %» — Σ базы по
оставленным против 1000 случайных k_оставл. из «оставлены + отвергнуты» (по году, сид 42).
Для групп (сделки базы — оставлены / отвергнуты / слот; сделки гейта — новые): N, Σ USDT, R ср, доли тейк / стоп / барьер, MFE и MAE
по исполнению (1h, до выхода, в ATR креста), истинный MAE на H гейта (формула метки), MFE 48, NATR входа (ATR / close креста), доля лонгов;
отвергнутые по кварталам (N · Σ). Выход: `<out>/m4_groups.csv`, `m4_quarters.csv` + печать markdown.

ЗАПУСК (VPS-2, docker): как M1, скрипт `_m2h_t4v2_m4.py`.
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4v2_m1 import BASE_CFG, IS_BASE, OUT, YEARS, Mkt, pf, rho, zip_frame  # noqa: E402

BASE = "t4p1_op_e10_40_s3t6_h48"
GATES: tuple[str, ...] = tuple(f"t4p3_op_mae{h}_c{c}" for h in (18, 36) for c in (25, 40, 60))
WINS: dict[str, tuple[int, ...]] = {"2024–25": (2024, 2025), "2026 (янв–авг)": (2026,)}


def groups(B: pd.DataFrame, G: pd.DataFrame) -> pd.DataFrame:
    """Метка группы для сделок базы (kept / veto / slot) и гейта (new); сделки гейта, совпавшие с базой, — kept_g (для паритета выхода)."""
    gk = {(o, d) for o, d in zip(G.o, G.d)}
    bk = {(o, d) for o, d in zip(B.o, B.d)}
    gi = list(zip(G.o, G.c))
    lab = []
    for o, d in zip(B.o, B.d):
        if (o, d) in gk:
            lab.append("kept")
        elif any(go < o < gc for go, gc in gi):
            lab.append("slot")
        else:
            lab.append("veto")
    B = B.assign(grp_g=lab, src="base")
    G = G.assign(grp_g=["kept_g" if (o, d) in bk else "new" for o, d in zip(G.o, G.d)], src="gate")
    return pd.concat([B, G], ignore_index=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="M4: разложение MAE-гейтов v1 (OP)")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--draws", type=int, default=1000)
    a = ap.parse_args()
    out = Path(a.out)
    mk = Mkt()
    years = (2024, 2025, 2026)
    B = zip_frame(mk, BASE, years)
    evs = mk.ev.astype(int)

    def gap_prev(t: int) -> int:
        """Баров 2h от предыдущего креста каркаса (короткий промежуток — «пила» после креста)."""
        i = int(np.searchsorted(evs, t))
        return int(t - evs[i - 1]) if i > 0 else -1
    rng = random.Random(42)
    rows, qrows = [], []
    for cfg in GATES:
        H = 18 if "mae18" in cfg else 36
        G = zip_frame(mk, cfg, years)
        for win, yrs in WINS.items():
            Bw, Gw = B[B.year.isin(yrs)], G[G.year.isin(yrs)]
            parts = [groups(Bw[Bw.year == y], Gw[Gw.year == y]) for y in yrs]
            X = pd.concat(parts, ignore_index=True)
            # отбор % по правилу п. 5 (по году): Σ базы по оставленным против случайных k_оставл. из «оставлены + отвергнуты»
            plc = np.zeros(a.draws)
            for P in parts:
                pool = P[(P.src == "base") & P.grp_g.isin(["kept", "veto"])].usdt.tolist()
                kk = int(((P.src == "base") & (P.grp_g == "kept")).sum())
                for i in range(a.draws):
                    plc[i] += sum(rng.sample(pool, kk))
            fact = float(X[(X.src == "base") & (X.grp_g == "kept")].usdt.sum())
            sel = 100.0 * float((plc < fact).mean())
            # паритет выхода у оставленных: |profit гейта − profit базы| > 0.01 (как `_m2h_t4_gate_decomp.py`)
            mm = X[X.grp_g == "kept_g"][["o", "d", "usdt"]].merge(
                X[(X.src == "base") & (X.grp_g == "kept")][["o", "d", "usdt"]], on=["o", "d"], suffixes=("_g", "_b"))
            mism = int(((mm.usdt_g - mm.usdt_b).abs() > 0.01).sum())
            for g in ("kept", "veto", "slot", "new"):
                s = X[X.grp_g == g]
                rows.append({"гейт": cfg.replace("t4p3_op_", ""), "окно": win, "группа": g, "N": len(s),
                             "Σ USDT": round(float(s.usdt.sum()), 0), "R ср": round(float(s.R.mean()), 2) if len(s) else np.nan,
                             "PF": round(pf(s.usdt.to_numpy()), 2) if len(s) else np.nan,
                             "тейк/стоп/барьер": "/".join(f"{(s.grp == k).mean():.2f}" for k in ("tp", "sl", "to")) if len(s) else "",
                             "MFE исп": round(float(s.mfe_x.mean()), 2) if len(s) else np.nan,
                             "MAE исп": round(float(s.mae_x.mean()), 2) if len(s) else np.nan,
                             f"MAE ист H": round(float(s[f"mae{H}"].mean()), 2) if len(s) else np.nan,
                             "MFE48 ист": round(float(s.mfe48.mean()), 2) if len(s) else np.nan,
                             "NATR %": round(100 * float(s.natr.mean()), 2) if len(s) else np.nan,
                             "лонг": round(float((s.d > 0).mean()), 2) if len(s) else np.nan,
                             "баров от пред. креста (мед.)": float(np.median([gap_prev(int(t)) for t in s.t])) if len(s) else np.nan,
                             "отбор %": round(sel, 1), "расх. выхода": mism})
            v = X[X.grp_g == "veto"].copy()
            kk_ = X[X.grp_g == "kept"].copy()
            for nm, s in (("veto", v), ("kept", kk_)):
                s["q"] = pd.to_datetime(s.o, unit="ms", utc=True).dt.tz_localize(None).dt.to_period("Q").astype(str)
                for q, gq in s.groupby("q"):
                    qrows.append({"гейт": cfg.replace("t4p3_op_", ""), "группа": nm, "квартал": q, "N": len(gq),
                                  "Σ USDT": round(float(gq.usdt.sum()), 0)})
    R = pd.DataFrame(rows)
    Q = pd.DataFrame(qrows)
    R.to_csv(out / "m4_groups.csv", index=False)
    Q.to_csv(out / "m4_quarters.csv", index=False)
    print(f"### M4. Разложение MAE-гейтов v1 против `{BASE}` (zip)\n")
    for win in WINS:
        print(f"\n**окно {win}**\n")
        print(R[R["окно"] == win].drop(columns=["окно"]).to_markdown(index=False))
    print("\n### M4. Отвергнутые по кварталам (N · Σ USDT)\n")
    Qv = Q[Q["группа"] == "veto"].assign(cell=lambda d: d.N.astype(str) + " · " + d["Σ USDT"].map(lambda x: f"{x:+.0f}"))
    print(Qv.pivot_table(index="гейт", columns="квартал", values="cell", aggfunc="first").fillna("—").reset_index().to_markdown(index=False))
    Qk = Q[Q["группа"] == "kept"].assign(cell=lambda d: d.N.astype(str) + " · " + d["Σ USDT"].map(lambda x: f"{x:+.0f}"))
    print("\nоставленные по кварталам (N · Σ USDT)\n")
    print(Qk.pivot_table(index="гейт", columns="квартал", values="cell", aggfunc="first").fillna("—").reset_index().to_markdown(index=False))

    # ── NATR входа ↔ MAE / MFE / R на сделках базы `t4v2r_op_base` 2023–2026 (кандидат механизма: модель ставит высокий MAE при низком NATR)
    T = zip_frame(mk, BASE_CFG, YEARS)
    nrows = []
    IS = T[T.year.isin(IS_BASE)]
    edges = np.quantile(IS.natr, [1 / 3, 2 / 3])
    for win, g in (("IS 2023–25", IS), ("2026", T[T.year == 2026])):
        nrows.append({"окно": win, "группа": "все", "N": len(g), "ρ(NATR, MAE36)": round(rho(g.natr, g.mae36), 3),
                      "ρ(NATR, MFE48)": round(rho(g.natr, g.mfe48), 3), "ρ(NATR, R)": round(rho(g.natr, g.R), 3)})
        k = np.searchsorted(edges, g.natr.to_numpy(float), side="right")
        for j, nm in enumerate(("NATR T1 (низкий)", "T2", "T3 (высокий)")):
            s_ = g[k == j]
            nrows.append({"окно": win, "группа": nm, "N": len(s_), "NATR % ср": round(100 * float(s_.natr.mean()), 2),
                          "R ср": round(float(s_.R.mean()), 2), "PF": round(pf(s_.usdt.to_numpy()), 2),
                          "тейк/стоп/барьер": "/".join(f"{(s_.grp == x).mean():.2f}" for x in ("tp", "sl", "to")),
                          "MAE36 ист": round(float(s_.mae36.mean()), 2), "MFE48 ист": round(float(s_.mfe48.mean()), 2)})
    NT = pd.DataFrame(nrows)
    NT.to_csv(out / "m4_natr.csv", index=False)
    print(f"\n### M4+. NATR входа ↔ MAE / MFE / R (сделки базы `{BASE_CFG}`; терцили по IS 2023–25: ≤ {100 * edges[0]:.2f} % / ≤ {100 * edges[1]:.2f} %)\n")
    print(NT.to_markdown(index=False))


if __name__ == "__main__":
    main()
