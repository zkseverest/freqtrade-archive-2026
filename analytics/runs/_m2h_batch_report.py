"""
Ветка MACross-2H — сводка одного батча стенда по логам `runs/<batch>/**/<cfg>_<год>.txt`:
на конфиг — N / Σ / PF по годам, Σ IS 2022–2025, мин PF IS, число IS-лет с PF ≥ порога
(money-гейт ветки 1.15, решение 06.09.2026), сделок в год, описание конструкции из конфига.

ЗАПУСК (VPS-2, docker; runs и configs примонтированы в /freqtrade)
  python3 analytics/runs/_m2h_batch_report.py --batch m2ts [--gate 1.15] [--sort usdt_is]
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd

from _m2h_best_table import IS_YEARS, describe, val

YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: сводка батча стенда")
    ap.add_argument("--batch", required=True)
    ap.add_argument("--runs", default="/freqtrade/runs")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/batch_reports")
    ap.add_argument("--gate", type=float, default=1.15)
    ap.add_argument("--sort", default="usdt_is")
    args = ap.parse_args()
    runs, cfgdir, out = Path(args.runs) / args.batch, Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    cells: dict[str, dict] = {}
    for f in runs.glob("**/*.txt"):
        m = re.match(r"(.+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        cfg, year = m.group(1), int(m.group(2))
        t = f.read_text(errors="ignore")
        if "Profit factor" not in t:
            continue
        cells.setdefault(cfg, {})[year] = (val(t, "Total/Daily Avg Trades"), val(t, "Absolute profit"),
                                           val(t, "Profit factor"))
    rows = []
    for cfg, ys in cells.items():
        hit = list(cfgdir.glob(f"**/{cfg}.json"))
        meta = describe(hit[0]) if hit else {}
        row = {"cfg": cfg, "pair": meta.get("pair"), "construct": meta.get("construct")}
        pfs, s, n = [], 0.0, 0
        for y in YEARS:
            if y in ys:
                nn, u, p = ys[y]
                row[str(y)] = f"{u:+.0f}/{p:.2f}/{int(nn or 0)}"
                if y in IS_YEARS:
                    pfs.append(p if p is not None else float("nan"))
                    s += u or 0.0
                    n += int(nn or 0)
            else:
                row[str(y)] = "—"
        row["is_years"] = len(pfs)
        row["usdt_is"] = round(s, 1)
        row["pf_min"] = round(min(pfs), 2) if pfs else None
        row["years_ge_gate"] = int(sum(p >= args.gate for p in pfs))
        row["n_year"] = round(n / 4) if pfs else 0
        rows.append(row)
    r = pd.DataFrame(rows).sort_values(args.sort, ascending=False)
    r.to_csv(out / f"{args.batch}_report.csv", index=False)
    pd.set_option("display.width", 300)
    cols = ["cfg", "pair", "construct", "usdt_is", "pf_min", "years_ge_gate", "n_year"] + [str(y) for y in YEARS]
    print(f"=== батч {args.batch}: {len(r)} конфигов; ячейка года Σ/PF/N ===")
    print(r[cols].to_string(index=False))
    full = r[r.is_years == 4]
    print(f"\nгейт PF ≥ {args.gate} во всех 4 IS-годах: {int((full.years_ge_gate == 4).sum())} из {len(full)}; "
          f"справочно 1.5: {int((full.pf_min >= 1.5).sum())}")
    print(f"CSV: {out}/{args.batch}_report.csv")


if __name__ == "__main__":
    main()
