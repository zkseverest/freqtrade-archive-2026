"""
M1b ветки MACross-2H — калибровка «карта эджа → стенд freqtrade».

Разбирает txt-логи батча (`runs/<батч>/m2h/m1b_<пара>_<год>.txt`), достаёт N / профит /
PF и сопоставляет с картой эджа (`top20_2h_usdt_s100x3.csv`). Это НЕ проверка «сошлось ли»:
стенды разные (карта не ограничивает перекрытия позиций, тейк там first-hit внутри бара,
фандинга и проскальзывания нет). Считаются три зарегистрированных в §1 журнала критерия:
  К1 — знак годового PnL совпал ≥ 4 годах из 6 у ≥ 4 пар из 5;
  К2 — ранговая корреляция Спирмена по Σ IS между парами ≥ 0.5;
  К3 — N стенда ≤ N карты в каждой ячейке (превышение = баг движка).

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_m1b_diff.py --runs /freqtrade/runs/m2h1/m2h --out <dir>
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
PAIR_OF: dict[str, str] = {"atom": "ATOM", "dot": "DOT", "xlm": "XLM",
                           "avax": "AVAX", "aave": "AAVE"}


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


def parse_runs(run_dir: Path) -> pd.DataFrame:
    """Годовые метрики стенда из txt-логов батча."""
    rows = []
    for f in sorted(run_dir.glob("m1b_*_*.txt")):
        m = re.match(r"m1b_([a-z0-9]+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        tag, year = m.group(1), int(m.group(2))
        t = f.read_text(errors="ignore")
        rows.append({"pair": PAIR_OF.get(tag, tag.upper()), "year": year,
                     "n": val(t, "Total/Daily Avg Trades") or val(t, "Total trades"),
                     "usdt": val(t, "Absolute profit"),
                     "pf": val(t, "Profit factor")})
    return pd.DataFrame(rows)


def parse_ref(path: Path) -> pd.DataFrame:
    """Карта эджа: ячейки `usdt/PF/N` → длинная таблица."""
    raw = pd.read_csv(path)
    rows = []
    for _, rec in raw.iterrows():
        for y in ("2021", "2022", "2023", "2024", "2025", "2026"):
            cell = str(rec.get(y, "")).strip()
            if not cell or cell in ("—", "nan"):
                continue
            u, p, n = cell.split("/")
            rows.append({"pair": rec["pair"], "year": int(y), "n_map": int(n),
                         "usdt_map": int(float(u)), "pf_map": float(p)})
    return pd.DataFrame(rows)


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    """Ранговая корреляция без scipy."""
    ra = pd.Series(a).rank().to_numpy()
    rb = pd.Series(b).rank().to_numpy()
    return float(np.corrcoef(ra, rb)[0, 1])


def main() -> None:
    ap = argparse.ArgumentParser(description="M1b: калибровка стенда против карты эджа")
    ap.add_argument("--runs", required=True)
    ap.add_argument("--ref", default="/freqtrade/analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/m1b")
    ap.add_argument("--label", default="no_detail")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    got = parse_runs(Path(args.runs))
    ref = parse_ref(Path(args.ref))
    m = ref.merge(got, on=["pair", "year"], how="inner")
    m["sign_ok"] = np.sign(m.usdt) == np.sign(m.usdt_map)
    m["n_ratio"] = (m.n / m.n_map).round(2)
    m.to_csv(out / f"m1b_cells_{args.label}.csv", index=False)

    print(f"=== M1b ({args.label}): ячейки ===")
    print(m[["pair", "year", "n_map", "n", "n_ratio", "usdt_map", "usdt",
             "pf_map", "pf", "sign_ok"]].to_string(index=False))

    # К1 — знак
    by_pair = m.groupby("pair").sign_ok.sum()
    k1_pairs = int((by_pair >= 4).sum())
    print(f"\nК1 знак PnL: пар с ≥4 совпавшими годами — {k1_pairs}/5 "
          f"(по парам: {by_pair.to_dict()}) → {'ПРОЙДЕН' if k1_pairs >= 4 else 'НЕ ПРОЙДЕН'}")

    # К2 — ранги по Σ IS
    agg = (m[m.year.isin(IS_YEARS)].groupby("pair")
           .agg(is_map=("usdt_map", "sum"), is_bt=("usdt", "sum")).reset_index())
    rho = spearman(agg.is_map.to_numpy(float), agg.is_bt.to_numpy(float))
    print(f"\nК2 Спирмен по Σ IS 2022–2025: ρ = {rho:.2f} → "
          f"{'ПРОЙДЕН' if rho >= 0.5 else 'НЕ ПРОЙДЕН'}")
    print(agg.to_string(index=False))

    # К3 — мощность
    over = m[m.n > m.n_map]
    print(f"\nК3 N стенда ≤ N карты: превышений {len(over)} → "
          f"{'ПРОЙДЕН' if len(over) == 0 else 'НЕ ПРОЙДЕН'}")
    if len(over):
        print(over[["pair", "year", "n_map", "n"]].to_string(index=False))
    print(f"\nмедиана N_стенд/N_карта = {m.n_ratio.median():.2f}; "
          f"медиана PF_стенд − PF_карта = {(m.pf - m.pf_map).median():.2f}")
    print(f"CSV: {out}/m1b_cells_{args.label}.csv")


if __name__ == "__main__":
    main()
