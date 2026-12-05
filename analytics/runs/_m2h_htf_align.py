"""
Ветка MACross-2H — скрин по сделкам: платят ли кресты ПО направлению старшего тренда лучше,
чем ПРОТИВ него (вопрос пользователя 06.09.2026: «фильтровать старшим трендом направления?»).

Берём сделки контроля стенда (one-версии на прогреве 2400, батч `m2te`, собственный горизонт)
и размечаем каждую по знаку старшего тренда на момент входа:
  · недельный — знак EMA5−EMA20 по закрытиям недель, ПРЕДЫДУЩАЯ закрытая неделя (как
    `vol_state.add_wtrend`); · дневной — то же по дням, предыдущий закрытый день.
«По тренду» = лонг при знаке > 0 или шорт при знаке < 0. Это скрин на подмножествах, НЕ бэктест
жёсткого фильтра: пропуск встречного креста освобождает слот для следующего (§21.3), поэтому
итог фильтра на стенде может отличаться — стенд отдельно.

ЗАПУСК (VPS-2, docker; analytics, backtest_results и data примонтированы)
  python3 analytics/runs/_m2h_htf_align.py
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
PAIRS_OWN: dict[str, int] = {
    "dash": 96, "xlm": 48, "sol": 96, "ltc": 96, "avax": 48,
    "sushi": 96, "ada": 96, "1inch": 96, "aave": 96, "arpa": 48,
}


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if not t.empty:
        t["open"] = pd.to_datetime(t["open_date"], utc=True)
    return t


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def trend_sign(df2h: pd.DataFrame, rule: str) -> pd.Series:
    """Знак EMA5−EMA20 по закрытиям периода `rule` ('W' или 'D'), сдвинутый на один ЗАКРЫТЫЙ
    период и растянутый на бары 2h (без заглядывания)."""
    c = df2h["close"].resample(rule).last().dropna()
    e5, e20 = c.ewm(span=5, adjust=False).mean(), c.ewm(span=20, adjust=False).mean()
    s = np.sign(e5 - e20).shift(1)          # решение по предыдущему закрытому периоду
    # индекс resample — конец периода; состояние действует со следующего бара после закрытия
    s.index = s.index + pd.Timedelta(hours=2) if rule == "D" else s.index + pd.Timedelta(hours=2)
    return s.reindex(df2h.index, method="ffill")


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: сделки по/против старшего тренда")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--data-dir", dest="data_dir", default="/data/binance/futures")
    ap.add_argument("--prefix", default="m2te")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/htf_align")
    args = ap.parse_args()
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    rows: list[dict] = []
    for pair, own in PAIRS_OWN.items():
        df = pd.read_feather(Path(args.data_dir) / f"{pair.upper()}_USDT_USDT-2h-futures.feather")
        df["date"] = pd.to_datetime(df["date"], utc=True)
        df = df.set_index("date").sort_index()
        df = df[~df.index.duplicated(keep="first")]
        signs = {"W": trend_sign(df, "W"), "D": trend_sign(df, "D")}
        parts = []
        for y in YEARS:
            z = zips / f"{args.prefix}_{pair}_b{own:02d}_{y}.zip"
            if z.exists():
                t = trades(z)
                if not t.empty:
                    t["year"] = y
                    parts.append(t)
        if not parts:
            continue
        t = pd.concat(parts, ignore_index=True)
        for tf, s in signs.items():
            sg = s.reindex(t["open"], method="ffill").to_numpy()
            long = ~t["is_short"].astype(bool).to_numpy()
            aligned = ((sg > 0) & long) | ((sg < 0) & ~long)
            for grp, m in (("по тренду", aligned), ("против", ~aligned)):
                sub = t[m]
                is_ = sub[sub.year.isin(IS_YEARS)]
                v = is_.profit_abs.to_numpy(float)
                pfs = [pf(is_[is_.year == y].profit_abs.to_numpy(float)) for y in IS_YEARS if (is_.year == y).any()]
                rows.append({
                    "pair": pair.upper(), "htf": tf, "группа": grp,
                    "n_is": len(is_), "share": round(len(is_) / max(len(t[t.year.isin(IS_YEARS)]), 1), 2),
                    "usdt_is": round(float(v.sum())), "avg": round(float(v.mean()), 2) if len(v) else np.nan,
                    "pf_is": round(pf(v), 2) if len(v) else np.nan,
                    "pf_min_y": round(min(pfs), 2) if pfs else np.nan,
                    "sl_share": round(float((is_.exit_reason == "stop_loss").mean()), 2) if len(is_) else np.nan,
                    "usdt_2021": round(float(sub[sub.year == 2021].profit_abs.sum())),
                    "usdt_2026": round(float(sub[sub.year == 2026].profit_abs.sum())),
                })
    r = pd.DataFrame(rows)
    r.to_csv(out / "htf_align.csv", index=False)
    pd.set_option("display.width", 250)
    for tf, name in (("W", "НЕДЕЛЬНЫЙ тренд (EMA5/20 недель, предыдущая закрытая неделя)"),
                     ("D", "ДНЕВНОЙ тренд (EMA5/20 дней, предыдущий закрытый день)")):
        print(f"=== {name}: сделки контроля IS 2022–2025 по группам ===")
        print(r[r.htf == tf].drop(columns=["htf"]).to_string(index=False))
        a = r[(r.htf == tf) & (r["группа"] == "по тренду")].set_index("pair")
        c = r[(r.htf == tf) & (r["группа"] == "против")].set_index("pair")
        better = int((a.avg > c.avg).sum())
        print(f"пар, где средняя сделка по тренду выше, чем против: {better} из {len(a)}; "
              f"Σ IS по тренду {int(a.usdt_is.sum())} против {int(c.usdt_is.sum())}; "
              f"доля сделок по тренду медиана {a.share.median():.2f}\n")
    print(f"CSV: {out}/htf_align.csv")


if __name__ == "__main__":
    main()
