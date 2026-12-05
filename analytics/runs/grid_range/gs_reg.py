"""
Grid 1h / 4h, часть 4, s·0 (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §4): регрессия нового стенда `gs_stand.py` против стенда части 3 (`grid_stand.py` = `grid_stand_tf.py`).
  REG  — сделки базовых узлов частей 1–3: новый стенд (GRID_P4_COLS=1) = старый побайтно по общим колонкам (сортировка пара · вход · сторона);
  NEUT — нейтральные значения ключей части 4 (ветка `_raw_signals_p4` / исполнение) = базовый узел побайтно;
  VP   — профиль `vp_ext` (POC / VAL / VAH) = ядро (`g_poc` / `g_val` / `g_vah`) побайтно на парах ETH, DOGE, SUI (1h-а, 4h-б);
  INFO — информационные узлы: N, Σ IS, PF по годам против базового, доли непустых колонок части 4.
Спецификация — gs_specs/s_0_reg.json (gs_nodes.py s_0). Выход: out/s_0/regression.txt.
    bash runs/grid_1h4h_p4/run_py.sh analytics/runs/grid_range/gs_reg.py
"""
from __future__ import annotations

import json
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gs_stand as gs  # noqa: E402

B = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def main() -> None:
    spec = json.load(open(f"{B}/gs_specs/s_0_reg.json"))
    out: List[str] = []
    n_ok = n_bad = 0
    for tf, sp in spec.items():
        to = pd.read_feather(f"{B}/out/{sp['old']}/trades.feather")
        tn = pd.read_feather(f"{B}/out/{sp['new']}/trades.feather")
        common = [c for c in to.columns if c in tn.columns and c != "node"]
        tags = json.load(open(f"{B}/nodes_{sp['new']}_tags.json"))
        out.append(f"== {tf}: старый {sp['old']} ({len(to)} сделок), новый {sp['new']} ({len(tn)}); общих колонок {len(common)}, колонок части 4 в новом "
                   f"{len([c for c in tn.columns if c not in to.columns])}")
        for kn, ko in sp["pairs"]:
            a = to[to["node"] == ko][common].sort_values(["pair", "open", "side"], kind="mergesort").reset_index(drop=True)
            b = tn[tn["node"] == kn][common].sort_values(["pair", "open", "side"], kind="mergesort").reset_index(drop=True)
            ok = a.equals(b)
            kind = "REG " if kn == ko else "NEUT"
            msg = f"  {kind} новый #{kn} ↔ старый #{ko} ({tags[kn][:60]}): N {len(b)} / {len(a)}, Σ {b['pnl'].sum():.4f} / {a['pnl'].sum():.4f} → "
            if ok:
                msg += "OK (побайтно)"
                n_ok += 1
            else:
                n_bad += 1
                if len(a) == len(b):
                    diff = [c for c in common if not a[c].equals(b[c])]
                    msg += f"РАЗЛИЧИЕ в колонках {diff}"
                else:
                    msg += "РАЗЛИЧИЕ в числе сделок"
            out.append(msg)
        base = {kn: ko for kn, ko in sp["pairs"]}
        for k in sp["info"]:
            t = tn[(tn["node"] == k) & tn["year"].isin(YEARS)]
            pfs = " / ".join(f"{pf(t.loc[t['year'] == y, 'pnl']):.2f}" for y in YEARS)
            nl, ns = int((t["side"] == 1).sum()), int((t["side"] == -1).sum())
            out.append(f"  INFO #{k} {tags[k]}: N IS {len(t)} (лонг {nl} / шорт {ns}), Σ IS {t['pnl'].sum():+.0f}, PF {pfs}")
        b0 = tn[(tn["node"] == 1 if tf == "1h" else tn["node"] == 0) & tn["year"].isin(YEARS)]
        out.append(f"  (база для INFO: #{1 if tf == '1h' else 0} N IS {len(b0)}, Σ IS {b0['pnl'].sum():+.0f}, PF "
                   + " / ".join(f"{pf(b0.loc[b0['year'] == y, 'pnl']):.2f}" for y in YEARS) + ")")
        p4c = [c for c in gs.P4_TRADE_COLS if c in tn.columns]
        nn = {c: round(100 * float(tn[c].notna().mean()), 1) for c in p4c if tn[c].dtype.kind == "f"}
        out.append(f"  колонки части 4: непустых, % — {nn}")
        if "setup" in tn.columns:
            for k in sp["info"]:
                s = tn.loc[tn["node"] == k, "setup"]
                if s.max() > 0:
                    out.append(f"  биты «ИЛИ» узла #{k}: {s.value_counts().sort_index().to_dict()}")
    # VP: профиль vp_ext = ядро
    for tf, node in (("1h", gs.norm_node(json.load(open(f"{B}/nodes_s_0n1.json"))[1])), ("4h", gs.norm_node(json.load(open(f"{B}/nodes_s_0n4.json"))[0]))):
        for pair in ("ETH", "DOGE", "SUI"):
            ctx = gs.build_ctx(pair, tf, [2022, 2023, 2024, 2025, 2026])
            ind = gs.indicators_for(ctx, node)
            T = gs.p4_table(ctx, node, ind)
            res = []
            for a, b in (("_vp_poc", "g_poc"), ("_vp_val", "g_val"), ("_vp_vah", "g_vah")):
                res.append(np.array_equal(T[a], ind[b].values.astype(float), equal_nan=True))
            ok = all(res)
            n_ok += ok
            n_bad += not ok
            fin = np.isfinite(T["vol_conc"])
            out.append(f"  VP {tf} {pair}: POC / VAL / VAH = ядро {'OK' if ok else 'РАЗЛИЧИЕ ' + str(res)}; баров {len(fin)}, метрики заданы {100 * fin.mean():.1f} %; "
                       f"va_w p50 {np.nanmedian(T['va_w']):.2f}, vol_conc p50 {np.nanmedian(T['vol_conc']):.2f}, vol_ent p50 {np.nanmedian(T['vol_ent']):.2f}, "
                       f"vol_edge p50 {np.nanmedian(T['vol_edge']):.2f}, vol_slope p50 {np.nanmedian(T['vol_slope']):.2f}")
    out.append(f"ИТОГ: OK {n_ok}, РАЗЛИЧИЙ {n_bad}")
    os.makedirs(f"{B}/out/s_0", exist_ok=True)
    with open(f"{B}/out/s_0/regression.txt", "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    print("готово за 0 с")


if __name__ == "__main__":
    main()
