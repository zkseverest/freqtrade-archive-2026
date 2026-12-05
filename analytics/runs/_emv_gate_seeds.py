#!/usr/bin/env python3
"""
Разбор батча `g2` (журнал EmV Pool §5.6): подтверждение узлов rel/vr на сидах 42/44/46.
Склеивает сид 42 из `g1/` с сидами 44/46 из `g2/`; печатает ΣIS среднее ± σ, медиану и минимум PF по годам,
гейт §1 по медиане (и по минимуму — информация). Эталоны (референс, p60) — из `ref/` на сиде 42.
"""
from __future__ import annotations

import re
import statistics as st
import zipfile
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path("/home/dev/trade/user-data-ai/backtest_results/emv_gate")
NAME_RE = re.compile(r"^g[12]_(?P<node>.+?)_s(?P<seed>\d+)_(?P<year>\d{4})\.zip$")
IS = {"op520": (2024, 2025)}
DEFAULT_IS = (2023, 2024, 2025)
REF = {"xlm520": ("xvg0_ref_s42", "xvg10_EmV_s42"), "op520": ("e3a_op520ref_s42", "e3g_op520p60_s42"),
       "atom1050": ("e4a_atom1050ref_s42", "e4g_atom1050p60_s42")}


def read_zip(path: Path) -> dict:
    with zipfile.ZipFile(path) as zf:
        js = [m for m in zf.namelist() if m.endswith(".json") and "_config" not in m and "meta" not in m]
        s = list(json.loads(zf.read(js[0]))["strategy"].values())[0]
    return {"N": s["total_trades"], "pnl": s["profit_total_abs"], "pf": s.get("profit_factor") or 0.0}


def main() -> None:
    res: dict[str, dict[int, dict[int, dict]]] = defaultdict(lambda: defaultdict(dict))   # node → seed → year
    for d in ("g1", "g2"):
        for z in (ROOT / d).glob("*.zip"):
            m = NAME_RE.match(z.name)
            if m:
                res[m["node"]][int(m["seed"])][int(m["year"])] = read_zip(z)
    nodes = sorted(n for n, seeds in res.items() if len(seeds) >= 3)
    for node in nodes:
        tag = next(t for t in REF if node.startswith(t))
        is_years = IS.get(tag, DEFAULT_IS)
        seeds = sorted(res[node])
        sums = [sum(res[node][s][y]["pnl"] for y in is_years) for s in seeds if all(y in res[node][s] for y in is_years)]
        cells, gate_med, gate_min = [], True, True
        for y in is_years:
            pfs = [res[node][s][y]["pf"] for s in seeds if y in res[node][s]]
            ns = [res[node][s][y]["N"] for s in seeds if y in res[node][s]]
            pnls = [res[node][s][y]["pnl"] for s in seeds if y in res[node][s]]
            med, mn = st.median(pfs), min(pfs)
            gate_med &= med >= 1.5
            gate_min &= mn >= 1.5
            cells.append(f"{y}: PF мед {med:.2f} (мин {mn:.2f}) · PnL ср {st.mean(pnls):+.0f} · N мед {int(st.median(ns))}")
        sd = st.pstdev(sums) if len(sums) > 1 else 0.0
        print(f"{node:22s} сидов {len(seeds)}  ΣIS {st.mean(sums):+.1f} ± {sd:.1f} (с42 {sums[0]:+.1f})  "
              f"гейт мед {'✔' if gate_med else '✘'} / мин {'✔' if gate_min else '✘'}")
        for c in cells:
            print("      " + c)
    print("\nЭталоны (сид 42, IS):")
    for tag, (r, p) in REF.items():
        is_years = IS.get(tag, DEFAULT_IS)
        for n in (r, p):
            vals = {int(z.name[-8:-4]): read_zip(z) for z in (ROOT / "ref").glob(f"{n}_*.zip")}
            s = sum(vals[y]["pnl"] for y in is_years if y in vals)
            print(f"   {n:24s} ΣIS {s:+.1f}  " + " · ".join(f"{y}: {vals[y]['pf']:.2f}/{vals[y]['pnl']:+.0f}/{vals[y]['N']}" for y in is_years if y in vals))


if __name__ == "__main__":
    main()
