"""
Grid-Range m5 (бриф §13.2 / §13.3): кандидаты на плацебо — по таблицам стенда m5_S / m5_R варианты, прошедшие правило «лучше опоры» без плацебо (доход на K2 выше, Σ / DD не ниже,
гейт M ✓) и с плато по соседнему x; по базе и блоку (S-stop / S-exit / перезаход) — лучший по доходу; всего не больше --max узлов (наибольший прирост дохода к опоре).
Плацебо стоит ≈ 0.2 с на пару × розыгрыш (дымовой прогон) → только кандидаты.

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m5_pick.py --max 4
Выход: out/m5/pick_exit_nodes.json / _tags.json (S-кандидаты), out/m5/pick_re_nodes.json / _tags.json (перезаход); пустые списки — кандидатов нет.
"""
from __future__ import annotations

import argparse
import json
import os

import pandas as pd

OUT = "/home/dev/trade/analytics/runs/grid_range/out"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=4)
    a = ap.parse_args()
    for blk, tag, prefixes, fn in (("S", "m5_S", ("sstop_", "sexit_"), "pick_exit"), ("R", "m5_R", ("re_",), "pick_re")):
        df = pd.read_csv(os.path.join(OUT, "m5", f"{tag}_table.csv"))
        nodes = json.load(open(os.path.join(OUT, "m5", f"{tag}_nodes.json")))
        tags = json.load(open(os.path.join(OUT, "m5", f"{tag}_nodes_tags.json")))
        base = df[df["var"] == "base"].set_index("base")["roc"].to_dict()
        ok = df[df["better"].astype(str).str.startswith("✓") & ~df["better"].astype(str).str.contains("одиночная")].copy()
        ok["gain"] = ok["roc"] - ok["base"].map(base)
        picks = []
        for (b, pre), g in ok.assign(pre=ok["var"].str.extract(r"^(sstop_|sexit_|re_)")[0]).groupby(["base", "pre"]):
            picks.append(g.sort_values("roc", ascending=False).iloc[0])
        sel = sorted(picks, key=lambda r: -r["gain"])[: a.max]
        out_nodes = [nodes[int(r["node"])] for r in sel]
        out_tags = [tags[int(r["node"])] for r in sel]
        json.dump(out_nodes, open(os.path.join(OUT, "m5", f"{fn}_nodes.json"), "w"), ensure_ascii=False)
        json.dump(out_tags, open(os.path.join(OUT, "m5", f"{fn}_nodes_tags.json"), "w"), ensure_ascii=False)
        print(f"блок {blk}: прошли правило без плацебо {len(ok)} вариантов; кандидаты на плацебо: " +
              (", ".join(f"{t} (доход {r['roc']:.1f}, +{r['gain']:.1f} п.п.)" for t, r in zip(out_tags, sel)) or "нет"))
        open(os.path.join(OUT, "m5", f"{fn}.n"), "w").write(str(len(sel)))
    print("PICK_OK")


if __name__ == "__main__":
    main()
