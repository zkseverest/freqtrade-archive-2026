"""
M1a ветки MACross-2H — репликация карты эджа и USDT-пересчёта из §24.3 StackVsPair.

ЗАЧЕМ. Паспорт §0 журнала `MACross_2h_Research.md` = файл
`analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv`, посчитанный 02.09.2026 ad-hoc-кодом,
который в репозиторий не попал. Прежде чем строить на этих числах ветку, нужно убедиться,
что они воспроизводятся из данных и метки — иначе непонятно, что именно валидируется.

ЧТО СЧИТАЕТСЯ. Для пары и её версии (крест, sl/tp в ATR, горизонт в СУТКАХ):
  · исход каждого креста в R — метка `ma_cross_outcome` (та же, что в `_stk_edge_map.py`:
    вход open[t+1], ATR14 бара сигнала t, издержки 0.12 % round-trip);
  · пересчёт в USDT по формуле журнала §24.3: PnL = R × 300 × sl_mult × ATR14[t] / цена;
  · по годам: N, ΣUSDT, PF(USDT) — ровно те три поля, что стоят в ячейках CSV.

«Цена» в формуле журнала не уточнена — считаются ОБА кандидата (close сигнального бара и
open бара входа), совпавший с CSV фиксируется в журнале. Это идентификация из двух явных
вариантов, а не подгонка: критерий — точное совпадение всех ячеек, а не близость.

ЗАПУСК (только VPS-2)
  python3 analytics/runs/_m2h_repro.py --data-dir /root/freqtrade-ai/data/binance/futures \
      --ref analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv --out analytics/runs/m2h/m1a
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from signals._ma_cross_core import atr as ma_atr  # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as outcome_compute  # noqa: E402

BARS_PER_DAY: dict[str, int] = {"2h": 12, "4h": 6}
STAKE_X_LEV: float = 300.0          # стейк 100 USDT × плечо 3 (§24.3)

# 5 контрольных пар M1a (разные кресты) — версии из паспорта §0
CONTROL: list[dict] = [
    {"pair": "ATOM", "short": 5, "long": 20, "sl": 2.5, "tp": 5.0, "hd": 8},
    {"pair": "DOT", "short": 5, "long": 20, "sl": 1.5, "tp": 6.0, "hd": 8},
    {"pair": "XLM", "short": 10, "long": 50, "sl": 2.0, "tp": 6.0, "hd": 8},
    {"pair": "AVAX", "short": 8, "long": 34, "sl": 2.0, "tp": 6.0, "hd": 8},
    {"pair": "AAVE", "short": 20, "long": 100, "sl": 0.75, "tp": 6.0, "hd": 8},
]


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку значений."""
    pos, neg = float(np.sum(x[x > 0])), float(-np.sum(x[x < 0]))
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def load(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    """Feather пары на TF: индекс date, дедуп, сортировка."""
    p = data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather"
    if not p.exists():
        return pd.DataFrame()
    df = pd.read_feather(p).set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def one(df: pd.DataFrame, spec: dict, tf: str, price: str) -> pd.DataFrame:
    """Годовая таблица N/ΣUSDT/PF для одной версии пары; `price` = 'close' | 'open_next'."""
    r = outcome_compute(df, horizon=spec["hd"] * BARS_PER_DAY[tf],
                        sl_mult=spec["sl"], tp_mult=spec["tp"], cost_frac=0.0012,
                        short=spec["short"], long=spec["long"], kind="ema")
    a = ma_atr(df)
    base = df["close"] if price == "close" else df["open"].shift(-1)
    # риск в долях цены → деньги: R × (стейк×плечо) × sl_mult × ATR14[t] / цена
    usdt = r * STAKE_X_LEV * spec["sl"] * (a / base)
    ev = usdt[(r != 0) & r.notna() & usdt.notna()]
    out = []
    for y, g in ev.groupby(ev.index.year):
        v = g.to_numpy(float)
        out.append({"pair": spec["pair"], "year": int(y), "n": len(v),
                    "usdt": round(float(v.sum())), "pf": round(pf(v), 2)})
    return pd.DataFrame(out)


def parse_ref(path: Path) -> pd.DataFrame:
    """Референс-CSV → длинная таблица pair/year/n/usdt/pf (ячейки вида '+465/1.23/258')."""
    raw = pd.read_csv(path)
    rows = []
    for _, rec in raw.iterrows():
        for y in ("2021", "2022", "2023", "2024", "2025", "2026"):
            cell = str(rec.get(y, "")).strip()
            if not cell or cell in ("—", "nan"):
                continue
            u, p, n = cell.split("/")
            rows.append({"pair": rec["pair"], "year": int(y), "n": int(n),
                         "usdt": int(float(u)), "pf": float(p)})
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description="M1a: репликация карты эджа 2h (§24.3)")
    ap.add_argument("--data-dir", dest="data_dir",
                    default="/root/freqtrade-ai/data/binance/futures")
    ap.add_argument("--ref", default=str(_ROOT / "analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv"))
    ap.add_argument("--tf", default="2h")
    ap.add_argument("--out", default=str(_ROOT / "analytics/runs/m2h/m1a"))
    args = ap.parse_args()

    data_dir, out = Path(args.data_dir), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    ref = parse_ref(Path(args.ref))

    for price in ("close", "open_next"):
        parts = []
        for spec in CONTROL:
            df = load(data_dir, spec["pair"], args.tf)
            if df.empty:
                print(f"{spec['pair']}: нет данных — пропуск", flush=True)
                continue
            parts.append(one(df, spec, args.tf, price))
        got = pd.concat(parts, ignore_index=True)
        got.to_csv(out / f"m1a_{price}.csv", index=False)

        m = ref.merge(got, on=["pair", "year"], how="left", suffixes=("_ref", "_got"))
        m["d_n"] = m["n_got"] - m["n_ref"]
        m["d_usdt"] = m["usdt_got"] - m["usdt_ref"]
        m["d_pf"] = (m["pf_got"] - m["pf_ref"]).round(3)
        m["ok"] = (m.d_n == 0) & (m.d_usdt.abs() <= 1) & (m.d_pf.abs() <= 0.01)
        m.to_csv(out / f"m1a_diff_{price}.csv", index=False)
        ok_no26 = m[m.year != 2026]
        print(f"\n=== цена входа = {price} ===")
        print(f"совпало ячеек: {int(m.ok.sum())}/{len(m)} "
              f"(без 2026: {int(ok_no26.ok.sum())}/{len(ok_no26)})")
        print(m[["pair", "year", "n_ref", "n_got", "usdt_ref", "usdt_got",
                 "pf_ref", "pf_got", "ok"]].to_string(index=False))
    print(f"\nCSV: {out}")


if __name__ == "__main__":
    main()
