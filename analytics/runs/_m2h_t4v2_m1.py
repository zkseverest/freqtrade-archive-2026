#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 v2 §11.2 (решение пользователя 19.10.2026) — блок M, шаг M1 «метка MAE ↔ деньги без ML» на OP
и ОБЩИЕ помощники для M2–M4 (импортируются из `_m2h_t4v2_m2.py` / `_m3.py` / `_m4.py`; движки, генераторы и цепочки не трогаются).

Каркас «чемпион» OP: EMA 10/40, стоп 3 ATR, тейк 6 ATR (ATR14 бара креста, `signals._ma_cross_core.atr` движка), тайм-барьер 48 баров 2h,
вход по open бара после креста, одна позиция, издержки 0.12 %, исполнение внутри бара — по 1h (`--timeframe-detail 1h`).

M1. Сделки базы `t4v2r_op_base_{2023..2026}` (zip). Для каждой сделки:
  • R = profit_abs / (amount × 3·ATR бара креста) — с комиссиями и фандингом, как в zip; тип выхода (тейк / стоп / барьер; force_exit — к барьеру);
  • истинный MAE на H ∈ {6, 8, 12, 18, 24, 36} баров 2h — формула метки лаборатории `ma_cross_quality(mode="mae")`: вход open[t+1],
    окно t+1 … t+H по high / low 2h, ÷ ATR бара креста, ≥ 0, clip 8 (голова движка `&-mae` = −этого значения, паритет бит-в-бит);
  • MAE «по исполнению» — максимальный ход против позиции от входа до ФАКТИЧЕСКОГО выхода сделки (по 1h-свечам: полные свечи до свечи
    выхода + цена выхода; на свече стопа экстремум за стопом не считается), в ATR бара креста, без клипа (правило «стоп/тейк метки =
    стоп/тейк исполнения», `feedback_label_execution_barriers`).
  Таблицы: ρ Спирмена (MAE, R) по годам и IS; квинтили MAE (границы — по IS 2023–2025, те же границы на 2026): N, R ср, PF (USDT zip),
  доли тейк / стоп / барьер. Выход: `<out>/m1_trades.csv`, `m1_rho.csv`, `m1_quint.csv` + печать markdown.

ПОМОЩНИКИ (M2–M4): `Mkt` — данные 2h / 1h, ATR, крест; `sim_trade` — офлайн-копия исполнения движка `MACrossBaseline_2h` при
`--timeframe-detail 1h` (тейк и тайм-барьер — в `custom_exit` по open 1h-свечи, стоп — внутри 1h-свечи по low / high, цена стопа = стоп,
если свеча целиком за стопом — open, как `_get_close_rate_for_stoploss` freqtrade); `year_run` — режим одной позиции по году прогона
(входы с креста ≥ 1 января — `trade_from`, запрет входа на баре выхода — `confirm_trade_entry`, force_exit в конце окна);
`zip_trades` — сделки zip. Фандинг симулятор не считает (в zip он есть — в сверке показан отдельно).

ЗАПУСК (только VPS-2, docker):
  docker run --rm -v /root/freqtrade-ai:/w -e PYTHONPATH=/w/analytics:/w:/w/strategies_macross2h --entrypoint python \
      freqtrade-ai-freqtrade-freqai:latest /w/analytics/runs/_m2h_t4v2_m1.py [--check]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(os.environ.get("FT_ROOT", "/w"))
# signals движка — первыми: в analytics/signals лежит другая копия `_ma_cross_core.py` (md5 отличается)
sys.path.insert(0, str(ROOT / "strategies_macross2h"))
for _k in [k for k in list(sys.modules) if k == "signals" or k.startswith("signals.")]:
    del sys.modules[_k]
from signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

PAIR = "OP"
DATA = ROOT / "data/binance/futures"
ZDIR = ROOT / "backtest_results/m2h/m2h"
OUT = ROOT / "analytics/runs/m2h/t4v2/m"
SHORT, LONG, KIND = 10, 40, "ema"
SL, TP, HB = 3.0, 6.0, 48
COST = 0.0012
STAKE_X_LEV = 300.0
CLIP = 8.0
H_LIST: tuple[int, ...] = (6, 8, 12, 18, 24, 36)
YEARS: tuple[int, ...] = (2023, 2024, 2025, 2026)
IS_BASE: tuple[int, ...] = (2023, 2024, 2025)
MS_H: int = 3_600_000
BASE_CFG = "t4v2r_op_base"
# конец окна прогона: у t4v2r_* 2026 = январь–сентябрь, у v1 (`t4p*`) 2026 = январь–август
END_2026: dict[str, str] = {"t4v2r": "2026-10-01", "t4p": "2026-09-01"}


def ms(ts: str) -> int:
    """Дата UTC → миллисекунды."""
    return int(pd.Timestamp(ts, tz="UTC").value // 1_000_000)


def as_ms(s: pd.Series) -> np.ndarray:
    """Колонка дат → мс без зависимости от единицы datetime64 (pandas 3 хранит ms / us / ns — память bot42)."""
    return ((s - pd.Timestamp("1970-01-01", tz="UTC")) // pd.Timedelta(milliseconds=1)).to_numpy(np.int64)


def year_bounds(y: int, family: str = "t4v2r") -> tuple[int, int]:
    """(начало, конец) окна прогона года в мс: 1 января → 1 января следующего (2026 — по семейству конфигов)."""
    end = END_2026[family] if y == 2026 else f"{y + 1}-01-01"
    return ms(f"{y}-01-01"), ms(end)


def exit_group(reason: str) -> str:
    """Тип выхода: тейк / стоп / барьер (force_exit в конце окна — к барьеру)."""
    if reason == "take_profit":
        return "tp"
    if "stop" in reason:
        return "sl"
    return "to"


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку значений."""
    x = np.asarray(x, float)
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def rho(a: np.ndarray, b: np.ndarray) -> float:
    """ρ Спирмена (NaN при < 5 точках)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    m = np.isfinite(a) & np.isfinite(b)
    return float(spearmanr(a[m], b[m])[0]) if m.sum() >= 5 else float("nan")


@dataclass
class Trade:
    """Сделка симулятора (или zip): крест t, направление, вход / выход (мс), цена выхода, причина, R, USDT, MAE / MFE по исполнению (ATR)."""
    t: int
    d: float
    o: int
    c: int
    px: float
    reason: str
    R: float
    usdt: float
    mae_x: float
    mfe_x: float


class Mkt:
    """Данные OP 2h / 1h, ATR14 и крест каркаса (формулы движка)."""

    def __init__(self, pair: str = PAIR) -> None:
        d2 = pd.read_feather(DATA / f"{pair}_USDT_USDT-2h-futures.feather")
        d2["date"] = pd.to_datetime(d2["date"], utc=True)
        d2 = d2.drop_duplicates("date").sort_values("date").reset_index(drop=True)
        d1 = pd.read_feather(DATA / f"{pair}_USDT_USDT-1h-futures.feather")
        d1["date"] = pd.to_datetime(d1["date"], utc=True)
        d1 = d1.drop_duplicates("date").sort_values("date").reset_index(drop=True)
        self.d2, self.d1 = d2, d1
        self.t2 = as_ms(d2["date"])
        self.o2, self.h2 = d2["open"].to_numpy(float), d2["high"].to_numpy(float)
        self.l2, self.c2 = d2["low"].to_numpy(float), d2["close"].to_numpy(float)
        self.a = ma_atr(d2).to_numpy(float)
        self.cd = cross_dir(d2, SHORT, LONG, KIND).to_numpy(float)
        self.t1 = as_ms(d1["date"])
        self.o1, self.h1 = d1["open"].to_numpy(float), d1["high"].to_numpy(float)
        self.l1, self.c1 = d1["low"].to_numpy(float), d1["close"].to_numpy(float)
        n = len(d2)
        self.ev = np.flatnonzero((self.cd != 0) & np.isfinite(self.a) & (self.a > 0))
        self.ev = self.ev[self.ev < n - 1]
        self.years = d2["date"].dt.year.to_numpy()
        self._cache: dict[tuple[int, Optional[int]], Trade] = {}
        self._elig: dict[tuple[int, str], list[int]] = {}

    def t_of_entry(self, open_ms: int) -> int:
        """Крест-бар t по времени входа сделки (вход = open бара t+1)."""
        i = int(np.searchsorted(self.t2, open_ms))
        if i >= len(self.t2) or self.t2[i] != open_ms:
            raise ValueError(f"вход {open_ms} не на границе 2h-бара")
        return i - 1

    def mae_fixed(self, t: int, H: int) -> float:
        """Истинный MAE метки лаборатории (`ma_cross_quality`, mode mae): окно t+1 … t+H 2h, ÷ ATR[t], ≥ 0, clip 8; хвост без окна → NaN."""
        n = len(self.o2)
        if t >= n - H - 1:
            return float("nan")
        d, A, e = self.cd[t], self.a[t], self.o2[t + 1]
        if d > 0:
            v = (e - self.l2[t + 1: t + 1 + H].min()) / A
        else:
            v = (self.h2[t + 1: t + 1 + H].max() - e) / A
        return float(np.clip(max(v, 0.0), 0.0, CLIP))

    def mfe_fixed(self, t: int, H: int) -> float:
        """Истинный MFE на H баров 2h (та же формула, сторона по направлению креста), clip 8."""
        n = len(self.o2)
        if t >= n - H - 1:
            return float("nan")
        d, A, e = self.cd[t], self.a[t], self.o2[t + 1]
        if d > 0:
            v = (self.h2[t + 1: t + 1 + H].max() - e) / A
        else:
            v = (e - self.l2[t + 1: t + 1 + H].min()) / A
        return float(np.clip(max(v, 0.0), 0.0, CLIP))

    def excursion_exec(self, t: int, d: float, open_ms: int, close_ms: int, px: float) -> tuple[float, float]:
        """MAE / MFE «по исполнению» в ATR[t]: полные 1h-свечи [вход, выход) + цена выхода; ≥ 0."""
        e, A = self.o2[t + 1], self.a[t]
        k0, k1 = int(np.searchsorted(self.t1, open_ms)), int(np.searchsorted(self.t1, close_ms))
        hi = self.h1[k0:k1].max() if k1 > k0 else -np.inf
        lo = self.l1[k0:k1].min() if k1 > k0 else np.inf
        hi, lo = max(hi, px), min(lo, px)
        if d > 0:
            return max((e - lo) / A, 0.0), max((hi - e) / A, 0.0)
        return max((hi - e) / A, 0.0), max((e - lo) / A, 0.0)

    def sim_trade(self, t: int, end_ms: Optional[int] = None) -> Trade:
        """Сделка с креста t по правилам движка при detail 1h; `end_ms` — конец окна прогона (force_exit по close последней свечи)."""
        key = (t, end_ms)
        if key in self._cache:
            return self._cache[key]
        d, A = self.cd[t], self.a[t]
        E, entry = int(self.t2[t + 1]), self.o2[t + 1]
        stop = entry - d * SL * A
        k0 = int(np.searchsorted(self.t1, E))
        if k0 >= len(self.t1) or self.t1[k0] != E:
            raise ValueError(f"нет 1h-свечи входа {E}")
        px, reason, c_ms = float("nan"), "", E
        k = k0
        while True:
            if k >= len(self.t1):                         # данные кончились — как force_exit
                px, reason, c_ms = self.c1[k - 1], "force_exit", int(self.t1[k - 1]) + MS_H
                break
            tau = int(self.t1[k])
            if end_ms is not None and tau >= end_ms:
                px, reason, c_ms = self.c1[k - 1], "force_exit", tau
                break
            o, h, lo = self.o1[k], self.h1[k], self.l1[k]
            if k > k0:                                    # custom_exit по open 1h-свечи (на свече входа open = цене входа)
                if d * (o - entry) >= TP * A:
                    px, reason, c_ms = o, "take_profit", tau
                    break
                if tau - E >= HB * 2 * MS_H:
                    px, reason, c_ms = o, "time_barrier", tau
                    break
            if d > 0 and lo <= stop:
                px, reason, c_ms = (o if h < stop else stop), "stop_loss", tau
                break
            if d < 0 and h >= stop:
                px, reason, c_ms = (o if lo > stop else stop), "stop_loss", tau
                break
            k += 1
        R = d * (px - entry) / (SL * A) - COST * entry / (SL * A)
        usdt = R * STAKE_X_LEV * SL * A / self.c2[t]
        mae_x, mfe_x = self.excursion_exec(t, d, E, c_ms, px)
        tr = Trade(t, d, E, c_ms, float(px), reason, float(R), float(usdt), float(mae_x), float(mfe_x))
        self._cache[key] = tr
        return tr

    def year_run(self, y: int, veto: Optional[Callable[[int], bool]] = None, family: str = "t4v2r") -> list[Trade]:
        """Режим одной позиции за год прогона: крест-бар ≥ 1 января (`trade_from`), вход < конца окна, вход запрещён, пока выход ≥ бара входа."""
        s, e = year_bounds(y, family)
        key = (y, family)
        if key not in self._elig:                         # допустимые кресты года — один раз (плацебо M2 зовёт year_run тысячи раз)
            self._elig[key] = [int(t) for t in self.ev if self.t2[t] >= s and self.t2[t + 1] < e]
        out: list[Trade] = []
        last = -1
        for t in self._elig[key]:
            if self.t2[t + 1] <= last:
                continue
            if veto is not None and veto(int(t)):
                continue
            tr = self.sim_trade(int(t))
            if tr.c >= e:
                tr = self.sim_trade(int(t), e)
            out.append(tr)
            last = tr.c
        return out


def zip_trades(cfg: str, y: int) -> list[dict]:
    """Сделки `<cfg>_<год>.zip`: вход / выход (мс), шорт, цены, amount, profit_abs, фандинг, причина."""
    z = ZDIR / f"{cfg}_{y}.zip"
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [{"o": int(t["open_timestamp"]), "c": int(t["close_timestamp"]), "s": bool(t["is_short"]),
             "open_rate": float(t["open_rate"]), "close_rate": float(t["close_rate"]), "amount": float(t["amount"]),
             "p": float(t["profit_abs"]), "fund": float(t.get("funding_fees") or 0.0), "x": t.get("exit_reason", "")}
            for s in d["strategy"].values() for t in s["trades"]]


def zip_frame(mk: Mkt, cfg: str, years: tuple[int, ...]) -> pd.DataFrame:
    """Сделки zip по годам с крест-баром, R, NATR входа, MAE / MFE по исполнению (1h) и истинным MAE / MFE на H."""
    rows = []
    for y in years:
        for z in zip_trades(cfg, y):
            t = mk.t_of_entry(z["o"])
            d = -1.0 if z["s"] else 1.0
            if mk.cd[t] != d:
                raise ValueError(f"{cfg} {y}: вход {z['o']} — направление креста {mk.cd[t]} ≠ сделке")
            A = mk.a[t]
            mae_x, mfe_x = mk.excursion_exec(t, d, z["o"], z["c"], z["close_rate"])
            r = {"year": y, "t": t, "o": z["o"], "c": z["c"], "d": d, "reason": z["x"], "grp": exit_group(z["x"]),
                 "usdt": z["p"], "fund": z["fund"], "R": z["p"] / (z["amount"] * SL * A), "natr": A / mk.c2[t],
                 "atr_zip": abs(z["open_rate"] - z["close_rate"]) / SL if "stop" in z["x"] else np.nan,
                 "atr": A, "entry_dev": z["open_rate"] / mk.o2[t + 1] - 1.0,
                 "mae_x": mae_x, "mfe_x": mfe_x,
                 "month": pd.Timestamp(z["o"], unit="ms", tz="UTC").strftime("%Y-%m")}
            for H in H_LIST:
                r[f"mae{H}"] = mk.mae_fixed(t, H)
            r["mfe48"] = mk.mfe_fixed(t, HB)
            rows.append(r)
    return pd.DataFrame(rows)


def check_sim(mk: Mkt, cfg: str = BASE_CFG, family: str = "t4v2r") -> pd.DataFrame:
    """Сверка симулятора с zip по годам: N, Σ USDT, совпавшие входы, совпадение причины и Σ |ΔUSDT| по совпавшим."""
    rows = []
    for y in YEARS:
        Z = zip_trades(cfg, y)
        S = mk.year_run(y, family=family)
        zk = {(z["o"], z["s"]): z for z in Z}
        sk = {(s.o, s.d < 0): s for s in S}
        both = [k for k in zk if k in sk]
        same_x = sum(exit_group(zk[k]["x"]) == exit_group(sk[k].reason) for k in both)
        same_c = sum(zk[k]["c"] == sk[k].c for k in both)
        dU = [abs(zk[k]["p"] - zk[k]["fund"] - sk[k].usdt) for k in both]
        rows.append({"year": y, "N_zip": len(Z), "N_sim": len(S), "match": len(both), "same_exit": same_x, "same_close": same_c,
                     "S_zip": round(sum(z["p"] for z in Z), 1), "fund_zip": round(sum(z["fund"] for z in Z), 1),
                     "S_sim": round(sum(s.usdt for s in S), 1), "max_dU": round(max(dU) if dU else 0, 2),
                     "mean_dU": round(float(np.mean(dU)) if dU else 0, 3)})
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description="M1: метка MAE ↔ деньги без ML (OP)")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--check", action="store_true", help="только сверка симулятора с zip базы")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    mk = Mkt()
    chk = check_sim(mk)
    print("### Сверка симулятора (1h, правила движка) с zip `t4v2r_op_base`\n")
    print(chk.to_markdown(index=False))
    chk.to_csv(out / "m1_simcheck.csv", index=False)
    if a.check:
        return

    T = zip_frame(mk, BASE_CFG, YEARS)
    T.to_csv(out / "m1_trades.csv", index=False)
    print(f"\nсделок базы: {len(T)}; |open_rate zip / open[t+1] − 1| макс {T.entry_dev.abs().max():.2e}; "
          f"ATR по стопам zip / ATR данных − 1: макс {np.nanmax(np.abs(T.atr_zip / T.atr - 1)):.2e}")

    labels = [f"mae{H}" for H in H_LIST] + ["mae_x"]
    names = {f"mae{H}": f"H{H}" for H in H_LIST} | {"mae_x": "по исполнению"}
    # ── ρ Спирмена (MAE, R) по годам
    rr = []
    for lab in labels:
        r = {"MAE": names[lab]}
        for y in YEARS:
            g = T[T.year == y]
            r[str(y)] = round(rho(g[lab], g.R), 3)
        g = T[T.year.isin(IS_BASE)]
        r["IS 2023–25"] = round(rho(g[lab], g.R), 3)
        r["N IS / 2026"] = f"{len(g)} / {int((T.year == 2026).sum())}"
        rr.append(r)
    RH = pd.DataFrame(rr)
    RH.to_csv(out / "m1_rho.csv", index=False)
    print("\n### M1. ρ Спирмена (истинный MAE, R сделки базы)\n")
    print(RH.to_markdown(index=False))

    # ── квинтили MAE: границы по IS 2023–2025, те же границы на 2026
    qrows = []
    IS = T[T.year.isin(IS_BASE)]
    for lab in labels:
        edges = np.quantile(IS[lab].dropna(), [0.2, 0.4, 0.6, 0.8])
        for win, g in (("IS 2023–25", IS), ("2026", T[T.year == 2026])):
            q = np.searchsorted(edges, g[lab].to_numpy(float), side="right") + 1
            for k in range(1, 6):
                s = g[q == k]
                qrows.append({"MAE": names[lab], "окно": win, "Q": k,
                              "граница ≤": round(float(edges[k - 1]), 2) if k < 5 else np.inf,
                              "N": len(s), "R ср": round(float(s.R.mean()), 3) if len(s) else np.nan,
                              "PF": round(pf(s.usdt.to_numpy()), 2) if len(s) else np.nan,
                              "Σ USDT": round(float(s.usdt.sum()), 0),
                              "тейк": round(float((s.grp == "tp").mean()), 2) if len(s) else np.nan,
                              "стоп": round(float((s.grp == "sl").mean()), 2) if len(s) else np.nan,
                              "барьер": round(float((s.grp == "to").mean()), 2) if len(s) else np.nan})
    Q = pd.DataFrame(qrows)
    Q.to_csv(out / "m1_quint.csv", index=False)
    print("\n### M1. Квинтили MAE (границы по IS 2023–2025)\n")
    print(Q.to_markdown(index=False))


if __name__ == "__main__":
    main()
