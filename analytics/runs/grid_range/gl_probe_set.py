"""Grid-Range M, итерация 1: временный набор `probe` (15 первых признаков пула на голову) в sets_2h.json — только для замера времени
одного окна обучения `gl_pooled.py --set probe --probe 2` (прочие наборы файла не трогаются)."""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gl_fl_select as fs  # noqa: E402

path = os.path.join(fs.OUT, "sets_2h.json")
sets = json.load(open(path)) if os.path.exists(path) else {}
feats = fs.pool_features()[:15]
sets["probe"] = {h: feats for h in fs.HEADS_ALL}
json.dump(sets, open(path, "w"), ensure_ascii=False, indent=1)
print(f"probe: {len(feats)} признаков × {len(fs.HEADS_ALL)} голов → {path}")
