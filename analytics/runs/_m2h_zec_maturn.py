#!/usr/bin/env python3
"""
Выход по слому быстрой EMA после достижения доли тейка — MACross 2h ZEC (задание пользователя 25.09.2026).

Гипотеза: сделка вошла, цена пошла в нашу сторону; когда ход достиг `act` × тейка (например 0.9 × 6 ATR),
взводится механизм: как только быстрая EMA (5) на ЗАКРЫТОМ 2h-баре развернулась против позиции — выход по
открытию следующей свечи. Фильтры по «углу» наклона EMA до слома и после слома. Два режима:
  add  — дополнительный выход: тейк 6 ATR остаётся, слом EMA после взвода закрывает раньше тейка;
  solo — единственный выход по прибыли: тейк снят, после взвода сделку закрывает только слом EMA
         (стоп 3 ATR и тайм-барьер 72 бара остаются — это рамка риска, не выход по прибыли).

Метод этапа 1 — ВХОДЫ ФИКСИРОВАНЫ, пересчитывается только выход:
  (а) носители — сделки из zip прогонов freqtrade (`zcb_A_k4`, `zcb_B_k4`, `zcs_*_k4_s44/46`, база `zbl_k4`),
      деньги в USDT с доливами интра, сайзингом и комиссиями как в прогоне; эффект слота (новые/потерянные
      входы из-за иного времени выхода) здесь НЕ учитывается — он проверяется этапом 2 в движке;
  (б) карта крестов — вход на КАЖДОМ кресте EMA 5/20 (без слота, без интра/сайзинга), исход в ATR входа.

Определения (всё по закрытым 2h-барам, без заглядывания):
  a      — ATR14 сигнального бара (как `_entry_atr` движка: последний бар с date < open_date);
  fav_i  — лучший ход в пользу позиции по high/low закрытых баров сделки до бара i, в ATR;
  g_i    — наклон быстрой EMA на баре i в сторону позиции: d·(ema5_i − ema5_{i−1}) / a, ATR за бар;
           «угол» для наглядности: atan(g) в градусах при соглашении 1 ATR/бар = 45°;
  слом   — бар с g_i < 0 (EMA идёт против позиции); «нога вниз» — непрерывная серия таких баров;
  до     — средний наклон EMA за k баров перед началом ноги (k = 3 → 6 часов), ATR/бар;
  после  — наклон EMA на баре срабатывания (g_i ≤ −θ_после), ATR/бар;
  правило срабатывает на первом закрытом баре i, где fav_i ≥ act·TP, g_i ≤ −θ (при θ = 0: g_i < 0)
  и «до» ноги в [lo, hi); выход — открытие бара i+1.

Семантика тейка/стопа — как в бэктесте движка с `--timeframe-detail 1h`: тейк срабатывает, когда
ОТКРЫТИЕ 1h-свечи за уровнем (custom_exit получает current_rate = open), выход по этому открытию;
стоп — внутрибарово по low/high 1h, цена = уровень стопа или открытие при гэпе; тайм-барьер —
открытие свечи, где возраст ≥ 72 бара 2h.

Запуск (VPS-2, в docker-образе freqtrade):
  docker run --rm --cpus=1 --memory=1500m -v /root/freqtrade-ai:/w -w /w --entrypoint python3 \
    freqtrade-ai-freqtrade-freqai:latest analytics/runs/_m2h_zec_maturn.py --out analytics/runs/m2h/maturn
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
import zipfile
from dataclasses import dataclass, field
from typing import Optional

import numpy as np
import pandas as pd

ROOT = os.environ.get("FT_ROOT", "/w")
sys.path.insert(0, os.path.join(ROOT, "strategies_macross2h"))
from signals._ma_cross_core import atr as ma_atr, cross_dir, moving_average  # noqa: E402

PAIR_FILE = "ZEC_USDT_USDT"
SHORT, LONG, KIND = 5, 20, "ema"
SL_MULT, TP_MULT, MAX_BARS = 3.0, 6.0, 72
FEE = 0.0006
TF2 = pd.Timedelta(hours=2)
TF1 = pd.Timedelta(hours=1)
YEARS = [2022, 2023, 2024, 2025, 2026]

CARRIERS = ["zcb_A_k4", "zcb_B_k4", "zcs_A_k4_s44", "zcs_A_k4_s46", "zcs_B_k4_s44", "zcs_B_k4_s46", "zbl_k4"]
# справочно — конфиги с тейк-трейлом 0.5 (тот же носитель, что k4, плюс «замок» после тейка)
REFERENCE = ["zcb_A_k1", "zcb_B_k1"]


# ─────────────────────────────────────────────────────────────────────────────
# Данные
# ─────────────────────────────────────────────────────────────────────────────
def load_ohlcv(tf: str) -> pd.DataFrame:
    """OHLCV ZEC фьючерс из feather, дата в UTC."""
    path = os.path.join(ROOT, "data", "binance", "futures", f"{PAIR_FILE}-{tf}-futures.feather")
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.sort_values("date").reset_index(drop=True)


def prep_2h(df: pd.DataFrame) -> pd.DataFrame:
    """Индикаторы каркаса бит-в-бит как в движке: EMA 5/20, ATR14 (rolling TR), направление креста."""
    df = df.copy()
    df["ema_s"] = moving_average(df["close"], SHORT, KIND)
    df["ema_l"] = moving_average(df["close"], LONG, KIND)
    df["atr"] = ma_atr(df)
    df["cross_dir"] = cross_dir(df, SHORT, LONG, KIND)
    df["dema"] = df["ema_s"].diff()
    return df


# ─────────────────────────────────────────────────────────────────────────────
# Сделка: путь по закрытым барам
# ─────────────────────────────────────────────────────────────────────────────
@dataclass
class TradePath:
    """Всё, что нужно для пересчёта выхода одной сделки."""
    key: str
    year: int
    d: float                      # +1 лонг, −1 шорт
    open_date: pd.Timestamp
    base: float                   # цена первого входа
    a: float                      # ATR сигнального бара
    # фактический исход
    t_orig: pd.Timestamp
    p_orig: float
    reason: str
    # ордера (для USDT): список (время, сторона входа?, количество, цена)
    orders: list = field(default_factory=list)
    funding: float = 0.0
    profit_abs: float = 0.0
    # закрытые бары сделки i = 0..71 (решение на открытии i+1)
    fav: np.ndarray = None        # ход в пользу по high/low до бара i включительно, ATR
    g: np.ndarray = None          # наклон EMA на баре i в сторону позиции, ATR/бар
    sb: np.ndarray = None         # «до» текущей ноги вниз (NaN, если g_i ≥ 0)
    t_dec: np.ndarray = None      # время решения = open бара i+1
    p_dec: np.ndarray = None      # цена исполнения = open бара i+1


def build_path(key: str, d: float, open_date: pd.Timestamp, base: float, a: float,
               df2: pd.DataFrame, idx2: pd.Index, k_before: int) -> Optional[dict]:
    """Массивы fav/g/sb/t_dec/p_dec по 72 закрытым барам сделки (бар входа = бар с date == open_date)."""
    if open_date not in idx2:
        return None
    i0 = idx2.get_loc(open_date)
    i1 = min(i0 + MAX_BARS, len(df2) - 1)          # последний бар решения — open бара i0+72
    seg = df2.iloc[i0:i1]
    if len(seg) == 0:
        return None
    ext = seg["high"].to_numpy() if d > 0 else seg["low"].to_numpy()
    fav = np.maximum.accumulate(d * (ext - base) / a)
    gall = d * df2["dema"].to_numpy() / a
    g = gall[i0:i1]
    # «до» ноги вниз: среднее g за k баров перед первым баром непрерывной серии g < 0
    sb = np.full(len(g), np.nan)
    for j in range(len(g)):
        gi = i0 + j
        if gall[gi] >= 0 or np.isnan(gall[gi]):
            continue
        s = gi
        while s - 1 >= 0 and gall[s - 1] < 0:
            s -= 1
        lo = max(0, s - k_before)
        sb[j] = float(np.nanmean(gall[lo:s])) if s > lo else np.nan
    t_dec = df2["date"].iloc[i0 + 1:i1 + 1].to_numpy()
    p_dec = df2["open"].iloc[i0 + 1:i1 + 1].to_numpy()
    n = min(len(fav), len(t_dec))
    return dict(fav=fav[:n], g=g[:n], sb=sb[:n], t_dec=pd.to_datetime(t_dec[:n], utc=True), p_dec=p_dec[:n])


def entry_atr(df2: pd.DataFrame, open_date: pd.Timestamp) -> Optional[float]:
    """ATR последнего бара с date < open_date (как `_entry_atr` движка — без заглядывания)."""
    rows = df2.loc[df2["date"] < open_date]
    if rows.empty:
        return None
    v = rows["atr"].iloc[-1]
    return None if pd.isna(v) or v <= 0 else float(v)


# ─────────────────────────────────────────────────────────────────────────────
# Деньги по ордерам
# ─────────────────────────────────────────────────────────────────────────────
def pnl_orders(orders: list, d: float, t_exit: pd.Timestamp, p_exit: float,
               fee_open: float, fee_close: float) -> float:
    """PnL позиции (USDT) по ордерам, исполненным не позже t_exit; остаток закрывается по p_exit.

    Ордер в ту же свечу, что и выход, учитывается: в бэктесте freqtrade корректировка позиции
    (`adjust_trade_position`, долив интра) выполняется в свече ДО проверки выходов."""
    pnl, qty = 0.0, 0.0
    for t, is_entry, amt, price in orders:
        if t > t_exit:
            continue
        if is_entry:
            qty += amt
            pnl += (-amt * price * (1 + fee_open)) if d > 0 else (amt * price * (1 - fee_open))
        else:
            qty -= amt
            pnl += (amt * price * (1 - fee_close)) if d > 0 else (-amt * price * (1 + fee_close))
    if qty > 1e-12:
        pnl += (qty * p_exit * (1 - fee_close)) if d > 0 else (-qty * p_exit * (1 + fee_close))
    return pnl


def load_carrier_trades(name: str, year: int) -> tuple[list, str]:
    """Сделки прогона из zip (`backtest_results/m2h/m2h/<name>_<year>.zip`)."""
    zp = os.path.join(ROOT, "backtest_results", "m2h", "m2h", f"{name}_{year}.zip")
    if not os.path.exists(zp):
        return [], "нет zip"
    z = zipfile.ZipFile(zp)
    js = [n for n in z.namelist() if n.endswith(".json") and not n.endswith("_config.json")]
    data = json.loads(z.read(js[0]))
    strat = list(data["strategy"].keys())[0]
    return data["strategy"][strat]["trades"], strat


# ─────────────────────────────────────────────────────────────────────────────
# Пересчёт выхода
# ─────────────────────────────────────────────────────────────────────────────
@dataclass(frozen=True)
class Variant:
    """Вариант правила."""
    mode: str          # add | solo | fixtp (контроль: фиксированный тейк на уровне act·TP)
    act: float         # доля тейка для взвода
    th_after: float    # порог наклона «после», ATR/бар (0 — любой разворот)
    lo: float          # нижняя граница «до», ATR/бар (−inf — без фильтра)
    hi: float          # верхняя граница «до», ATR/бар (inf — без фильтра)

    @property
    def name(self) -> str:
        f = lambda x: "∞" if math.isinf(x) else f"{x:g}"
        if self.act >= 99:
            return "notp"                     # контроль solo: тейк снят, правило не взводится
        if self.mode == "fixtp":
            return f"fixtp_a{self.act:g}"
        return f"{self.mode}_a{self.act:g}_t{self.th_after:g}_b{f(self.lo)}-{f(self.hi)}"


def first_fire(tp: TradePath, v: Variant) -> int:
    """Индекс первого закрытого бара, на котором срабатывает правило; −1 — нет."""
    m = (tp.fav >= v.act * TP_MULT) & (tp.g < 0) & (tp.g <= -v.th_after)
    if not (math.isinf(v.lo) and v.lo < 0):
        m &= tp.sb >= v.lo
    if not math.isinf(v.hi):
        m &= tp.sb < v.hi
    w = np.flatnonzero(m)
    return int(w[0]) if len(w) else -1


@dataclass
class H1:
    """1h-свечи в numpy (время — int64 нс) для быстрых проходов."""
    t: np.ndarray
    o: np.ndarray
    h: np.ndarray
    l: np.ndarray
    c: np.ndarray

    @classmethod
    def of(cls, df1: pd.DataFrame) -> "H1":
        return cls(df1["date"].dt.tz_convert("UTC").dt.tz_localize(None).to_numpy().astype("datetime64[ns]").astype(np.int64),
                   df1["open"].to_numpy(float), df1["high"].to_numpy(float),
                   df1["low"].to_numpy(float), df1["close"].to_numpy(float))

    def pos(self, t: pd.Timestamp) -> int:
        """Индекс первой свечи с временем ≥ t."""
        return int(np.searchsorted(self.t, t.value, side="left"))


def continue_solo(tp: TradePath, t_from: pd.Timestamp, fire_t: Optional[pd.Timestamp],
                  h1: H1) -> tuple[pd.Timestamp, float, str, bool]:
    """Режим solo после исходного тейка: сделка живёт дальше до слома EMA / тайм-барьера / стопа.

    Порядок внутри 1h-свечи как в freqtrade: custom_exit (слом, тайм-барьер) по открытию — раньше
    стопа (стоп движка у freqtrade типа trailing и проверяется последним). Возвращает
    (время, цена, причина, касалась ли цена уровня доп. входа интра −0.35 ATR — флаг)."""
    stop = tp.base - tp.d * SL_MULT * tp.a
    t_tb = (tp.open_date + MAX_BARS * TF2).value
    intra_lvl = tp.base - tp.d * 0.35 * tp.a
    j0 = h1.pos(t_from)
    t_end = min(t_tb, fire_t.value if fire_t is not None else t_tb)
    j1 = int(np.searchsorted(h1.t, t_end, side="left"))
    seg_l, seg_h, seg_o = h1.l[j0:j1], h1.h[j0:j1], h1.o[j0:j1]
    hit = (seg_l <= stop) if tp.d > 0 else (seg_h >= stop)
    near = (seg_l <= intra_lvl) if tp.d > 0 else (seg_h >= intra_lvl)
    ws = np.flatnonzero(hit)
    if len(ws):
        k = int(ws[0])
        touched = bool(near[:k + 1].any())
        op = float(seg_o[k])
        px = min(op, stop) if tp.d > 0 else max(op, stop)
        return pd.Timestamp(h1.t[j0 + k], tz="UTC"), px, "stop", touched
    touched = bool(near.any())
    if j1 >= len(h1.t):
        return pd.Timestamp(h1.t[-1], tz="UTC"), float(h1.c[-1]), "force_exit", touched
    rsn = "maturn" if (fire_t is not None and fire_t.value <= t_tb) else "time_barrier"
    return pd.Timestamp(h1.t[j1], tz="UTC"), float(h1.o[j1]), rsn, touched


def resolve(tp: TradePath, v: Variant, h1: H1,
            fire_cache: dict) -> tuple[pd.Timestamp, float, str, bool]:
    """Новый выход сделки при варианте v: (время, цена, причина, флаг касания уровня интра)."""
    if v.mode == "fixtp":
        # контроль: тейк на уровне act·TP по открытию 1h-свечи (та же семантика, что у тейка движка)
        lvl = tp.base + tp.d * v.act * TP_MULT * tp.a
        j0, j1 = h1.pos(tp.open_date), h1.pos(tp.t_orig)
        w = np.flatnonzero(tp.d * (h1.o[j0:j1] - lvl) >= 0)
        if len(w):
            k = j0 + int(w[0])
            return pd.Timestamp(h1.t[k], tz="UTC"), float(h1.o[k]), "fixtp", False
        return tp.t_orig, tp.p_orig, tp.reason, False
    key = (v.act, v.th_after, v.lo, v.hi)
    i = fire_cache.get(key)
    if i is None:
        i = first_fire(tp, v)
        fire_cache[key] = i
    fire_t = tp.t_dec[i] if i >= 0 else None
    if fire_t is not None and fire_t < tp.t_orig:
        return fire_t, float(tp.p_dec[i]), "maturn", False
    if v.mode == "solo" and tp.reason == "take_profit":
        return continue_solo(tp, tp.t_orig, fire_t, h1)
    return tp.t_orig, tp.p_orig, tp.reason, False


# ─────────────────────────────────────────────────────────────────────────────
# Сетка
# ─────────────────────────────────────────────────────────────────────────────
def build_grid() -> list[Variant]:
    """Сетка вариантов: режимы × взвод × «после» × диапазон «до» + контроль fixtp."""
    acts = [0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    th_after = [0.0, 0.05, 0.1, 0.15, 0.2, 0.3]
    ranges = [(-math.inf, math.inf), (0.1, math.inf), (0.2, math.inf), (0.3, math.inf),
              (0.4, math.inf), (0.6, math.inf), (-math.inf, 0.2), (-math.inf, 0.3),
              (-math.inf, 0.4), (0.2, 0.4), (0.3, 0.6)]
    out: list[Variant] = []
    for mode in ("add", "solo"):
        for act in acts:
            if mode == "add" and act >= 1.0:
                continue                       # add при взводе 1.0 = исходный тейк
            for th in th_after:
                for lo, hi in ranges:
                    out.append(Variant(mode, act, th, lo, hi))
    for act in [0.5, 0.6, 0.7, 0.8, 0.9]:
        out.append(Variant("fixtp", act, 0.0, -math.inf, math.inf))
    # контроль режима solo: тейк снят, слом EMA не проверяется (сделка живёт до стопа/тайм-барьера)
    out.append(Variant("solo", 99.0, 0.0, -math.inf, math.inf))
    return out


def pf(x: np.ndarray) -> float:
    """Profit factor: сумма прибылей / |сумма убытков|."""
    gp, gl = x[x > 0].sum(), -x[x < 0].sum()
    return float(gp / gl) if gl > 0 else float("inf")


# ─────────────────────────────────────────────────────────────────────────────
# Основная работа
# ─────────────────────────────────────────────────────────────────────────────
def carrier_paths(df2: pd.DataFrame, idx2: pd.Index, k_before: int,
                  names: list[str]) -> tuple[list[TradePath], list[str]]:
    """Пути сделок носителей + проверка реконструкции денег по ордерам."""
    paths: list[TradePath] = []
    notes: list[str] = []
    for name in names:
        for yr in YEARS:
            trades, strat = load_carrier_trades(name, yr)
            if not trades:
                notes.append(f"{name} {yr}: {strat}")
                continue
            err_max = 0.0
            for n_tr, t in enumerate(trades):
                od = pd.Timestamp(t["open_date"]).tz_convert("UTC")
                d = -1.0 if t["is_short"] else 1.0
                ords = []
                for o in t["orders"]:
                    ts = pd.Timestamp(o["order_filled_timestamp"], unit="ms", tz="UTC")
                    ords.append((ts, bool(o["ft_is_entry"]), float(o["amount"]), float(o["safe_price"])))
                entries = [o for o in ords if o[1]]
                base = entries[0][3]
                a = entry_atr(df2, od)
                if a is None:
                    continue
                pth = build_path(f"{name}|{yr}|{n_tr}", d, od, base, a, df2, idx2, k_before)
                if pth is None:
                    continue
                t_close = pd.Timestamp(t["close_date"]).tz_convert("UTC")
                # финальный ордер закрытия (последний в списке) исключаем — его заменяет (t_exit, p_exit)
                ords_nf = ords[:-1] if ords and not ords[-1][1] else ords
                tp = TradePath(key=f"{name}|{yr}|{n_tr}", year=yr, d=d, open_date=od, base=base, a=a,
                               t_orig=t_close, p_orig=float(t["close_rate"]), reason=str(t["exit_reason"]),
                               orders=ords_nf, funding=float(t.get("funding_fees") or 0.0),
                               profit_abs=float(t["profit_abs"]), **pth)
                tp.fee_open, tp.fee_close = float(t["fee_open"]), float(t["fee_close"])
                rec = pnl_orders(tp.orders, d, t_close, tp.p_orig, tp.fee_open, tp.fee_close) + tp.funding
                err_max = max(err_max, abs(rec - tp.profit_abs))
                paths.append(tp)
            notes.append(f"{name} {yr}: сделок {len(trades)}, стратегия {strat}, "
                         f"макс. ошибка реконструкции PnL {err_max:.4f} USDT")
    return paths, notes


def cross_paths(df2: pd.DataFrame, h1: H1, idx2: pd.Index, k_before: int) -> list[TradePath]:
    """Карта крестов: вход на КАЖДОМ кресте (open следующего бара), стоп 3 / тейк 6 ATR / 72 бара."""
    out: list[TradePath] = []
    t_lo, t_hi = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-09-01", tz="UTC")
    cr = df2.index[(df2["cross_dir"] != 0) & df2["atr"].notna()]
    for ci in cr:
        if ci + 1 >= len(df2):
            continue
        od = df2["date"].iloc[ci + 1]
        if not (t_lo <= od < t_hi):
            continue
        d = float(df2["cross_dir"].iloc[ci])
        a = float(df2["atr"].iloc[ci])
        base = float(df2["open"].iloc[ci + 1])
        pth = build_path(f"x|{ci}", d, od, base, a, df2, idx2, k_before)
        if pth is None:
            continue
        # исход исходной конструкции по 1h: тейк по open, стоп внутрибарово, тайм-барьер по open
        stop, tpl = base - d * SL_MULT * a, base + d * TP_MULT * a
        j0, j1 = h1.pos(od), h1.pos(od + MAX_BARS * TF2)
        if j1 >= len(h1.t):
            continue                                   # сделка не успевает завершиться в данных
        o, lo_, hi_ = h1.o[j0:j1], h1.l[j0:j1], h1.h[j0:j1]
        tp_hit = d * (o - tpl) >= 0
        sl_hit = (lo_ <= stop) if d > 0 else (hi_ >= stop)
        # в одной свече тейк по open раньше стопа внутри свечи
        ev = np.flatnonzero(tp_hit | sl_hit)
        if len(ev):
            k = int(ev[0])
            if tp_hit[k]:
                t_e, p_e, rsn = h1.t[j0 + k], float(o[k]), "take_profit"
            else:
                t_e, p_e, rsn = h1.t[j0 + k], (min(float(o[k]), stop) if d > 0 else max(float(o[k]), stop)), "stop"
        else:
            t_e, p_e, rsn = h1.t[j1], float(h1.o[j1]), "time_barrier"
        tp = TradePath(key=f"x|{ci}", year=od.year, d=d, open_date=od, base=base, a=a,
                       t_orig=pd.Timestamp(t_e, tz="UTC"), p_orig=p_e, reason=rsn, **pth)
        out.append(tp)
    return out


def atr_units(tp: TradePath, p_exit: float) -> float:
    """Исход сделки карты в ATR входа за вычетом издержек 0.12 % цены (круг)."""
    return tp.d * (p_exit - tp.base) / tp.a - 0.0012 * tp.base / tp.a


class Acc:
    """Накопитель сумм по ключу (носитель, год, вариант) — без хранения посделочных строк."""

    COLS = ["n", "base", "new", "gp_base", "gl_base", "gp_new", "gl_new", "fired", "changed",
            "intra_touch", "d_pos", "d_neg"]

    def __init__(self) -> None:
        self.d: dict[tuple, np.ndarray] = {}

    def add(self, key: tuple, b: float, n: float, fired: bool, changed: bool, touched: bool) -> None:
        r = self.d.get(key)
        if r is None:
            r = self.d[key] = np.zeros(len(self.COLS))
        dl = n - b
        r += (1, b, n, max(b, 0), max(-b, 0), max(n, 0), max(-n, 0), fired, changed, touched,
              max(dl, 0), max(-dl, 0))

    def frame(self, names: list[str]) -> pd.DataFrame:
        rows = [(*k, *v) for k, v in self.d.items()]
        df = pd.DataFrame(rows, columns=names + self.COLS)
        df["delta"] = df["new"] - df["base"]
        df["pf_base"] = df["gp_base"] / df["gl_base"].replace(0, np.nan)
        df["pf_new"] = df["gp_new"] / df["gl_new"].replace(0, np.nan)
        return df


def turn_events(src: str, plist: list[TradePath], h1: H1) -> list[dict]:
    """События «первый слом EMA после взвода» — для таблицы углов до/после.

    delta_add_atr  — выход на сломе минус исходный выход (если слом раньше исходного выхода, иначе 0);
    delta_solo_atr — режим solo без фильтров (тейк снят, выход на первом сломе после взвода) минус
                     исходный выход; при исходном тейке — продолжение до слома/стопа/тайм-барьера."""
    evs = []
    for tp in plist:
        for act in (0.5, 0.7, 0.9, 1.0):
            ia = np.flatnonzero(tp.fav >= act * TP_MULT)
            if not len(ia):
                continue
            ib = [i for i in range(int(ia[0]), len(tp.g)) if tp.g[i] < 0]
            if not ib:
                continue
            i = ib[0]
            t_turn = tp.t_dec[i]
            p_turn = float(tp.p_dec[i])
            d_turn = tp.d * (p_turn - tp.base) / tp.a
            d_orig = tp.d * (tp.p_orig - tp.base) / tp.a
            t_s, p_s, rsn_s, _ = resolve(tp, Variant("solo", act, 0.0, -math.inf, math.inf), h1, {})
            d_solo = tp.d * (p_s - tp.base) / tp.a - d_orig
            evs.append(dict(src=src, key=tp.key, year=tp.year, act=act, reason=tp.reason,
                            delta_solo_atr=d_solo, solo_reason=rsn_s, solo_changed=bool(t_s != tp.t_orig),
                            bar_act=int(ia[0]), bar_turn=i, turn_before_orig=bool(t_turn < tp.t_orig),
                            before=float(tp.sb[i]), after=float(tp.g[i]),
                            after_next=float(tp.g[i + 1]) if i + 1 < len(tp.g) else np.nan,
                            fav_at_turn=float(tp.fav[i]), fav_max=float(tp.fav.max()),
                            exit_turn_atr=d_turn, exit_orig_atr=d_orig,
                            delta_add_atr=(d_turn - d_orig) if t_turn < tp.t_orig else 0.0))
    return evs


def main() -> None:
    ap = argparse.ArgumentParser(description="Выход по слому быстрой EMA после доли тейка — ZEC 2h")
    ap.add_argument("--out", default="analytics/runs/m2h/maturn")
    ap.add_argument("--k-before", type=int, default=3, help="окно «до», баров 2h")
    args = ap.parse_args()
    out = os.path.join(ROOT, args.out)
    os.makedirs(out, exist_ok=True)

    df2 = prep_2h(load_ohlcv("2h"))
    df1 = load_ohlcv("1h")
    h1 = H1.of(df1)
    idx2 = pd.Index(df2["date"])
    grid = build_grid()
    print(f"вариантов {len(grid)}; 2h {df2['date'].iloc[0]} … {df2['date'].iloc[-1]}; "
          f"1h {df1['date'].iloc[0]} … {df1['date'].iloc[-1]}", flush=True)

    # ── (а) носители ──────────────────────────────────────────────────────────
    paths, notes = carrier_paths(df2, idx2, args.k_before, CARRIERS)
    # проверка семантики тейка: цена выхода = open 1h-свечи закрытия
    tp_chk = [tp for tp in paths if tp.reason == "take_profit"]
    bad = sum(1 for tp in tp_chk
              if abs(float(h1.o[h1.pos(tp.t_orig)]) - tp.p_orig) > 1e-9 or h1.t[h1.pos(tp.t_orig)] != tp.t_orig.value)
    notes.append(f"тейков {len(tp_chk)}, из них цена выхода ≠ open 1h-свечи закрытия: {bad}")
    with open(os.path.join(out, "notes.txt"), "w") as f:
        f.write("\n".join(notes) + "\n")
    print("\n".join(notes), flush=True)

    acc = Acc()
    detail = []                                   # посделочно для ключевых вариантов
    key_variants = {v.name for v in grid if v.th_after == 0.0 and math.isinf(v.lo) and math.isinf(v.hi)}
    for tp in paths:
        name = tp.key.split("|")[0]
        base_pnl = tp.profit_abs
        cache: dict = {}
        for v in grid:
            t_n, p_n, rsn, touched = resolve(tp, v, h1, cache)
            if t_n == tp.t_orig and p_n == tp.p_orig:
                new = base_pnl
            else:
                new = pnl_orders(tp.orders, tp.d, t_n, p_n, tp.fee_open, tp.fee_close) + tp.funding
            acc.add((name, tp.year, v.name), base_pnl, new, rsn in ("maturn", "fixtp"),
                    t_n != tp.t_orig, touched)
            if v.name in key_variants and t_n != tp.t_orig:
                detail.append(dict(carrier=name, year=tp.year, key=tp.key, variant=v.name,
                                   reason_orig=tp.reason, reason_new=rsn, open_date=tp.open_date,
                                   t_orig=tp.t_orig, t_new=t_n, base=base_pnl, new=new,
                                   d=tp.d, fav_max=float(tp.fav.max())))
    agg = acc.frame(["carrier", "year", "variant"])
    agg.to_csv(os.path.join(out, "carrier_year_variant.csv"), index=False)
    pd.DataFrame(detail).to_csv(os.path.join(out, "carrier_changed_trades.csv"), index=False)
    pd.DataFrame([dict(carrier=tp.key.split("|")[0], year=tp.year, key=tp.key, d=tp.d, reason=tp.reason,
                       fav_max=float(tp.fav.max()), profit_abs=tp.profit_abs, open_date=tp.open_date,
                       t_orig=tp.t_orig) for tp in paths]).to_csv(os.path.join(out, "carrier_trades.csv"),
                                                                   index=False)
    print(f"носители: {len(paths)} сделок × {len(grid)} вариантов → carrier_year_variant.csv", flush=True)

    # ── (б) карта крестов ─────────────────────────────────────────────────────
    xp = cross_paths(df2, h1, idx2, args.k_before)
    xacc = Acc()
    for tp in xp:
        base_r = atr_units(tp, tp.p_orig)
        cache = {}
        for v in grid:
            t_n, p_n, rsn, touched = resolve(tp, v, h1, cache)
            xacc.add(("cross", tp.year, v.name), base_r, atr_units(tp, p_n), rsn in ("maturn", "fixtp"),
                     t_n != tp.t_orig, touched)
    xacc.frame(["src", "year", "variant"]).to_csv(os.path.join(out, "cross_year_variant.csv"), index=False)
    pd.DataFrame([dict(key=tp.key, year=tp.year, d=tp.d, reason=tp.reason, base_atr=atr_units(tp, tp.p_orig),
                       fav_max=float(tp.fav.max()), a=tp.a, base=tp.base, open_date=tp.open_date)
                  for tp in xp]).to_csv(os.path.join(out, "cross_trades.csv"), index=False)

    # ── события «слом после взвода» для таблицы углов ─────────────────────────
    evs = turn_events("cross", xp, h1) + turn_events("zbl_k4", [p for p in paths if p.key.startswith("zbl_k4|")], h1)
    for c in ("zcb_A_k4", "zcb_B_k4"):
        evs += turn_events(c, [p for p in paths if p.key.startswith(c + "|")], h1)
    pd.DataFrame(evs).to_csv(os.path.join(out, "turn_events.csv"), index=False)
    print(f"карта крестов: {len(xp)} сделок; событий слома {len(evs)} → turn_events.csv", flush=True)


if __name__ == "__main__":
    main()
