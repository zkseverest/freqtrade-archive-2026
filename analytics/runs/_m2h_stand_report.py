"""
Сводка стенд-батча ветки MACross-2H по годовым zip (журнал §7.2 / §10).

Для каждой пары префикса: N и PF по годам, Σusdt IS (2022–2025), PF min/med IS,
информационные 2021/2026, отметки: money-гейт фабрики (PF ≥ 1.5 в каждом IS-году),
V1-профиль (PF ≥ 1.15 в ≥ 3 IS-годах из имеющихся 4), мощность (мин N/год в IS).
Опционально примешивает колонки референс-CSV (аннотации антифита, числа карты).

ЗАПУСК (VPS-2, docker)
  python3 analytics/runs/_m2h_stand_report.py --zips /work/backtest_results/m2h/m2h \
      --prefix m2o_ --ref /work/runs/m2h/antifit_one/antifit_one_32pairs.csv \
      --out /work/runs/m2h/o1_report.csv
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)


def read(z: Path) -> dict:
    """Итоги одного годового zip: N, PnL, PF."""
    with zipfile.ZipFile(z) as zf:
        js = [x for x in zf.namelist()
              if x.endswith(".json") and "_config" not in x and "meta" not in x]
        s = list(json.loads(zf.read(js[0]))["strategy"].values())[0]
    return {"N": s["total_trades"], "pnl": s["profit_total_abs"],
            "pf": s.get("profit_factor") or 0.0}


def main() -> None:
    ap = argparse.ArgumentParser(description="Сводка стенд-батча MACross-2H")
    ap.add_argument("--zips", required=True)
    ap.add_argument("--prefix", required=True, help="например m2o_ или v0_")
    ap.add_argument("--ref", default="", help="CSV с колонкой pair для примешивания")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    data: dict[str, dict[int, dict]] = defaultdict(dict)
    rx = re.compile(rf"^{re.escape(args.prefix)}([a-z0-9_]+)_(\d{{4}})\.zip$")
    for z in sorted(Path(args.zips).glob(f"{args.prefix}*.zip")):
        m = rx.match(z.name)
        if m is None:
            continue
        data[m.group(1)][int(m.group(2))] = read(z)

    rows: list[dict] = []
    for pk, yrs in sorted(data.items()):
        is_have = [y for y in IS_YEARS if y in yrs]
        pfs = [yrs[y]["pf"] for y in is_have]
        row: dict = {
            "pair": pk.upper(),
            "usdt_is": round(sum(yrs[y]["pnl"] for y in is_have), 1),
            "n_min_y": min((yrs[y]["N"] for y in is_have), default=0),
            "pf_min": round(min(pfs), 2) if pfs else float("nan"),
            "pf_med": round(pd.Series(pfs).median(), 2) if pfs else float("nan"),
            "gate15": "GATE" if pfs and len(pfs) == 4 and min(pfs) >= 1.5 else "-",
            "v1": "V1" if sum(1 for x in pfs if x >= 1.15) >= 3 else "-",
        }
        for y in YEARS:
            row[str(y)] = (f"{yrs[y]['pnl']:+.0f}/{yrs[y]['pf']:.2f}/{yrs[y]['N']}"
                           if y in yrs else "—")
        rows.append(row)
    df = pd.DataFrame(rows).sort_values("usdt_is", ascending=False)

    if args.ref:
        ref = pd.read_csv(args.ref)
        keep = [c for c in ("pair", "cross", "sl", "tp", "hb", "usdt_is", "n_per_year",
                            "skip1", "perm_p90", "p_value") if c in ref.columns]
        ref = ref[keep].rename(columns={"usdt_is": "usdt_is_map"})
        df = df.merge(ref, on="pair", how="left")

    if args.out:
        df.to_csv(args.out, index=False)
    with pd.option_context("display.width", 320, "display.max_columns", 40,
                           "display.max_rows", 40):
        print(df.to_string(index=False))
    print(f"\nпар: {len(df)}; money-гейт PF≥1.5/год: "
          f"{int((df['gate15'] == 'GATE').sum())}; V1-профиль: {int((df['v1'] == 'V1').sum())}")


if __name__ == "__main__":
    main()
