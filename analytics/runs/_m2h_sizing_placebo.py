#!/usr/bin/env python3
"""MACross-2H — плацебо для САЙЗИНГА (вопрос пользователя 10.09.2026):
«проверить плацебо — если добавлять ставку в случайные трейды, плацебо это повысит результат так же?»

Механика. Недельный сайзинг `sizing.wtrend {up, down}` не меняет состав сделок (N одинаков), он меняет
только размер ставки: сделка на неделе с трендом вверх идёт множителем `up`, остальные — `down`
(итог клипуется в [floor 0.25, cap 2.0]). Значит прибыль каждой сделки масштабируется:
    profit_сайзинг(i) = profit_база(i) × m(i).

Нулевая модель: **тот же вектор множителей, случайно переставленный между сделками того же года**
(500 перестановок). Так сохраняются и набор множителей, и средняя ставка года — меняется только то,
КАКИМ сделкам достаётся повышенная ставка. Если факт не выше p95 перестановок, прирост Σ объясняется
увеличением средней ставки, а не попаданием в прибыльные сделки.

Считается по каждому узлу палитры: Σ IS и мин PF факта против распределения перестановок, p-value,
средний множитель, доля сделок с повышенной ставкой, а также **нормированная Σ** = Σ / средний множитель
(сколько дал бы тот же капитал, размазанный ровно).

Запуск на VPS-2 (docker):
  python3 analytics/runs/_m2h_sizing_placebo.py --nodes all
Выход: analytics/runs/m2h/v2_lines_s/sizing_placebo.csv (+ печать сводки)
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS = (2022, 2023, 2024, 2025)
N_DRAWS = 500


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip freqtrade: время входа и абсолютный профит."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open"] = pd.to_datetime(t["open_date"])
    return t[["open", "profit_abs"]]


def pf(x: np.ndarray) -> float:
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: плацебо сайзинга (перестановка множителей)")
    ap.add_argument("--palette", default="/freqtrade/analytics/runs/m2h/v2_lines_s/palette_full.csv")
    ap.add_argument("--champions", nargs="+", default=["/freqtrade/analytics/runs/m2h/v2_lines/v2_champions.csv",
                                                       "/freqtrade/analytics/runs/m2h/v2_lines_ext/v2_champions.csv"])
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines_s")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--nodes", default="all", help="all | gate — только узлы с гейтом и К1")
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)
    rng = np.random.default_rng(args.seed)
    pal = pd.read_csv(args.palette)
    if args.nodes == "gate":
        pal = pal[pal.gate & pal.K1]
    ch = pd.concat([pd.read_csv(p) for p in args.champions]).drop_duplicates("pair").set_index("pair")

    # имя конфига узла: из этапа 2 (v2l_<пара>_<код>) или из палитры (v2s_<пара>_u..d..)
    old_code = {(1.0, 0.5): "wd", (1.75, 1.0): "wu", (1.5, 0.67): "w1", (1.75, 0.5): "w2", (2.0, 0.5): "wa"}

    def node_cfg(pair: str, up: float, dn: float) -> str:
        if (up, dn) in old_code:
            return f"v2l_{pair.lower()}_{old_code[(up, dn)]}"
        f = lambda v: str(v).replace(".", "").rstrip("0") if v != 1.0 else "10"
        return f"v2s_{pair.lower()}_u{str(up).replace('.', '')}d{str(dn).replace('.', '')}"

    rows = []
    cache: dict[str, dict[int, pd.DataFrame]] = {}
    for pair, sub in pal.groupby("pair"):
        base_cfg = ch.loc[pair, "champion"]
        if base_cfg not in cache:
            cache[base_cfg] = {y: trades(zips / f"{base_cfg}_{y}.zip") for y in IS_YEARS
                               if (zips / f"{base_cfg}_{y}.zip").exists()}
        base = cache[base_cfg]
        for _, r in sub.iterrows():
            cfg = node_cfg(pair, r.up, r.down)
            zs = {y: zips / f"{cfg}_{y}.zip" for y in IS_YEARS}
            if not all(p.exists() for p in zs.values()):
                continue
            fact_sum, fact_pfs, plc_sums, plc_pfs = 0.0, [], np.zeros(N_DRAWS), []
            mults_all, n_all, n_up = [], 0, 0
            ok = True
            year_draws: list[np.ndarray] = []
            year_pf_draws: list[np.ndarray] = []
            for y in IS_YEARS:
                b, s = base.get(y), trades(zs[y])
                if b is None or b.empty or s.empty or len(b) != len(s):
                    ok = False
                    break
                b = b.sort_values("open").reset_index(drop=True)
                s = s.sort_values("open").reset_index(drop=True)
                if not (b.open.to_numpy() == s.open.to_numpy()).all():
                    ok = False
                    break
                pb = b.profit_abs.to_numpy(float)
                ps = s.profit_abs.to_numpy(float)
                with np.errstate(divide="ignore", invalid="ignore"):
                    m = np.where(np.abs(pb) > 1e-9, ps / pb, np.nan)
                m = np.where(np.isfinite(m), m, np.nan)
                if np.isnan(m).all():
                    ok = False
                    break
                m = np.where(np.isnan(m), np.nanmedian(m), m)          # редкие нулевые профиты
                fact_sum += float(ps.sum())
                fact_pfs.append(pf(ps))
                mults_all.append(m)
                n_all += len(m)
                n_up += int((m > np.median(m)).sum()) if len(np.unique(np.round(m, 3))) > 1 else 0
                # перестановки множителей внутри года
                draws_sum = np.empty(N_DRAWS)
                draws_pf = np.empty(N_DRAWS)
                for k in range(N_DRAWS):
                    v = pb * rng.permutation(m)
                    draws_sum[k] = v.sum()
                    draws_pf[k] = pf(v)
                year_draws.append(draws_sum)
                year_pf_draws.append(draws_pf)
            if not ok or not year_draws:
                continue
            plc_sums = np.sum(year_draws, axis=0)
            plc_pfmin = np.min(year_pf_draws, axis=0)
            m_all = np.concatenate(mults_all)
            base_sum = sum(float(base[y].profit_abs.sum()) for y in IS_YEARS if y in base)
            rows.append({
                "pair": pair, "up": r.up, "down": r.down, "cfg": cfg,
                "base_usdt": round(base_sum, 1), "fact_usdt": round(fact_sum, 1),
                "fact_pf_min": round(min(fact_pfs), 2),
                "mult_mean": round(float(m_all.mean()), 3),
                "share_up": round(float((m_all > 1.0).mean()), 2),
                "usdt_norm": round(fact_sum / float(m_all.mean()), 1),
                "plc_p50": round(float(np.percentile(plc_sums, 50)), 1),
                "plc_p95": round(float(np.percentile(plc_sums, 95)), 1),
                "p_value": round(float((plc_sums >= fact_sum).mean()), 3),
                "plc_pfmin_p50": round(float(np.nanpercentile(plc_pfmin, 50)), 2),
                "plc_pfmin_p95": round(float(np.nanpercentile(plc_pfmin, 95)), 2),
                "p_value_pf": round(float((plc_pfmin >= min(fact_pfs)).mean()), 3),
                "gate": bool(r.gate), "K1": bool(r.K1), "K2": bool(r.K2),
            })
    df = pd.DataFrame(rows)
    df["beats_p95"] = df.fact_usdt > df.plc_p95
    df["pf_beats_p95"] = df.fact_pf_min > df.plc_pfmin_p95
    df["norm_beats_base"] = df.usdt_norm > df.base_usdt
    df.to_csv(out / "sizing_placebo.csv", index=False)
    pd.set_option("display.width", 320)
    print(f"=== Плацебо сайзинга: {len(df)} узлов, {df.pair.nunique()} пар, {N_DRAWS} перестановок множителей ===")
    print(f"Σ выше p95 перестановок: {int(df.beats_p95.sum())}; мин PF выше p95: {int(df.pf_beats_p95.sum())}; "
          f"Σ/средний множитель выше базы: {int(df.norm_beats_base.sum())}")
    print(f"медиана p-value по Σ {df.p_value.median():.2f}, по мин PF {df.p_value_pf.median():.2f}")
    cols = ["pair", "up", "down", "base_usdt", "fact_usdt", "usdt_norm", "mult_mean", "share_up",
            "plc_p50", "plc_p95", "p_value", "fact_pf_min", "plc_pfmin_p50", "plc_pfmin_p95", "p_value_pf",
            "gate", "K1", "beats_p95", "pf_beats_p95", "norm_beats_base"]
    print("\n--- узлы с гейтом и К1 ---")
    print(df[df.gate & df.K1][cols].sort_values(["pair", "up", "down"]).to_string(index=False))
    print("\n--- сводка по парам (лучший по мин PF узел) ---")
    best = df.sort_values("fact_pf_min", ascending=False).groupby("pair").head(1)
    print(best[cols].sort_values("fact_pf_min", ascending=False).to_string(index=False))
    print(f"\nCSV: {out}/sizing_placebo.csv")


if __name__ == "__main__":
    main()
