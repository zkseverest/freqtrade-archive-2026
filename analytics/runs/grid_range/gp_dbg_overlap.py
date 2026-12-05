"""Отладка C2а gp_concur (временный скрипт p·1): типы и пример пересечений F1а × F4в по одной паре."""
from __future__ import annotations

import sys

import numpy as np

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range.gp_concur import H_NS, load_series  # noqa: E402

_, x = load_series("F1а=stand:h_6m1:0")
_, y = load_series("F4в=stand:h_6m4:1")
gx, g = x[x["pair"] == "ETH"], y[y["pair"] == "ETH"]
xo = gx["open"].values.astype("int64")
yo = g["open"].values.astype("int64")
print(gx["open"].dtype, gx["open"].values.dtype, xo[:3], yo[:3], len(xo), len(yo))
print(gx[["open", "close", "dur_h"]].head(3))
print(g[["open", "close", "dur_h"]].head(3))
xc = gx["close"].values.astype("int64")
yc = g["close"].values.astype("int64")
m = (yo[None, :] < np.maximum(xc, xo + H_NS)[:, None]) & (np.maximum(yc, yo + H_NS)[None, :] > xo[:, None])
print("доля пересеч", m.any(axis=1).mean())
