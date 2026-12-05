"""
Ветка MACross-2H — плацебо и диагностика ML-точек на чистом стенде (задание ML-retest §4–§5).

Для каждой ML-точки (пара × узел) против контроля «тот же ML-движок, гейт none»:
  1. ПЛАЦЕБО: случайное вето той же доли сделок контроля, что отсёк гейт (по каждому году
     своя доля), 500 розыгрышей → распределение Σ IS и мин PF; где стоит факт (p-value =
     доля розыгрышей с Σ ≥ факта; ниже p50 = «хуже случайного»).
  2. ДИАГНОСТИКА: сделки контроля, отсутствующие в ML-точке, делятся на «заблокированы
     слотом» (вход попадает внутрь открытой ML-сделки) и «отвергнуты вето»; для отвергнутых
     и оставленных — средний профит и доля стопов. После правки тайм-барьера доля «слот»
     должна упасть (ориентир задания: < 10 %).

Критерий информативности (пре-регистрация в задании): Σ IS точки > p95 плацебо И доля
стопов у отвергнутых > доли стопов у оставленных.

ЗАПУСК (VPS-2, docker)
  python3 analytics/runs/_m2h_ml_placebo.py --zips /freqtrade/backtest_results/m2h/m2h \
      --ctrl m2mlp_{pair} --points m2ret_{pair}_{node} --out /freqtrade/analytics/runs/m2h/ml_retest
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
PAIRS: tuple[str, ...] = ("dash", "sol", "xlm", "avax")
NODES: tuple[str, ...] = ("slv06", "slv08", "slv09", "sc10q25", "sc10q40")
N_DRAWS: int = 500


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade (json внутри)."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open"] = pd.to_datetime(t["open_date"])
    t["close"] = pd.to_datetime(t["close_date"])
    return t


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def load_years(zips: Path, cfg: str) -> dict[int, pd.DataFrame]:
    """Сделки по IS-годам; отсутствующий год — пустой df."""
    out = {}
    for y in IS_YEARS:
        z = zips / f"{cfg}_{y}.zip"
        out[y] = trades(z) if z.exists() else pd.DataFrame()
    return out


def placebo(ctrl: dict[int, pd.DataFrame], keep_frac: dict[int, float], rng: np.random.Generator
            ) -> tuple[np.ndarray, np.ndarray]:
    """500 случайных отсевов: по каждому году оставляем долю keep_frac[y] сделок контроля."""
    sums, pfmins = [], []
    for _ in range(N_DRAWS):
        s, pfs = 0.0, []
        for y in IS_YEARS:
            c = ctrl[y]
            if c.empty:
                continue
            k = int(round(len(c) * keep_frac[y]))
            idx = rng.choice(len(c), size=k, replace=False) if k < len(c) else np.arange(len(c))
            v = c.profit_abs.to_numpy(float)[idx]
            s += float(v.sum())
            pfs.append(pf(v))
        sums.append(s)
        pfmins.append(min(pfs) if pfs else float("nan"))
    return np.asarray(sums), np.asarray(pfmins)


def split_missing(c: pd.DataFrame, m: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """(отвергнуты вето, заблокированы слотом, оставлены) — сделки контроля."""
    if c.empty:
        return c, c, c
    in_ml = c.open.isin(set(m.open)) if not m.empty else pd.Series(False, index=c.index)
    miss = c[~in_ml]
    kept = c[in_ml]
    if m.empty:
        return miss, miss.iloc[0:0], kept
    blocked = miss.open.apply(lambda t0: bool(((m.open < t0) & (m.close > t0)).any()))
    return miss[~blocked], miss[blocked], kept


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: плацебо и диагностика ML-точек")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--ctrl", default="m2mlp_{pair}")
    ap.add_argument("--points", default="m2ret_{pair}_{node}")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/ml_retest")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--pairs", default=",".join(PAIRS), help="пары через запятую (нижний регистр в именах конфигов)")
    ap.add_argument("--nodes", default=",".join(NODES), help="узлы через запятую (подставляются в --points)")
    ap.add_argument("--name", default="ml_retest_placebo", help="имя CSV-результата без расширения")
    args = ap.parse_args()
    pairs = [p.strip().lower() for p in args.pairs.split(",") if p.strip()]
    nodes = [n.strip() for n in args.nodes.split(",") if n.strip()]
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    rows = []
    for pair in pairs:
        ctrl = load_years(zips, args.ctrl.format(pair=pair))
        if all(ctrl[y].empty for y in IS_YEARS):
            print(f"{pair.upper()}: нет контроля {args.ctrl.format(pair=pair)} — пропуск")
            continue
        c_sum = sum(float(ctrl[y].profit_abs.sum()) for y in IS_YEARS if not ctrl[y].empty)
        c_n = sum(len(ctrl[y]) for y in IS_YEARS)
        c_pfmin = min(pf(ctrl[y].profit_abs.to_numpy(float)) for y in IS_YEARS if not ctrl[y].empty)
        for node in nodes:
            ml = load_years(zips, args.points.format(pair=pair, node=node))
            if all(ml[y].empty for y in IS_YEARS):
                continue
            keep = {y: (len(ml[y]) / len(ctrl[y]) if len(ctrl[y]) else 1.0) for y in IS_YEARS}
            m_sum = sum(float(ml[y].profit_abs.sum()) for y in IS_YEARS if not ml[y].empty)
            m_n = sum(len(ml[y]) for y in IS_YEARS)
            m_pfmin = min(pf(ml[y].profit_abs.to_numpy(float)) for y in IS_YEARS if not ml[y].empty)
            sums, pfmins = placebo(ctrl, keep, rng)
            p_val = float((sums >= m_sum).mean())
            # диагностика вето/слот
            vet, slot, kept = (pd.concat(x) for x in zip(*[split_missing(ctrl[y], ml[y]) for y in IS_YEARS]))
            rows.append({
                "pair": pair.upper(), "node": node,
                "n_ctrl": c_n, "n_ml": m_n, "keep": round(m_n / c_n, 2) if c_n else np.nan,
                "usdt_ctrl": round(c_sum), "usdt_ml": round(m_sum),
                "delta": round(m_sum - c_sum),
                "plc_p50": round(float(np.median(sums))), "plc_p95": round(float(np.quantile(sums, 0.95))),
                "p_value": round(p_val, 3),
                "pfmin_ctrl": round(c_pfmin, 2), "pfmin_ml": round(m_pfmin, 2),
                "pfmin_plc_p95": round(float(np.nanquantile(pfmins, 0.95)), 2),
                "n_veto": len(vet), "n_slot": len(slot),
                "slot_share": round(len(slot) / max(len(vet) + len(slot), 1), 2),
                "veto_avg": round(float(vet.profit_abs.mean()), 2) if len(vet) else np.nan,
                "kept_avg": round(float(kept.profit_abs.mean()), 2) if len(kept) else np.nan,
                "veto_sl": round(float((vet.exit_reason == "stop_loss").mean()), 2) if len(vet) else np.nan,
                "kept_sl": round(float((kept.exit_reason == "stop_loss").mean()), 2) if len(kept) else np.nan,
            })
    r = pd.DataFrame(rows)
    if r.empty:
        print("нет готовых ML-точек")
        return
    r["beats_p95"] = r.usdt_ml > r.plc_p95
    r["veto_informative"] = r.veto_sl > r.kept_sl
    r["PASS"] = r.beats_p95 & r.veto_informative
    r.to_csv(out / f"{args.name}.csv", index=False)
    cols = ["pair", "node", "keep", "usdt_ctrl", "usdt_ml", "delta", "plc_p50", "plc_p95", "p_value",
            "pfmin_ctrl", "pfmin_ml", "slot_share", "veto_sl", "kept_sl", "PASS"]
    print("=== ML-точки на чистом стенде против контроля gate=none; плацебо 500 случайных вето той же доли ===")
    print(r[cols].to_string(index=False))
    print(f"\nPASS (Σ > p95 плацебо И стопы у отвергнутых > у оставленных): {int(r.PASS.sum())} из {len(r)}")
    print(f"точек ниже p50 плацебо («хуже случайного»): {int((r.p_value > 0.5).sum())} из {len(r)}")
    print(f"медиана доли «слот» среди отсутствующих: {r.slot_share.median():.2f} (ориентир < 0.10)")
    print(f"CSV: {out}/{args.name}.csv")


if __name__ == "__main__":
    main()
