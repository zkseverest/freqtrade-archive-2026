"""
Ветка MACross-2H v2 — скрин по времени входа (линейка L2e брифа v2): день недели × час входа
по сделкам базы-чемпиона пары, по годам. Задача — увидеть, есть ли устойчивая структура (одни и те
же «плохие» часы/дни ≥ 3 IS-лет и в 2021/2026); конфиг `macross.time_filter` собирается только при
такой структуре. Это скрин на подмножествах, не бэктест фильтра (пропуск входа освобождает слот).

Вход: zip-результаты стенда `<prefix>_<pair>_<year>.zip` (годы 2021–2026).
Выход: `time_screen/<pair>_weekday.csv`, `<pair>_hour.csv`, сводка в stdout: по каждой паре — дни
недели и часы с отрицательной Σ в ≥ 3 IS-годах и их доля сделок; предложение фильтра (или «нет»).

ЗАПУСК (VPS-2, docker)
  python3 analytics/runs/_m2h_time_screen.py --prefix m2rc --pairs dash,avax,xlm --cfg-map "dash=m2rc_m2o_dash,..."
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)
WD: tuple[str, ...] = ("пн", "вт", "ср", "чт", "пт", "сб", "вс")


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if not t.empty:
        t["open"] = pd.to_datetime(t["open_date"], utc=True)
    return t


def load_pair(zips: Path, cfg: str) -> pd.DataFrame:
    """Сделки по всем годам с колонкой year."""
    parts = []
    for y in YEARS:
        z = zips / f"{cfg}_{y}.zip"
        if z.exists():
            t = trades(z)
            if not t.empty:
                t["year"] = y
                parts.append(t)
    return pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()


def table(t: pd.DataFrame, key: str) -> pd.DataFrame:
    """Σ по годам и N для группировки key (weekday или hour)."""
    g = t.groupby([key, "year"]).profit_abs.agg(["sum", "count"]).unstack("year")
    s = g["sum"].reindex(columns=list(YEARS)).round(0)
    n = g["count"].reindex(columns=list(YEARS)).fillna(0).astype(int)
    out = s.copy()
    out.columns = [f"usdt_{y}" for y in YEARS]
    for y in YEARS:
        out[f"n_{y}"] = n[y]
    is_cols = [f"usdt_{y}" for y in IS_YEARS]
    out["neg_is_years"] = (out[is_cols] < 0).sum(axis=1)
    out["usdt_is"] = out[is_cols].sum(axis=1)
    out["share_is"] = (out[[f"n_{y}" for y in IS_YEARS]].sum(axis=1) / max(len(t[t.year.isin(IS_YEARS)]), 1)).round(3)
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: скрин день недели × час входа")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--cfg-map", dest="cfg_map", required=True,
                    help="пара=конфиг через запятую, напр. dash=m2rc_m2o_dash,avax=m2mlp_avax")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/time_screen")
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pd.set_option("display.width", 250)

    summary = []
    for item in args.cfg_map.split(","):
        pair, cfg = item.split("=")
        t = load_pair(zips, cfg.strip())
        if t.empty:
            print(f"{pair}: нет сделок ({cfg})")
            continue
        t["weekday"] = t.open.dt.weekday
        t["hour"] = t.open.dt.hour
        wd = table(t, "weekday")
        hr = table(t, "hour")
        wd.index = [WD[i] for i in wd.index]
        wd.to_csv(out / f"{pair}_weekday.csv")
        hr.to_csv(out / f"{pair}_hour.csv")
        # группа «плохая», если Σ < 0 в ≥ 3 IS-годах И в честных годах 2021+2026 суммарно тоже < 0
        # (бриф v2 L2e: структура должна держаться вне IS; иначе это подбор по 19 группам на пару)
        honest = lambda t_: (t_["usdt_2021"].fillna(0) + t_["usdt_2026"].fillna(0)) < 0  # noqa: E731
        bad_wd = wd[(wd.neg_is_years >= 3) & honest(wd)]
        bad_hr = hr[(hr.neg_is_years >= 3) & honest(hr)]
        # предложение: исключить плохие группы, если их суммарная доля сделок ≤ 30 %
        prop = []
        if len(bad_wd) and bad_wd.share_is.sum() <= 0.3:
            prop.append("weekdays≠" + "/".join(bad_wd.index))
        if len(bad_hr) and bad_hr.share_is.sum() <= 0.3:
            prop.append("hours≠" + "/".join(str(h) for h in bad_hr.index))
        summary.append({"pair": pair.upper(), "n_is": int(len(t[t.year.isin(IS_YEARS)])),
                        "bad_weekdays": "/".join(bad_wd.index) or "—",
                        "bad_wd_share": round(float(bad_wd.share_is.sum()), 2),
                        "bad_wd_usdt_is": int(bad_wd.usdt_is.sum()),
                        "bad_hours": "/".join(str(h) for h in bad_hr.index) or "—",
                        "bad_hr_share": round(float(bad_hr.share_is.sum()), 2),
                        "bad_hr_usdt_is": int(bad_hr.usdt_is.sum()),
                        "предложение": "; ".join(prop) or "нет структуры"})
        print(f"=== {pair.upper()} ({cfg}): день недели, Σ по годам ===")
        print(wd[[f"usdt_{y}" for y in YEARS] + ["neg_is_years", "share_is"]].to_string())
    s = pd.DataFrame(summary)
    s.to_csv(out / "time_screen_summary.csv", index=False)
    print("\n=== СВОДКА: группы с Σ < 0 в ≥ 3 IS-годах ===")
    print(s.to_string(index=False))
    print(f"CSV: {out}")


if __name__ == "__main__":
    main()
