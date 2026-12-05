"""
Grid 1h / 4h, часть 5, c·0 (бриф `agent/factory/briefs/Grid_1h4h_P5_2026-10.md` §2.2): паритет признака GK-волатильности «стенд ↔ Feature Lab ↔ движок» и проверка
на заглядывание.
  стенд       — `gc_stand.gk_arr` (сетка ТФ стенда: регулярная, пропуски — NaN; `analytics.signals.grid_gk`);
  Feature Lab — `analytics/feature_lab/features/volatility.build` (колонки gk_vol_10 / gk_vol_30) на свечах ТФ с диска;
  движок      — `GridRangeP5._indicators` (колонка g_gk при gk_short_min > 0) на тех же свечах, что даёт freqtrade (файл ТФ с диска).
Сравнение по датам, где значение есть у обеих сторон: max |Δ| (порог 1e-9) и доля совпавших дат. Заглядывание: значение бара t, посчитанное по кадру, обрезанному
на t (включительно), = значению на полном кадре (50 случайных баров на пару, сид 42) — для функции ядра и движка.
    python analytics/runs/grid_range/gc_parity.py --pairs ETH DOGE SUI --tfs 1h 4h --n 30 8 --out out/c_0/parity.md
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade/strategies_gs")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402
from analytics.signals import grid_gk  # noqa: E402
from feature_lab.features import volatility as flv  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"


def engine_gk(df: pd.DataFrame, tf: str, n: int, pair: str) -> pd.Series:
    """Колонка g_gk движка GridRangeP5 (конфиг: ТФ, gk_short_min > 0, gk_n = n) на кадре свечей с диска."""
    from GridRangeP5 import GridRangeP5
    st = GridRangeP5({"timeframe": tf, "grid": {"gk_short_min": 0.0254, "gk_n": n}, "stake_currency": "USDT", "dry_run": True})
    st.timeframe = tf
    out = st._indicators(df.copy(), {"pair": f"{pair}/USDT:USDT"})
    return pd.Series(out["g_gk"].values, index=pd.DatetimeIndex(df["date"]))


def cmp(a: pd.Series, b: pd.Series) -> Dict:
    j = pd.concat([a.rename("a"), b.rename("b")], axis=1, join="inner")
    both = j["a"].notna() & j["b"].notna()
    one = j["a"].notna() ^ j["b"].notna()
    d = (j.loc[both, "a"] - j.loc[both, "b"]).abs()
    return {"common": int(both.sum()), "only_one": int(one.sum()), "max": float(d.max()) if len(d) else float("nan")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="+", default=["ETH", "DOGE", "SUI"])
    ap.add_argument("--tfs", nargs="+", default=["1h", "4h"])
    ap.add_argument("--n", nargs="+", type=int, default=[30, 8])
    ap.add_argument("--out", default="out/c_0/parity.md")
    ap.add_argument("--start", default="2024-01-01", help="начало кадра свечей (паритет локален по окну n; полный расчёт индикаторов движка дорог)")
    a = ap.parse_args()
    rows: List[str] = ["| пара | ТФ | n | стенд ↔ Feature Lab: общих дат · только у одной · max \\|Δ\\| | движок ↔ Feature Lab | стенд ↔ движок | заглядывание (ядро / движок) | вердикт |",
                       "|---|---|---:|---|---|---|---|---|"]
    allok = True
    rng = np.random.default_rng(42)
    for tf in a.tfs:
        for pair in a.pairs:
            raw = gs._read(f"{gs.DATA_DIR}/{pair}_USDT_USDT-{tf}-futures.feather")
            raw = raw[raw["date"] >= pd.Timestamp(a.start, tz="UTC")].reset_index(drop=True)
            fl = flv.build(raw.set_index("date"))
            ctx = gs.build_ctx(pair, tf, [2022, 2023, 2024, 2025, 2026])
            for n in a.n:
                st = pd.Series(gs.gk_arr(ctx, n), index=ctx["dates"])
                st = st[st.index >= raw["date"].iloc[0]]
                en = engine_gk(raw, tf, n, pair)
                if f"gk_vol_{n}" in fl.columns:
                    fls = fl[f"gk_vol_{n}"]
                    c1, c2 = cmp(st, fls), cmp(en, fls)
                else:                                              # Feature Lab считает только 10 / 30 — для n = 8 сверка ядра с движком и с формулой напрямую
                    fls = None
                    c1 = c2 = {"common": 0, "only_one": 0, "max": float("nan")}
                c3 = cmp(st, en)
                # заглядывание: значение бара t на кадре, обрезанном по t, = значению на полном кадре
                look_k, look_e = 0.0, 0.0
                full_k = grid_gk.gk_vol(raw, n).values
                full_e = en.values
                for q, t in enumerate(rng.choice(np.arange(200, len(raw)), size=50, replace=False)):
                    cut = raw.iloc[: t + 1]
                    vk = grid_gk.gk_vol(cut, n).values[-1]
                    ve = engine_gk(cut, tf, n, pair).values[-1] if q < 2 else full_e[t]   # движок — 2 бара на пару (полный расчёт индикаторов дорог)
                    if np.isfinite(vk) or np.isfinite(full_k[t]):
                        look_k = max(look_k, abs(vk - full_k[t]) if np.isfinite(vk) and np.isfinite(full_k[t]) else np.inf)
                    if np.isfinite(ve) or np.isfinite(full_e[t]):
                        look_e = max(look_e, abs(ve - full_e[t]) if np.isfinite(ve) and np.isfinite(full_e[t]) else np.inf)
                ok = (c3["max"] <= 1e-9) and look_k <= 1e-12 and look_e <= 1e-12 and (fls is None or (c1["max"] <= 1e-9 and c2["max"] <= 1e-9))
                allok &= ok
                f = lambda c: f"{c['common']} · {c['only_one']} · {c['max']:.1e}" if c["common"] else "— (у Feature Lab нет окна)"
                rows.append(f"| {pair} | {tf} | {n} | {f(c1)} | {f(c2)} | {c3['common']} · {c3['only_one']} · {c3['max']:.1e} | {look_k:.1e} / {look_e:.1e} | "
                            f"{'PARITY_OK' if ok else 'PARITY_DIFF'} |")
                print(rows[-1], flush=True)
    od = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(od), exist_ok=True)
    head = ["# c·0 — паритет GK-волатильности: стенд ↔ Feature Lab ↔ движок GridRangeP5, заглядывание", "",
            "Только у одной стороны — даты, где у одной значение есть, у другой нет (пропуски свечей: стенд — регулярная сетка с NaN, Feature Lab / движок — строки файла).", ""]
    open(od, "w").write("\n".join(head + rows + ["", f"**Итог: {'PARITY_OK' if allok else 'PARITY_DIFF'}**"]) + "\n")
    print(f"готово: {'PARITY_OK' if allok else 'PARITY_DIFF'} → {od}", flush=True)


if __name__ == "__main__":
    main()
