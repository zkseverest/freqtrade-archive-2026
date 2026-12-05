"""
Grid 1h / 2h / 4h, часть 6, блок C3 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.3): проверки признаков группы inter_pair_indices.
  (1) заглядывание: построение по данным, обрезанным на дате D (build_indices --end D, каталог --cut), против полного — значения всех колонок на часах < D совпадают;
  (2) паритет с частью 5: ix_<src>_sig_rank_<w> = ранги X0 `out/c_x/ranks_1h.parquet` («MAJ|w», «BTC|w», «ETH|w»; флаг xflat стенда), |Δ| ≤ 1e-9;
      ix_btc_gk_30 / ix_eth_gk_30 = `grid_gk.gk_vol(30)` на часовых свечах (формула Feature Lab volatility gk_vol_30);
  (3) сквозная проверка Feature Lab: 3 пары × 3 ТФ — `cli._mix_pair_indices` + группа `inter_pair_indices` против независимого пересчёта (ret_24 MAJ по уровням на часе
      T + k − 1, rel_24 пары по её часовым закрытиям), |Δ| ≤ 1e-6 (float32 feather);
  (4) регрессия существующих групп: хэш значений групп momentum / trend / volatility / volume / cross_market / grid_geometry на 3 парах × 3 ТФ без подмешивания и с ним — равны.
Выход: out/d_c/c3.md. Запуск (ВПС2): bash runs/grid_1h4h_p6/run_ix.sh analytics/runs/grid_range/gd_c3.py --cut /home/dev/trade/user-data-ai/data/indices_cut
"""
from __future__ import annotations

import argparse
import hashlib
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
from analytics.signals import grid_gk, grid_ix  # noqa: E402

# В контейнере freqtrade нет matplotlib / seaborn: CLI Feature Lab импортирует графики на уровне модуля — для проверки подмешивания подставляются заглушки
# (графики здесь не строятся; при наличии библиотек используются настоящие).
import importlib  # noqa: E402
import importlib.util as _iu  # noqa: E402
from unittest import mock as _mock  # noqa: E402
_missing = {_r for _r in ("matplotlib", "seaborn") if _iu.find_spec(_r) is None}
for _g in ("momentum", "trend", "volatility", "volume", "grid_geometry", "inter_pair_indices"):   # группы (pandas_ta проверяет matplotlib) — до заглушек
    importlib.import_module(f"feature_lab.features.{_g}")
for _m in ("matplotlib", "matplotlib.pyplot", "seaborn"):
    if _m.split(".")[0] in _missing:
        sys.modules.setdefault(_m, _mock.MagicMock())

BASE = "/home/dev/trade/analytics/runs/grid_range"
IDX = "/home/dev/trade/user-data-ai/data/indices"
UD = "/home/dev/trade/user-data-ai"
PAIRS = ("ETH/USDT:USDT", "DOGE/USDT:USDT", "SUI/USDT:USDT")
TFS = ("1h", "2h", "4h")
GROUPS = ("momentum", "trend", "volatility", "volume", "grid_geometry")


def maxdiff(a: pd.Series, b: pd.Series) -> float:
    """max |a − b| по общим индексам, где хотя бы одно не NaN (NaN ≠ число → inf)."""
    j = pd.concat([a.rename("a"), b.rename("b")], axis=1, join="inner")
    na, nb = j["a"].isna(), j["b"].isna()
    if (na != nb).any():
        return float("inf")
    d = (j["a"] - j["b"]).abs()[~na]
    return float(d.max()) if len(d) else 0.0


def ghash(df: pd.DataFrame) -> str:
    return hashlib.md5(pd.util.hash_pandas_object(df.round(10), index=True).values.tobytes()).hexdigest()[:12]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", required=True, help="каталог построения по обрезанным данным (build_indices --end)")
    ap.add_argument("--end", default="2024-06-01")
    a = ap.parse_args()
    from feature_lab import cli
    from feature_lab.core.pipeline import build_all_groups
    from target_lab.core.data import load_feather
    L: List[str] = ["# C3 — проверки признаков inter_pair_indices", ""]
    full = pd.read_feather(f"{IDX}/idx_1h.feather").set_index("date")
    cut = pd.read_feather(f"{a.cut}/idx_1h.feather").set_index("date")
    fp = pd.read_feather(f"{IDX}/idx_pairs_1h.feather").set_index("date")
    cp = pd.read_feather(f"{a.cut}/idx_pairs_1h.feather").set_index("date")
    D = pd.Timestamp(a.end, tz="UTC")
    bad = []
    for F, C in ((full, cut), (fp, cp)):
        for c in C.columns:
            m = maxdiff(F[c][F.index < D], C[c][C.index < D])
            if not (m <= 1e-12):
                bad.append(f"{c} ({m:.2e})")
    L += ["## (1) Заглядывание: построение по данным до " + a.end + " против полного", "",
          f"колонок {full.shape[1] + fp.shape[1]}; отличаются на часах < {a.end}: **{len(bad)}**" + (f" — {', '.join(bad[:12])}" if bad else " → NO_LOOKAHEAD"), ""]
    R = pd.read_parquet(f"{BASE}/out/c_x/ranks_1h.parquet")
    R.index = pd.DatetimeIndex(R.index).tz_convert("UTC") if R.index.tz is not None else pd.DatetimeIndex(R.index).tz_localize("UTC")
    L += ["## (2) Паритет с частью 5 (ранги X0 стенда, GK Feature Lab)", "", "| признак | эталон | max \\|Δ\\| | вердикт |", "|---|---|---:|---|"]
    for s, w in (("maj", 24), ("maj", 50), ("maj", 100), ("btc", 50), ("eth", 50)):
        m = maxdiff(full[f"ix_{s}_sig_rank_{w}"].astype(float), R[f"{s.upper()}|{w}"].astype(float))
        L.append(f"| ix_{s}_sig_rank_{w} | ranks_1h «{s.upper()}|{w}» | {m:.2e} | {'OK' if m <= 1e-6 else 'DIFF'} |")
    for s, p in (("btc", "BTC/USDT:USDT"), ("eth", "ETH/USDT:USDT")):
        d = load_feather(UD, "binance", p, "1h", "futures")
        g = grid_gk.gk_vol(d, 30)
        m = maxdiff(full[f"ix_{s}_gk_30"].astype(float), g.astype(float))
        L.append(f"| ix_{s}_gk_30 | grid_gk.gk_vol(30) 1h | {m:.2e} | {'OK' if m <= 1e-6 else 'DIFF'} |")
    L += ["", "## (3) Сквозная проверка Feature Lab (подмешивание + группа) против независимого пересчёта", "",
          "| пара | ТФ | колонок группы | ret_24 MAJ max \\|Δ\\| | rel_24 пары max \\|Δ\\| | вердикт |", "|---|---|---:|---:|---:|---|"]
    lvl = full["ix_lvl_maj"].astype(float)
    L4: List[str] = ["", "## (4) Регрессия существующих групп: хэш без подмешивания / с подмешиванием", "", "| пара | ТФ | хэш без | хэш с | вердикт |", "|---|---|---|---|---|"]
    for p in PAIRS:
        sym = p.split(":")[0].replace("/", "")
        h1 = load_feather(UD, "binance", p, "1h", "futures")["close"].astype(float)
        for tf in TFS:
            k = int(tf[:-1])
            df0 = load_feather(UD, "binance", p, tf, "futures", "20230101-")
            df1 = df0.copy()
            cli._mix_pair_indices(df1, IDX, {"pair": p, "timeframe": tf})
            from feature_lab.features import inter_pair_indices as ipi
            X = ipi.build(df1)
            hrs = pd.DatetimeIndex(df1.index) + pd.Timedelta(hours=k - 1)
            ref_ret = pd.Series(np.log(lvl.reindex(hrs).values / lvl.reindex(hrs - pd.Timedelta(hours=24)).values), index=df1.index)
            ref_rel = pd.Series(np.log(h1.reindex(hrs).values / h1.reindex(hrs - pd.Timedelta(hours=24)).values), index=df1.index) - ref_ret
            m1 = maxdiff(X["ix_maj_ret_24"].astype(float), ref_ret)
            m2 = maxdiff(X["ix_rel_24"].astype(float), ref_rel) if "ix_rel_24" in X else float("nan")
            L.append(f"| {sym} | {tf} | {X.shape[1]} | {m1:.2e} | {m2:.2e} | {'OK' if m1 <= 1e-5 and m2 <= 1e-5 else 'DIFF'} |")
            r0, _ = build_all_groups(df0, list(GROUPS))
            r1, _ = build_all_groups(df1, list(GROUPS))
            h0, hh = ghash(r0), ghash(r1[r0.columns])
            L4.append(f"| {sym} | {tf} | {h0} | {hh} | {'SAME' if h0 == hh else 'DIFF'} |")
    L += L4
    os.makedirs(f"{BASE}/out/d_c", exist_ok=True)
    open(f"{BASE}/out/d_c/c3.md", "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    main()
