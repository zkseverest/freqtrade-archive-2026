#!/usr/bin/env python3
"""
ICI — шаг 0b: предварительная диверсификация с MACross (bot34 / bot35) и MR (K2·388 + ATR %, bot43 c1)
по результатам ступени 0 (журнал ICI_Research.md §3b). Без стопов: доходность события ICI = ход за 24 бара (48 ч)
× ATR % − издержки, стейк 100 × плечо 3; день учёта — закрытие окна (дата триггера + 48 ч).

Вход: events.csv ступени 0; zip-файлы бэктестов freqtrade MACross (`m2h/<cfg>_<год>.zip`, веса bot34 как в v4p)
и MR (`mr/v3fin_k2x3_atrpf04.zip`, `mr/s3fin_c1_p{1,2,3}.zip`). Выход: markdown-таблицы корреляций и просадок.
"""
from __future__ import annotations

import argparse
import json
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

BOT34 = {"v2l_bnb_wa": 0.816, "v2l_dash_wa": 0.45, "v2l_iota_atr20": 1.123, "v2l_xlm_time": 1.189, "v2l_eth_dq75": 1.632, "v2l_ltc_i035m20": 0.79}
BOT35 = {k: 1.0 for k in ["v2b_dash_prev", "v2b_iota_r1", "v2b_avax_r1", "v2b_ltc_r2", "v2b_dot_r1", "v2b_xlm_prev", "v2b_bnb_r2", "v2b_sol_prev", "v2b_1inch_r1"]}
YEARS = [2022, 2023, 2024, 2025, 2026]
PRIMARY = ["S1_peak_fail", "S1_peak_fail_b2", "S2_ma_pullback", "S3_flag_k4", "S4a_hook_pivot", "S4b_hook_break", "S5_rsi_pb",
           "S6_inside_sq", "S7_fvg", "S7_ob", "S8_swing"]
STAKE, LEV = 100.0, 3.0


def ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None)


def trades_zip(zp: Path) -> List[Dict]:
    """Сделки из zip бэктеста freqtrade: пара, открытие, закрытие, PnL USDT."""
    z = zipfile.ZipFile(zp)
    n = next(x for x in z.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x)
    st = next(iter(json.loads(z.read(n))["strategy"].values()))
    return [{"p": t["pair"].split("/")[0], "o": ts(t["open_date"]), "c": ts(t["close_date"]), "pnl": float(t["profit_abs"])} for t in st["trades"]]


def load_m2h(d: Path, spec: Dict[str, float]) -> List[Dict]:
    out = []
    for cfg, mult in spec.items():
        for y in YEARS:
            f = d / f"{cfg}_{y}.zip"
            if not f.exists():
                continue
            for t in trades_zip(f):
                if t["o"].year == y:
                    t["pnl"] *= mult
                    out.append(t)
    return out


def daily_from_trades(tr: List[Dict]) -> pd.Series:
    d = defaultdict(float)
    for t in tr:
        d[t["c"].date()] += t["pnl"]
    return pd.Series(d).sort_index()


def daily_from_events(ev: pd.DataFrame) -> pd.Series:
    """Дневной PnL прокси ICI: (ход 48 ч в ATR × ATR % − издержки) × стейк × плечо, день = закрытие окна."""
    ret = ev["fwd24"] * ev["atr_pct"] - 0.0012
    pnl = ret * STAKE * LEV
    day = (pd.to_datetime(ev["date"]) + timedelta(hours=48)).dt.date
    return pnl.groupby(day).sum().sort_index()


def maxdd(e: np.ndarray) -> float:
    pk, dd = 0.0, 0.0
    for x in e:
        pk = max(pk, x)
        dd = max(dd, pk - x)
    return dd


def stats(a: pd.Series, b: pd.Series, cal: pd.DatetimeIndex) -> Dict[str, float]:
    """Корреляции и просадки суммы двух дневных рядов на календаре cal."""
    A = a.reindex(cal.date, fill_value=0.0).to_numpy()
    B = b.reindex(cal.date, fill_value=0.0).to_numpy()
    wk = pd.DataFrame({"a": A, "b": B}, index=cal).resample("W").sum()
    both = (A < 0) & (B < 0)
    out = {
        "rho_day": float(np.corrcoef(A, B)[0, 1]) if A.std() > 0 and B.std() > 0 else np.nan,
        "rho_week": float(wk["a"].corr(wk["b"])),
        "p_b_loss": float((B < 0).mean()),
        "p_b_loss_given_a_loss": float(both.sum() / max(1, (A < 0).sum())),
        "sum_a": float(A.sum()), "sum_b": float(B.sum()),
        "dd_a": maxdd(np.cumsum(A)), "dd_b": maxdd(np.cumsum(B)), "dd_sum": maxdd(np.cumsum(A + B)),
    }
    out["dd_ratio"] = out["dd_sum"] / max(1e-9, out["dd_a"] + out["dd_b"])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True)
    ap.add_argument("--m2h", required=True)
    ap.add_argument("--mr", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--regime", default="ema50_200")
    a = ap.parse_args()
    ev = pd.read_csv(a.events)
    ev = ev[ev["regime"] == a.regime]
    m2h, mr = Path(a.m2h), Path(a.mr)
    others = {
        "bot34 (MACross 2h)": daily_from_trades(load_m2h(m2h, BOT34)),
        "bot35 (MACross 2h)": daily_from_trades(load_m2h(m2h, BOT35)),
        "MR K2·388+ATR% (bot42-тип)": daily_from_trades(trades_zip(mr / "v3fin_k2x3_atrpf04.zip")),
        "MR bot43 c1 (ML-шорт)": daily_from_trades(sum((trades_zip(mr / f"s3fin_c1_p{i}.zip") for i in (1, 2, 3)), [])),
    }
    periods = {"IS 2022–2025": pd.date_range("2022-01-01", "2025-12-31", freq="D"), "2026": pd.date_range("2026-01-01", "2026-09-29", freq="D")}
    md = ["# ICI шаг 0b — предварительная диверсификация (без стопов; доходность события = ход 48 ч × ATR % − издержки; стейк 100 × плечо 3)\n",
          f"События ICI: режим {a.regime}; ряды MACross / MR — сделки бэктестов (PnL USDT по дате закрытия). "
          "ρ — Пирсон дневного / недельного PnL; P(B<0 | A<0) — доля убыточных дней B среди убыточных дней A (ICI) против базовой доли P(B<0); "
          "DD — максимальная просадка накопленного PnL; DD_sum / (DD_A + DD_B) < 1 — просадки не складываются.\n"]
    for per, cal in periods.items():
        md.append(f"## {per}\n")
        md.append("| ICI сетап · сторона | N | Σ ICI | контрагент | Σ B | ρ день | ρ неделя | P(B<0) | P(B<0 \\| ICI<0) | DD ICI | DD B | DD сумма | DD_sum/(DD_A+DD_B) |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for setup in PRIMARY:
            for side in ("long", "short", "both"):
                sub = ev[(ev["setup"] == setup)] if side == "both" else ev[(ev["setup"] == setup) & (ev["side"] == side)]
                sub = sub[pd.to_datetime(sub["date"]).dt.year.isin([d.year for d in cal[[0, -1]]] if per == "2026" else [2022, 2023, 2024, 2025])]
                if len(sub) < 20:
                    continue
                s_ici = daily_from_events(sub)
                for name, s_b in others.items():
                    st = stats(s_ici, s_b, cal)
                    md.append(f"| {setup} · {side} | {len(sub)} | {st['sum_a']:+.0f} | {name} | {st['sum_b']:+.0f} | {st['rho_day']:+.2f} | {st['rho_week']:+.2f} | "
                              f"{st['p_b_loss']:.2f} | {st['p_b_loss_given_a_loss']:.2f} | {st['dd_a']:.0f} | {st['dd_b']:.0f} | {st['dd_sum']:.0f} | {st['dd_ratio']:.2f} |")
        md.append("")
    Path(a.out).write_text("\n".join(md), encoding="utf-8")
    print(f"записано {a.out}")


if __name__ == "__main__":
    main()
