"""
Grid 1h / 2h / 4h, часть 6, блок B3 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.2): разложение «ноги 2–3 разрешённые / запрещённые».
Вклад ног 2–3 сделки = P&L сделки опоры − P&L той же сделки опорной точки «докупок нет» (выход и стоп заморожены от первого входа — цепочки совпадают; проверяется).
Сделки опоры с докупками делятся по узлу правила: «разрешены» — P&L узла = P&L опоры (правило не тронуло докупки), «запрещены / изменены» — иначе.
По году × стороне: N, Σ и PF вклада ног 2–3 у «разрешённых» и у «запрещённых»; эффект правила Σ (узел − опора).
    python analytics/runs/grid_range/gd_legs.py --run d_b1 --sets "0:1:3,4,5" "24:25:27,28" --out out/d_b/legs_d_b1
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def pf(x: np.ndarray) -> float:
    g, l = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--sets", nargs="+", required=True, help="«опора:докупок нет:узел,узел,…»")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, "out", a.run, "trades.feather"))
    tags: Dict[str, str] = {}
    tp = os.path.join(BASE, f"nodes_{a.run}_tags.json")
    if os.path.exists(tp):
        import json
        with open(tp) as fh:
            tl = json.load(fh)
        tags = {str(i): x for i, x in enumerate(tl)} if isinstance(tl, list) else tl
    t["_k"] = list(zip(t["pair"], t["i"].astype(int), t["side"].astype(int)))
    L: List[str] = []
    rows: List[Dict] = []
    for s in a.sets:
        b, z, nodes = s.split(":")
        tb = t[t["node"] == int(b)].set_index("_k")
        tz = t[t["node"] == int(z)].set_index("_k")
        common = tb.index.intersection(tz.index)
        L.append(f"## опора {b} ({tags.get(b, '')}); «докупок нет» — узел {z}; общих сделок {len(common)} из {len(tb)} / {len(tz)}\n")
        legs = (tb.loc[common, "pnl"] - tz.loc[common, "pnl"])
        has_add = tb.loc[common, "n_adds"] > 0
        L.append("| узел | год | сторона | сделок с докупками опоры | разрешены: N · Σ ног 2–3 · PF | запрещены / изменены: N · Σ ног 2–3 · PF | эффект правила Σ (узел − опора) |")
        L.append("|---|---|---|---:|---|---|---:|")
        for k in [int(x) for x in nodes.split(",") if x]:
            tn = t[t["node"] == k].set_index("_k")
            cm = common.intersection(tn.index)
            same = pd.Series(False, index=common)
            same.loc[cm] = np.isclose(tn.loc[cm, "pnl"].values, tb.loc[cm, "pnl"].values, atol=1e-9)
            eff = pd.Series(0.0, index=common)
            eff.loc[cm] = tn.loc[cm, "pnl"].values - tb.loc[cm, "pnl"].values
            for y in sorted(tb["year"].unique()):
                for sd, nm in ((1, "лонг"), (-1, "шорт"), (0, "обе")):
                    m = has_add & (tb.loc[common, "year"] == y)
                    if sd:
                        m &= tb.loc[common, "side"] == sd
                    ok, bad = legs[m & same].values, legs[m & ~same].values
                    L.append(f"| {k} {tags.get(str(k), '')[:60]} | {y} | {nm} | {int(m.sum())} | {len(ok)} · {ok.sum():+.0f} · {pf(ok):.2f} | "
                             f"{len(bad)} · {bad.sum():+.0f} · {pf(bad):.2f} | {eff[m].sum():+.0f} |")
                    rows.append({"node": k, "ref": int(b), "year": int(y), "side": nm, "n_add": int(m.sum()), "n_ok": len(ok), "s_ok": float(ok.sum()),
                                 "pf_ok": pf(ok), "n_bad": len(bad), "s_bad": float(bad.sum()), "pf_bad": pf(bad), "eff": float(eff[m].sum())})
        L.append("")
    with open(os.path.join(BASE, a.out + ".md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    print(f"готово: {a.out}.md")


if __name__ == "__main__":
    main()
