#!/usr/bin/env python3
"""
Пре-скрин без ML для EmV («измерить ветер до запуска змея», решение пользователя 2026-08-28).

Вопрос: сосредоточен ли убыток ГОЛОГО креста (база без ML) в крайних состояниях волатильности?
Если нет — детектору EmV на паре нечего гейтить, и строить его незачем.

Вход: сделки баз (`base_trades.jsonl`, извлечены из zip баз на VPS-2: e0a/xvg0/С1),
       данные 4h (feather), CSV детектора пары (для сверки «что реально пометил EmV»).
Признак: `vol_rank` (ранг ATR%-14 за trailing 365 д, определение `vol_state.vol_rank` 1:1),
         берётся на ПОСЛЕДНЕМ ЗАКРЫТОМ баре перед входом (open_date − 4h) — так его видит гейт.
Выход: по паре и по IS-годам — N / PnL / PF по бинам ранга (0–.2 … .8–1), доля убытка в худшем бине,
       Спирмен(PnL, vol_rank), PnL сделок на барах с p>0.6 детектора против остальных.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path("/home/dev/trade")
DATA = ROOT / "user-data-ai" / "data" / "binance" / "futures"
REGIME = ROOT / "user-data-ai" / "configs" / "regime"
ATR_LEN, BARS_PER_DAY = 14, 6
WINDOW_BARS, MIN_BARS = BARS_PER_DAY * 365, BARS_PER_DAY * 90
BINS = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0001]
LABELS = ["0-.2", ".2-.4", ".4-.6", ".6-.8", ".8-1"]
IS_YEARS = {"OP": (2024, 2025)}          # у OP IS = 2024–25 (2023 частичный), остальные 2023–25
DEFAULT_IS = (2023, 2024, 2025)
FEATHER = {"XRP520": "XRP", "1INCH": "1INCH"}
CSV_TAG = {k: f"{k}_A_d30_Em_volrank.csv" for k in
           ("XRP", "XRP520", "AVAX", "OP", "ATOM", "BAND", "DOGE", "FIL", "1INCH")}
CSV_TAG["XLM"] = "A_d30_Em_volrank.csv"


def vol_rank(df: pd.DataFrame) -> pd.Series:
    """Ранг ATR%-14 за trailing 365 дней — копия `vol_state.vol_rank`."""
    tr_ = pd.concat([df["high"] - df["low"], (df["high"] - df["close"].shift()).abs(),
                     (df["low"] - df["close"].shift()).abs()], axis=1).max(axis=1)
    atr_pct = tr_.rolling(ATR_LEN).mean() / df["close"] * 100
    return atr_pct.rolling(WINDOW_BARS, min_periods=MIN_BARS).rank(pct=True)


def pf(x: pd.Series) -> float:
    """Профит-фактор; inf при отсутствии убытков, nan при пустой выборке."""
    if len(x) == 0:
        return float("nan")
    loss = -x[x < 0].sum()
    return float(x[x > 0].sum() / loss) if loss > 0 else float("inf")


def load_trades(path: Path) -> pd.DataFrame:
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    t = pd.DataFrame(rows)
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["year"] = t["open"].dt.year
    return t


def attach_state(t: pd.DataFrame, key: str) -> pd.DataFrame:
    """К каждой сделке — vol_rank и p детектора на последнем закрытом баре перед входом."""
    sym = FEATHER.get(key, key)
    bars = pd.read_feather(DATA / f"{sym}_USDT_USDT-4h-futures.feather")
    bars["date"] = pd.to_datetime(bars["date"], utc=True)
    bars = bars.sort_values("date").reset_index(drop=True)
    bars["vr"] = vol_rank(bars)
    st = bars[["date", "vr"]].copy()
    st["date"] = st["date"] + pd.Timedelta(hours=4)          # ранг бара t виден на входе бара t+1
    out = t.merge(st, left_on="open", right_on="date", how="left").drop(columns=["date"])
    csv = REGIME / CSV_TAG[key]
    if csv.exists():
        det = pd.read_csv(csv)
        det["date"] = pd.to_datetime(det["date"], utc=True) + pd.Timedelta(hours=4)
        out = out.merge(det.rename(columns={"regime_bad_prob": "p"}), left_on="open", right_on="date",
                        how="left").drop(columns=["date"])
    else:
        out["p"] = np.nan
    return out


def summarize(t: pd.DataFrame, key: str) -> tuple[pd.DataFrame, dict]:
    """Таблица по бинам (IS pooled + по годам) и сводные показатели пары."""
    is_years = IS_YEARS.get(key, DEFAULT_IS)
    d = t[t["year"].isin(is_years)].copy()
    d["bin"] = pd.cut(d["vr"], BINS, labels=LABELS, right=False)
    rows = []
    for yr, g in [("IS", d)] + [(str(y), d[d["year"] == y]) for y in is_years]:
        for b in LABELS:
            x = g.loc[g["bin"] == b, "profit_abs"]
            rows.append({"pair": key, "period": yr, "bin": b, "N": len(x), "pnl": round(x.sum(), 1),
                         "pf": round(pf(x), 2), "loss": round(-x[x < 0].sum(), 1)})
    tab = pd.DataFrame(rows)
    loss_total = -d.loc[d["profit_abs"] < 0, "profit_abs"].sum()
    is_tab = tab[tab["period"] == "IS"].set_index("bin")
    worst = is_tab["pnl"].idxmin()
    rho = d[["profit_abs", "vr"]].corr(method="spearman").iloc[0, 1] if d["vr"].notna().sum() > 10 else np.nan
    flagged = d[d["p"] > 0.6]["profit_abs"]
    rest = d[~(d["p"] > 0.6)]["profit_abs"]
    info = {"pair": key, "N_IS": len(d), "pnl_IS": round(d["profit_abs"].sum(), 1), "pf_IS": round(pf(d["profit_abs"]), 2),
            "worst_bin": worst, "worst_bin_pnl": is_tab.loc[worst, "pnl"],
            "worst_bin_loss_share": round(is_tab.loc[worst, "loss"] / loss_total, 2) if loss_total else np.nan,
            "worst_bin_N_share": round(is_tab.loc[worst, "N"] / max(len(d), 1), 2),
            "spearman_pnl_vr": round(rho, 3),
            "flag_N": len(flagged), "flag_pnl": round(flagged.sum(), 1), "flag_pf": round(pf(flagged), 2),
            "rest_pnl": round(rest.sum(), 1), "rest_pf": round(pf(rest), 2),
            "vr_nan": int(d["vr"].isna().sum())}
    return tab, info


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", default=str(ROOT / "analytics/runs/emv_pool/prescreen/base_trades.jsonl"))
    ap.add_argument("--out", default=str(ROOT / "analytics/runs/emv_pool/prescreen"))
    args = ap.parse_args()
    t = load_trades(Path(args.trades))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    tabs, infos = [], []
    for key in ["XLM", "OP", "ATOM", "XRP", "XRP520", "AVAX", "DOGE", "BAND", "FIL", "1INCH"]:
        tk = t[t["key"] == key]
        if tk.empty:
            continue
        tk = attach_state(tk, key)
        tab, info = summarize(tk, key)
        tabs.append(tab)
        infos.append(info)
    pd.concat(tabs).to_csv(out / "bins.csv", index=False)
    pd.DataFrame(infos).to_csv(out / "summary.csv", index=False)
    pd.set_option("display.width", 220)
    print(pd.DataFrame(infos).to_string(index=False))
    print()
    piv = pd.concat(tabs)
    piv = piv[piv["period"] == "IS"].pivot(index="pair", columns="bin", values="pf")[LABELS]
    print("PF по бинам vol_rank, IS pooled:")
    print(piv.to_string())
    piv2 = pd.concat(tabs)
    piv2 = piv2[piv2["period"] == "IS"].pivot(index="pair", columns="bin", values="pnl")[LABELS]
    print("\nPnL по бинам vol_rank, IS pooled:")
    print(piv2.to_string())


if __name__ == "__main__":
    main()
