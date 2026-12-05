"""
Ветка MACross-2H — сводка свипа тайм-барьера (батч `m2te`): 10 one-версий × горизонты
{6, 12, 18, 24 свечей 2h = 12/24/36/48 ч} + собственный горизонт версии (48 или 96 свечей)
как контроль на прогреве 2400.

По каждой паре × горизонту: N, Σ, PF по годам 2021–2026; Σ IS 2022–2025, мин PF IS, число
IS-лет с PF ≥ 1.5 (money-гейт фабрики = 4 из 4), доля выходов по тайм-барьеру.

ЗАПУСК (VPS-2, docker)
  python3 analytics/runs/_m2h_te_report.py --zips /freqtrade/backtest_results/m2h/m2h \
      --out /freqtrade/analytics/runs/m2h/te_sweep
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
PAIRS_OWN: dict[str, int] = {
    "dash": 96, "xlm": 48, "sol": 96, "ltc": 96, "avax": 48,
    "sushi": 96, "ada": 96, "1inch": 96, "aave": 96, "arpa": 48,
}
SWEEP: tuple[int, ...] = (6, 12, 18, 24)


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade (json внутри)."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    return pd.DataFrame(list(d["strategy"].values())[0]["trades"])


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: сводка свипа тайм-барьера")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--prefix", default="m2te")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/te_sweep")
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    for pair, own in PAIRS_OWN.items():
        for h in SWEEP + (own,):
            cfg = f"{args.prefix}_{pair}_b{h:02d}"
            row: dict = {"pair": pair.upper(), "bars": h, "hours": h * 2, "own": h == own}
            is_sum, pfs, n_is, n_time, n_all = 0.0, [], 0, 0, 0
            for y in YEARS:
                z = zips / f"{cfg}_{y}.zip"
                if not z.exists():
                    row[str(y)] = "—"
                    continue
                t = trades(z)
                if t.empty:
                    row[str(y)] = "0"
                    continue
                v = t.profit_abs.to_numpy(float)
                p = pf(v)
                row[str(y)] = f"{v.sum():+.0f}/{p:.2f}/{len(t)}"
                n_all += len(t)
                n_time += int((t.exit_reason == "time_barrier").sum())
                if y in IS_YEARS:
                    is_sum += float(v.sum())
                    pfs.append(p)
                    n_is += len(t)
            row["usdt_is"] = round(is_sum, 1)
            row["pf_min_is"] = round(min(pfs), 2) if pfs else np.nan
            # money-гейт ветки: PF ≥ 1.15 в каждом IS-году (решение пользователя 06.09.2026; было 1.5)
            row["years_ge_1_15"] = int(sum(p >= 1.15 for p in pfs))
            row["years_ge_1_5"] = int(sum(p >= 1.5 for p in pfs))
            row["n_is_per_year"] = round(n_is / 4) if pfs else 0
            row["time_exit_share"] = round(n_time / n_all, 2) if n_all else np.nan
            rows.append(row)
    r = pd.DataFrame(rows)
    r.to_csv(out / "te_sweep_report.csv", index=False)
    pd.set_option("display.width", 300)
    cols = ["pair", "bars", "hours", "own", "usdt_is", "pf_min_is", "years_ge_1_15", "years_ge_1_5",
            "n_is_per_year", "time_exit_share"] + [str(y) for y in YEARS]
    print("=== Свип тайм-барьера, one-версии, прогрев 2400, DETAIL=1h; ячейка года: Σusdt/PF/N ===")
    print(r[cols].to_string(index=False))
    gate = r[r.years_ge_1_15 == 4]
    print(f"\nmoney-гейт PF ≥ 1.15 в каждом IS-году (решение 06.09): {len(gate)} из {len(r)}"
          + (": " + ", ".join(f"{a} b{b}" for a, b in zip(gate.pair, gate.bars)) if len(gate) else ""))
    gate15 = r[r.years_ge_1_5 == 4]
    print(f"справочно PF ≥ 1.5 в каждом году: {len(gate15)} из {len(r)}"
          + (": " + ", ".join(f"{a} b{b}" for a, b in zip(gate15.pair, gate15.bars)) if len(gate15) else ""))
    best = r.sort_values("usdt_is", ascending=False).groupby("pair").head(1)
    print("лучший горизонт по Σ IS на пару: " + ", ".join(
        f"{a} b{b}{' (свой)' if o else ''}" for a, b, o in zip(best.pair, best.bars, best.own)))
    print(f"CSV: {out}/te_sweep_report.csv")


if __name__ == "__main__":
    main()
