"""
Grid 1h, часть 7, e·0 / S0 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §1, §2.1): новые признаки ML для 36 пар на сетке кэша части 1 (`ml_ws/…/cache_1h/<пара>.feather`,
колонка date) — отдельной таблицей `out/e_feat/<пара>.feather` (кэш части 1 не меняется):
  * ix_*  — группа Feature Lab `inter_pair_indices` (часть 6: `analytics/signals/grid_ix.py`, таблицы `data/indices/idx_1h.feather`, `idx_pairs_1h.feather`); подмешивание —
            та же функция `feature_lab.cli._mix_pair_indices` (бару 1h [T, T + 1) — значение часа T);
  * ga_*  — группа `grid_area` (`analytics/signals/grid_area.py`: пресеты 1h f1a / gw8 — сдвиг POC со знаком и по модулю, va_w, vol_conc, vol_slope, vol_edge);
  * gk_8  — GK-волатильность 8 баров (`analytics/signals/grid_gk.gk_vol`; GK 30, vhf28, htf_age уже есть в кэше части 1: volatility__gk_vol_30, grid_geometry__vhf28,
            mr_geometry__htf_age — паритет со стендом / движком проверен в части 5);
  * xr_<источник>_<W> — ранги σ часовых лог-доходностей MAJ / BTC / ETH за W ч среди 365 дней (`out/c_x/ranks_1h.parquet`, блок X части 5; флаг флэта = ранг ≤ 0.3),
            на последнем закрытом часе бара (1h: час T).
Все значения бара T — по закрытию бара T (только прошлое). Проверки (--check): (1) заглядывание — пересчёт ga / gk_8 по свечам, обрезанным моментом решения, = полному;
ix / xr — таблицы часовые, бару T — строка часа T (сверка выравнивания); (2) паритет со стендом — va_w / gk8 / xr_MAJ50 сделок стенда (`out/<тег>/trades.feather`, GRID_P4_COLS)
= признакам этой таблицы на сигнальном баре.
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_feat.py build [--pairs …]
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_feat.py check --pairs BTC SOL SUI --trades e_0a --out analytics/runs/grid_range/out/e_0/feat_check.md
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402
from analytics.signals import grid_area as ga  # noqa: E402
from analytics.signals import grid_gk  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
CACHE = "/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h/cache_1h"
OUT = os.path.join(BASE, "out", "e_feat")
IDX_DIR = "/home/dev/trade/user-data-ai/data/indices"
XFLAT = os.environ.get("GRID_XFLAT", os.path.join(BASE, "out", "c_x", "ranks_1h.parquet"))
XR_SRC = ("MAJ", "BTC", "ETH")
PRESETS = ("f1a", "gw8")
_XR: Dict[str, pd.DataFrame] = {}


def candles(pair: str) -> pd.DataFrame:
    """1h-свечи пары на регулярной сетке стенда (пропуски — NaN), индекс date."""
    tfdf, _, _ = gs.load_pair(pair, "1h", gs.DATA_DIR)
    return tfdf[["open", "high", "low", "close", "volume"]].astype(float)


def ranks() -> pd.DataFrame:
    if "R" not in _XR:
        R = pd.read_parquet(XFLAT)
        R.index = pd.DatetimeIndex(R.index).tz_convert("UTC") if R.index.tz is not None else pd.DatetimeIndex(R.index).tz_localize("UTC")
        _XR["R"] = R
    return _XR["R"]


def own_features(df: pd.DataFrame) -> pd.DataFrame:
    """ga_* и gk_8 по свечам пары (индекс = индекс df)."""
    parts = {}
    for pr in PRESETS:
        m = ga.area_metrics(df, "1h", pr)
        for c in ga.METRICS:
            parts[f"ga_{pr}_{c}"] = m[c].values.astype(float)
    parts["gk_8"] = grid_gk.gk_vol(df, 8).values.astype(float)
    return pd.DataFrame(parts, index=df.index)


def mix_pair_indices(df: pd.DataFrame, indices_dir: str, pair: str, k: int = 1) -> None:
    """Копия `feature_lab.cli._mix_pair_indices` дословно по формулам (cli.py не импортируется: в образе ВПС2 нет matplotlib для `feature_lab.core.plots`):
    общие ix_* из idx_1h.feather и ix_<признак>__<SYM> пары из idx_pairs_1h.feather, выравнивание `grid_ix.tf_align` (бару k ч [T, T + k) — час T + k − 1)."""
    from analytics.signals import grid_ix
    common = pd.read_feather(os.path.join(indices_dir, "idx_1h.feather"))
    common["date"] = pd.to_datetime(common["date"], utc=True)
    al = grid_ix.tf_align(common.set_index("date").sort_index(), df.index, k)
    for c in al.columns:
        df[c] = al[c].values
    p_pairs = os.path.join(indices_dir, "idx_pairs_1h.feather")
    if os.path.exists(p_pairs):
        sym = f"{pair}USDT"                                   # ETH/USDT:USDT → ETHUSDT (как cli)
        pw = pd.read_feather(p_pairs)
        pw["date"] = pd.to_datetime(pw["date"], utc=True)
        cols = [c for c in pw.columns if c.endswith(f"__{sym}")]
        if cols:
            alp = grid_ix.tf_align(pw.set_index("date").sort_index()[cols], df.index, k)
            for c in cols:
                df[c.split("__")[0]] = alp[c].values


def table_features(pair: str, idx: pd.DatetimeIndex) -> pd.DataFrame:
    """ix_* (формулы Feature Lab) и xr_* (ранги блока X) на барах idx."""
    d = pd.DataFrame(index=idx)
    mix_pair_indices(d, IDX_DIR, pair)
    R = ranks()
    for src in XR_SRC:
        for c in [c for c in R.columns if c.startswith(f"{src}|")]:
            w = c.split("|")[1]
            d[f"xr_{src}_{w}"] = R[c].reindex(idx).values.astype(float)    # 1h: последний закрытый час бара T — час T
    return d


def setup_dates(pair: str, cars: List[str]) -> pd.DatetimeIndex:
    """Даты сетапов пары по опорам (объединение; `out/e_lab/<car>/<пара>.feather`, setup ≠ 0) — строки обучения и прогноза моделей части 7."""
    ds = []
    for car in cars:
        lab = pd.read_feather(os.path.join(BASE, "out", "e_lab", car, f"{pair}.feather"), columns=["date", "setup"])
        ds.append(pd.to_datetime(lab.loc[lab["setup"] != 0, "date"], utc=True))
    return pd.DatetimeIndex(sorted(set(pd.concat(ds)))) if ds else pd.DatetimeIndex([], tz="UTC")


def build_pair(pair: str, cars: List[str], all_bars: bool = False, cols: Optional[List[str]] = None) -> pd.DataFrame:
    """Признаки считаются на полной истории свечей; хранятся только строки сетапов опор (диск ВПС2: полная сетка 36 пар — ≈ 0.7 ГБ).
    Цикл 2 (бриф §2.6 п. 1 (в)): all_bars — все бары сетки кэша, cols — только эти признаки (выбранные наборы голов; диск)."""
    cdates = pd.DatetimeIndex(pd.to_datetime(pd.read_feather(os.path.join(CACHE, f"{pair}.feather"), columns=["date"])["date"], utc=True))
    if not all_bars:
        cdates = cdates[cdates.isin(setup_dates(pair, cars))]
    df = candles(pair)
    own = own_features(df).reindex(cdates)
    tab = table_features(pair, cdates)
    out = pd.concat([own, tab], axis=1)
    out = out[[c for c in out.columns if not c.startswith("ix_lvl_")]].astype(np.float32)   # уровни индексов — не признаки (как группа Feature Lab); float32 — как X обучения
    if cols:
        out = out[cols]
    out.insert(0, "date", cdates)
    return out.reset_index(drop=True)


def cmd_build(a: argparse.Namespace) -> None:
    od = os.path.join(BASE, a.out_dir) if a.out_dir else OUT
    os.makedirs(od, exist_ok=True)
    pairs = a.pairs or gs.PAIRS_ALL
    for p in pairs:
        t0 = time.time()
        d = build_pair(p, a.cars, a.all_bars, a.cols or None)
        tmp = os.path.join(od, f"{p}.feather.tmp")
        d.to_feather(tmp, compression="zstd")
        os.replace(tmp, os.path.join(od, f"{p}.feather"))
        fc = [c for c in d.columns if c != "date"]
        fill = float(np.isfinite(d.loc[pd.to_datetime(d["date"]) >= pd.Timestamp("2022-01-01", tz="UTC"), fc].to_numpy(dtype=float)).mean())
        print(f"{p}: строк {len(d)}, признаков {len(fc)} (ix {sum(c.startswith('ix_') for c in fc)}, ga {sum(c.startswith('ga_') for c in fc)}, "
              f"xr {sum(c.startswith('xr_') for c in fc)}), заполненность с 2022 — {fill:.3f}, {time.time() - t0:.0f} с", flush=True)
    print("FEAT_BUILD_OK")


def cmd_check(a: argparse.Namespace) -> None:
    lines: List[str] = ["# e·0 — новые признаки части 7: заглядывание и паритет со стендом", ""]
    rng = np.random.default_rng(42)
    ok_all = True
    for p in a.pairs:
        df = candles(p)
        full = own_features(df)
        ok_dates = full.index[(full.index >= pd.Timestamp("2023-01-01", tz="UTC")) & np.isfinite(full.to_numpy(dtype=float)).all(axis=1)]
        pick = ok_dates[np.sort(rng.choice(len(ok_dates), size=min(a.n, len(ok_dates)), replace=False))]
        worst = 0.0
        for t in pick:
            cut = df.loc[:t]
            v = own_features(cut).loc[t].to_numpy(dtype=float)
            worst = max(worst, float(np.nanmax(np.abs(v - full.loc[t].to_numpy(dtype=float)))))
        okl = worst <= 1e-9
        ok_all &= okl
        lines.append(f"- {p}: заглядывание ga_* / gk_8 — {len(pick)} баров × {full.shape[1]} колонок, max |Δ| = {worst:.2e} → {'NO_LOOKAHEAD' if okl else 'LOOKAHEAD'}")
        # выравнивание таблиц: бар T — строка часа T
        tab = table_features(p, pick)
        R = ranks()
        ix = pd.read_feather(os.path.join(IDX_DIR, "idx_1h.feather"))
        ix["date"] = pd.to_datetime(ix["date"], utc=True)
        ix = ix.set_index("date").sort_index()
        col = next(c for c in ix.columns if c.startswith("ix_maj_ret"))
        d_ix = float(np.nanmax(np.abs(tab[col].to_numpy(dtype=float) - ix[col].reindex(pick).to_numpy(dtype=float))))
        d_xr = float(np.nanmax(np.abs(tab["xr_MAJ_50"].to_numpy(dtype=float) - R["MAJ|50"].reindex(pick).to_numpy(dtype=float))))
        oka = d_ix <= 1e-12 and d_xr <= 1e-12
        ok_all &= oka
        lines.append(f"- {p}: выравнивание {col} max |Δ| = {d_ix:.1e}, xr_MAJ_50 max |Δ| = {d_xr:.1e} → {'ALIGN_OK' if oka else 'ALIGN_DIFF'}")
    if a.trades:
        tr = pd.read_feather(os.path.join(BASE, "out", a.trades, "trades.feather"))
        tr = tr[tr["node"] == 0]
        for p in a.pairs:
            t = tr[tr["pair"] == p]
            f = pd.read_feather(os.path.join(OUT, f"{p}.feather"))
            f["date"] = pd.to_datetime(f["date"], utc=True)
            f = f.set_index("date")
            ctx_dates = gs.load_pair(p, "1h", gs.DATA_DIR)[0].index
            sd = ctx_dates[t["i"].astype(int).to_numpy()]
            res = []
            for c_tr, c_f in (("va_w", "ga_f1a_va_w"), ("gk8", "gk_8"), ("xr_MAJ50", "xr_MAJ_50")):
                if c_tr not in t.columns:
                    res.append(f"{c_tr}: нет колонки у сделок")
                    continue
                x, y = t[c_tr].to_numpy(dtype=float), f[c_f].reindex(sd).to_numpy(dtype=float)
                both = np.isfinite(x) & np.isfinite(y)
                dmax = float(np.max(np.abs(x[both] - y[both]) / np.maximum(1.0, np.abs(x[both])))) if both.any() else float("nan")
                okp = bool(both.sum() > 0 and dmax <= 1e-6 and (np.isfinite(x) == np.isfinite(y)).all())   # таблица — float32: допуск 1e-6 относительно
                ok_all &= okp
                res.append(f"{c_tr} ↔ {c_f}: {int(both.sum())} / {len(x)} сделок, max |Δ| = {dmax:.1e} {'✓' if okp else '✗'}")
            lines.append(f"- {p}: паритет со стендом ({a.trades}:0, F1а-фин) — " + "; ".join(res))
    lines.append("")
    lines.append("ИТОГ: " + ("FEAT_CHECK_OK" if ok_all else "FEAT_CHECK_DIFF"))
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--pairs", nargs="*", default=None)
    b.add_argument("--cars", nargs="+", default=["f1a", "gw8"])
    b.add_argument("--all-bars", action="store_true", help="цикл 2: все бары сетки кэша (не только сетапы)")
    b.add_argument("--cols", nargs="*", default=None, help="цикл 2: только эти признаки")
    b.add_argument("--out-dir", default="", help="каталог выхода от BASE (по умолчанию out/e_feat)")
    c = sub.add_parser("check")
    c.add_argument("--pairs", nargs="+", required=True)
    c.add_argument("--n", type=int, default=10)
    c.add_argument("--trades", default="")
    c.add_argument("--out", required=True)
    a = ap.parse_args()
    {"build": cmd_build, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    main()
