#!/usr/bin/env python3
"""MACross-2H §27.19.4, батч z14 — закрытие трёх открытых пунктов (решение пользователя 14.09.2026 «доделай до конца»).

Оси:
  ac_<доля>  H36, обучение на всех барах, порог калиброван по доле флагов СРЕДИ КРЕСТОВ (25/35/45/55 %)
  cc_35      H36, обучение только на барах креста, порог по крестам 35 %
  h72_35     H72 (своя пара «отбор признаков → детектор»), порог по крестам 35 %
  pl1…plN    плацебо при доле 35 %: случайные КРЕСТЫ в том же количестве по годам, что флагует ac_35
Точки: база без ML (z8_z1) и ETH-14 вето q0.8 (z9_cmp_eth14_n_q80) — обе без EmV (на точках с EmV
объединение гейтов ухудшало, §27.19.2).

Генерирует бинарные CSV гейтов (`regime_bad_prob` ∈ {0, 1}, gate_p 0.5) в `configs/regime2h_state/`
и конфиги `z14_<точка>_<вариант>`; движок без правок.
Запуск в docker на VPS-2 (пути монтирования: analytics → /freqtrade/analytics, configs → /freqtrade/configs):
  python3 /freqtrade/analytics/runs/_m2h_zec_z14_gen.py --write --configs /freqtrade/configs/pairs/m2h \
      --csv-dir /freqtrade/configs/regime2h_state --detector /freqtrade/analytics/runs/m2h/zec_state/detector \
      --feather /freqtrade/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather --queue-out /freqtrade/analytics/runs/m2h/zec_track
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

POINTS = [("z8_z1_zec_e520_s3_h36", "base", "base"), ("z9_cmp_eth14_n_q80", "eth14", "XGBoostMultiMACross")]
IS = (2022, 2023, 2024, 2025)


def cross_mask(feather: str, dates: pd.Series) -> np.ndarray:
    """Маска баров креста e5/20 по датам CSV (тот же расчёт, что в движке и прокси)."""
    for p in ("/freqtrade", "/home/dev/trade", "/freqtrade/analytics", "/home/dev/trade/analytics"):
        if p not in sys.path:
            sys.path.insert(0, p)
    try:
        from analytics.signals._ma_cross_core import cross_dir
    except ModuleNotFoundError:
        from signals._ma_cross_core import cross_dir
    df = pd.read_feather(feather)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    cd = pd.DataFrame({"date": df["date"], "cross": (cross_dir(df, 5, 20, "ema").to_numpy(float) != 0)})
    return pd.DataFrame({"date": dates}).merge(cd, on="date", how="left")["cross"].fillna(False).to_numpy(bool)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--detector", default="/freqtrade/analytics/runs/m2h/zec_state/detector")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--csv-dir", default="/freqtrade/configs/regime2h_state")
    ap.add_argument("--csv-dir-container", default="/freqtrade/user_data/configs/regime2h_state")
    ap.add_argument("--feather", default="/freqtrade/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather")
    ap.add_argument("--queue-out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--shares", default="0.25,0.35,0.45,0.55")
    ap.add_argument("--placebo", type=int, default=8)
    ap.add_argument("--seed", type=int, default=314)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    det, cdir, csv_dir = Path(a.detector), Path(a.configs), Path(a.csv_dir)
    shares = [float(s) for s in a.shares.split(",")]

    base_csv = pd.read_csv(det / "ZEC_2h_S36_k20_ac.csv")
    base_csv["date"] = pd.to_datetime(base_csv["date"], utc=True).astype("datetime64[ns, UTC]")
    is_cross = cross_mask(a.feather, base_csv["date"])
    yr = base_csv["date"].dt.year.to_numpy()
    variants: list[tuple[str, str]] = []          # (имя варианта, файл CSV)

    def make_gate(src_stem: str, share: float, name: str) -> str:
        """Бинарный CSV: флаг, если p выше квантиля (1 − share) среди КРЕСТОВ 2022–2025."""
        c = pd.read_csv(det / f"{src_stem}.csv")
        c["date"] = pd.to_datetime(c["date"], utc=True).astype("datetime64[ns, UTC]")
        p = c["regime_bad_prob"].to_numpy(float)
        m = np.isin(c["date"].dt.year.to_numpy(), IS) & np.isfinite(p) & cross_mask(a.feather, c["date"])
        thr = float(np.quantile(p[m], 1 - share))
        flag = np.where(np.isfinite(p), (p > thr).astype(float), np.nan)
        fn = f"{name}.csv"
        if a.write:
            csv_dir.mkdir(parents=True, exist_ok=True)
            pd.DataFrame({"date": c["date"], "regime_bad_prob": flag}).to_csv(csv_dir / fn, index=False)
        n_cross = {y: int(np.nansum(flag[(c["date"].dt.year.to_numpy() == y) & cross_mask(a.feather, c["date"])] == 1.0)) for y in (2022, 2023, 2024, 2025, 2026)}
        print(f"  {name}: порог p>{thr:.3f}, флагованных крестов по годам {n_cross}")
        return fn

    print("гейты детектора:")
    for s in shares:
        variants.append((f"ac{int(s * 100)}", make_gate("ZEC_2h_S36_k20_ac", s, f"gate_ac{int(s * 100)}")))
    variants.append(("cc35", make_gate("ZEC_2h_S36_k20_cc", 0.35, "gate_cc35")))
    h72_stem = "ZEC_2h_S72_k20_h72"
    if (det / f"{h72_stem}.csv").exists():
        variants.append(("h72_35", make_gate(h72_stem, 0.35, "gate_h72_35")))
    else:
        alt = sorted(det.glob("ZEC_2h_S72_*_h72.csv"))
        if alt:
            variants.append(("h72_35", make_gate(alt[0].stem, 0.35, "gate_h72_35")))
        else:
            print("  ⚠ CSV детектора H72 не найден — вариант h72 пропущен")

    # плацебо: столько же случайных КРЕСТОВ по годам, сколько флагует ac35
    ref = pd.read_csv(csv_dir / "gate_ac35.csv") if a.write else None
    if ref is not None:
        ref["date"] = pd.to_datetime(ref["date"], utc=True).astype("datetime64[ns, UTC]")
        f_ref = ref["regime_bad_prob"].to_numpy(float)
        rng = np.random.default_rng(a.seed)
        print("плацебо (равная доля крестов, порог 35 %):")
        for k in range(1, a.placebo + 1):
            pl = np.where(np.isfinite(f_ref), 0.0, np.nan)
            for y in np.unique(yr):
                m = (yr == y) & np.isfinite(f_ref) & is_cross
                n = int(np.nansum(f_ref[m]))
                idx = np.flatnonzero(m)
                if n and len(idx) >= n:
                    pl[rng.choice(idx, size=n, replace=False)] = 1.0
            fn = f"gate_pl{k}.csv"
            pd.DataFrame({"date": ref["date"], "regime_bad_prob": pl}).to_csv(csv_dir / fn, index=False)
            variants.append((f"pl{k}", fn))
        print(f"  {a.placebo} розыгрышей")

    queue, grid = [], ["cfg;точка;вариант;csv"]
    for src, short, model in POINTS:
        base = json.loads((cdir / f"{src}.json").read_text())
        for vname, csv in variants:
            c = copy.deepcopy(base)
            c.setdefault("macross", {})["regime"] = {"enabled": True, "gate_p": 0.5, "file": f"{a.csv_dir_container}/{csv}"}
            name = f"z14_{short}_{vname}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
            grid.append(f"{name};{src};{vname};{csv}")
    if a.write:
        qd = Path(a.queue_out); qd.mkdir(parents=True, exist_ok=True)
        (qd / "run_queue_z14.tsv").write_text("\n".join(queue) + "\n")
        (qd / "z14_grid.csv").write_text("\n".join(grid) + "\n")
    print(f"\nконфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")


if __name__ == "__main__":
    main()
