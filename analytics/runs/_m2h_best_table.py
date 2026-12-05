"""
Ветка MACross-2H — сводная таблица ЛУЧШИХ ВАРИАНТОВ по парам (запрос пользователя 05.09.2026).

Собирает ВСЕ прогоны стенда freqtrade всех батчей ночи (`runs/m2*/`), группирует по
паре и конфигу, считает по годам N / USDT / PF и выбирает лучший вариант на пару.

Пара берётся из `pair_whitelist` конфига (имена конфигов неоднородны), конструкция —
из секции `macross`: крест, SL/TP, горизонт в свечах, надстройки (dtrend_gate / sizing /
intra / runner / EmV / ML), прогрев из `startup_candle_count`.

Ранжирование внутри пары — по Σusdt IS 2022–2025 среди вариантов с полными 4 IS-годами.

06.09.2026 — решение пользователя: money-гейт ветки = PF ≥ 1.15 в КАЖДОМ IS-году (было 1.5,
«недостижим на базе»). Порог — аргумент `--gate` (дефолт 1.15); столбец `гейт15` справочно.
Отозванные ML-батчи (§20: m2ml, m2own, m2own2, m2sw) и идущие батчи исключаются `--exclude`.

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_best_table.py --runs /freqtrade/runs --out <dir> [--gate 1.15]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)


def val(text: str, key: str) -> float | None:
    """Значение из рамочной таблицы freqtrade: `│ <key> │ <value> │`."""
    m = re.search(rf"│\s*{re.escape(key)}\s*│\s*([^│]+?)\s*│", text)
    if not m:
        return None
    raw = m.group(1).replace("USDT", "").replace("%", "").strip().split()[0]
    try:
        return float(raw)
    except ValueError:
        return None


def describe(cfg_path: Path) -> dict:
    """Пара и словесное описание конструкции из конфига."""
    try:
        c = json.loads(cfg_path.read_text())
    except Exception:  # noqa: BLE001 — битый/отсутствующий конфиг не должен ронять сводку
        return {}
    m = c.get("macross", {}) or {}
    pair = (c.get("exchange", {}).get("pair_whitelist") or ["?"])[0].split("/")[0]
    base = f"e{m.get('short')}/{m.get('long')} {m.get('sl_mult')}/{m.get('tp_mult')} hb{m.get('max_bars')}"
    add = []
    if m.get("dtrend_gate"):
        add.append(f"dtrend q{m['dtrend_gate'].get('max_q')}")
    if m.get("sizing", {}).get("wtrend"):
        w = m["sizing"]["wtrend"]
        add.append(f"сайзинг {w.get('up')}/{w.get('down')}")
    if m.get("sizing", {}).get("vol"):
        add.append("сайзинг vol")
    if (m.get("intra") or {}).get("enabled"):
        add.append(f"интра k{m['intra'].get('pullback_atr')}/m{m['intra'].get('target_atr')}")
    if m.get("runner_mode"):
        add.append(f"трейл {m.get('runner_mode')} {m.get('runner_trail_atr')}")
    reg = m.get("regime") or c.get("regime")
    if isinstance(reg, dict):
        add.append(f"EmV p{reg.get('threshold', reg.get('p_min', reg.get('min_p', '?')))}")
    if "freqai" in c:
        add.append(f"ML {m.get('gate', '')}")
    return {"pair": pair, "construct": base + (" + " + " + ".join(add) if add else ""),
            "startup": c.get("startup_candle_count"), "overlay": bool(add)}


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: лучшие варианты по парам")
    ap.add_argument("--runs", default="/freqtrade/runs")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/best_table")
    ap.add_argument("--gate", type=float, default=1.15, help="порог PF в каждом IS-году (решение 06.09: 1.15)")
    ap.add_argument("--exclude", default="m2ml,m2own,m2own2,m2sw,m2te",
                    help="батчи, исключаемые из сводки (отозванные ML §20; идущий свип)")
    args = ap.parse_args()
    runs, cfgdir, out = Path(args.runs), Path(args.configs), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    excluded = {b.strip() for b in args.exclude.split(",") if b.strip()}

    rows = []
    n_excl = 0
    for f in runs.glob("m2*/**/*.txt"):
        m = re.match(r"(.+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        batch = f.parts[len(runs.parts)]
        if batch in excluded:
            n_excl += 1
            continue
        cfg, year = m.group(1), int(m.group(2))
        t = f.read_text(errors="ignore")
        if "Profit factor" not in t:
            continue
        rows.append({"cfg": cfg, "batch": batch, "year": year,
                     "n": val(t, "Total/Daily Avg Trades"), "usdt": val(t, "Absolute profit"),
                     "pf": val(t, "Profit factor"),
                     "dd": val(t, "Absolute drawdown")})
    d = pd.DataFrame(rows).drop_duplicates(subset=["cfg", "year"], keep="last")

    meta = {}
    for cfg in d.cfg.unique():
        hit = list(cfgdir.glob(f"**/{cfg}.json"))
        meta[cfg] = describe(hit[0]) if hit else {}
    d["pair"] = d.cfg.map(lambda c: meta.get(c, {}).get("pair"))
    d["construct"] = d.cfg.map(lambda c: meta.get(c, {}).get("construct"))
    d["startup"] = d.cfg.map(lambda c: meta.get(c, {}).get("startup"))
    d["overlay"] = d.cfg.map(lambda c: meta.get(c, {}).get("overlay"))
    d = d[d.pair.notna()]
    d.to_csv(out / "all_runs_by_year.csv", index=False)

    is_ = d[d.year.isin(IS_YEARS)]
    g = (is_.groupby(["pair", "cfg", "construct", "startup", "overlay"], dropna=False)
         .agg(batch=("batch", "first"), years=("year", "nunique"), usdt_is=("usdt", "sum"),
              pf_min=("pf", "min"), pf_med=("pf", "median"), n_is=("n", "sum"), dd_max=("dd", "max"))
         .reset_index())
    g = g[g.years == 4].copy()
    g["n_year"] = (g.n_is / 4).round(0)
    pfy = (is_.pivot_table(index="cfg", columns="year", values="pf", aggfunc="first")
           .reindex(columns=list(IS_YEARS)))
    g["pf_years"] = g.cfg.map(lambda c: "/".join(f"{pfy.loc[c, y]:.2f}" for y in IS_YEARS) if c in pfy.index else "")
    extra = (d[d.year.isin((2021, 2026))]
             .pivot_table(index="cfg", columns="year", values="usdt", aggfunc="sum")
             .rename(columns={2021: "u2021", 2026: "u2026"}).reset_index())
    pf26 = (d[d.year == 2026].set_index("cfg")["pf"].rename("pf2026").reset_index())
    g = g.merge(extra, on="cfg", how="left").merge(pf26, on="cfg", how="left")
    g["гейт"] = g.pf_min.apply(lambda x: "ДА" if x >= args.gate else "")
    g["гейт15"] = g.pf_min.apply(lambda x: "ДА" if x >= 1.5 else "")
    g = g.sort_values(["pair", "usdt_is"], ascending=[True, False])
    g.to_csv(out / "all_variants_is.csv", index=False)

    # head(1), не first(): first() берёт первое НЕпустое значение по каждой колонке и смешивает строки
    best = g.groupby("pair", as_index=False).head(1).sort_values("usdt_is", ascending=False)
    best.to_csv(out / "best_per_pair.csv", index=False)

    pd.set_option("display.width", 300)
    cols = ["pair", "construct", "startup", "batch", "usdt_is", "pf_years", "pf_min", "n_year",
            "dd_max", "u2021", "u2026", "pf2026", "гейт", "гейт15"]
    print(f"=== ЛУЧШИЙ ВАРИАНТ НА ПАРУ (стенд freqtrade, Σusdt IS 2022–2025) — {len(best)} пар ===")
    print(best[cols].to_string(index=False))
    print(f"\nвсего вариантов с полными 4 IS-годами: {len(g)}; прогонов разобрано: {len(d)}; "
          f"исключено файлов батчей {sorted(excluded)}: {n_excl}")

    passed = g[g.pf_min >= args.gate].sort_values("usdt_is", ascending=False)
    print(f"\n=== ПРОШЛИ MONEY-ГЕЙТ PF ≥ {args.gate} В КАЖДОМ IS-ГОДУ: {len(passed)} из {len(g)} "
          f"(пар: {passed.pair.nunique()}; справочно PF ≥ 1.5: {int((g.pf_min >= 1.5).sum())}) ===")
    print(passed[cols].to_string(index=False))
    base_passed = passed[~passed.overlay.astype(bool)]
    print(f"\n=== из них ГОЛАЯ БАЗА (без надстроек): {len(base_passed)} ===")
    print(base_passed[cols].to_string(index=False))
    passed.to_csv(out / f"gate_{str(args.gate).replace('.', '_')}_passed.csv", index=False)
    print(f"\nCSV: {out}")


if __name__ == "__main__":
    main()
