#!/usr/bin/env python3
"""Копия `gc_idx.py` (фабрика Grid_1h4h_P5, блок X, бриф §2.6, 26.10.2026) = `analytics/runs/crypto_index/idx_core.py` без изменений (ядро Crypto Index не правится);
пути — через окружение (W / IDX_OUT / IDX_DATA), в стенде Grid части 5: W=/home/dev/trade, IDX_OUT=/home/dev/trade/runs/crypto_index/out (только чтение).
Ниже — описание оригинала без изменений.

Ядро индексов криптовалют — единая точка истины: состав, схемы весов, ребалансировка, расчёт уровня.

Методология (общепринятая практика индексов CoinDesk 20 / Bloomberg Galaxy Crypto / S&P Crypto):
- уровень считается методом делителя: на дату ребалансировки веса w_i переводятся в количества
  q_i = w_i · L / P_i по ценам ПОСЛЕДНЕГО закрытого бара перед ребалансировкой (без заглядывания);
  между ребалансировками L_t = Σ q_i · P_i,t (пассивный портфель «купил и держишь»);
- схемы весов: `ew` — равные; `cap` — капитализация (цена × оборотное предложение; предложение — снимок
  CoinGecko 26.10.2026, постоянное во времени → смещение, см. журнал) с ограничением 30 % на крупнейшего
  и 20 % на остальных (правило CoinDesk 20), избыток перераспределяется пропорционально; `liq` —
  ликвидность (оборот в USDT за 30 дней до ребалансировки) с теми же ограничениями;
- ребалансировка весов — ежемесячно (первый бар месяца 00:00 UTC); пересмотр состава динамических
  индексов (TOP10L) — ежеквартально по обороту за 90 дней с буфером: действующий участник остаётся,
  пока его ранг ≤ 12;
- право на включение: данные есть на дату ребалансировки и история ≥ 90 дней (пары, чья история
  начинается с общего старта данных 2020-12-01, считаются «давно торгуемыми»); при остановке данных
  цена участника замораживается до следующей ребалансировки, затем он выбывает;
- цены — закрытия 1h perp Binance (USDT-M), оборот ≈ volume × close.

Файл используется стендом (idx_build.py и аналитическими скриптами фабрики); расчёты — только ВПС2.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field

import numpy as np
import pandas as pd

W = os.environ.get("W", "/w")
DATA_DIR = os.environ.get("IDX_DATA", f"{W}/data/binance/futures")
OUT = os.environ.get("IDX_OUT", f"{W}/runs/crypto_index/out")
SUPPLY_CSV = os.environ.get("IDX_SUPPLY", f"{W}/runs/crypto_index/data/coingecko_markets_2026-10-26.csv")

GLOBAL_START = pd.Timestamp("2020-12-01", tz="UTC")   # общий старт скачанных данных
BASE_DATE = pd.Timestamp("2021-01-01", tz="UTC")      # первая ребалансировка, уровень = BASE_LEVEL
BASE_LEVEL = 1000.0
MIN_HISTORY_DAYS = 90
CAP_MAX = 0.30          # ограничение веса крупнейшего участника (CoinDesk 20)
CAP_OTHER = 0.20        # ограничение веса остальных
LIQ_WINDOW_H = 30 * 24  # окно оборота для схемы liq
RECON_WINDOW_H = 90 * 24  # окно оборота для пересмотра состава TOP10L
MIN_LIQ_HOURS = 20 * 24   # минимум данных в окне оборота
YEARS = [2022, 2023, 2024, 2025, 2026]

# Пул: все пары с 1h perp на ВПС2 (37). Стейблкоины, обёртки, RWA-токены в пул не входят по построению.
POOL: list[str] = [
    "1000SHIB", "1INCH", "AAVE", "ADA", "ARPA", "ATOM", "AVAX", "BAND", "BCH", "BNB", "BTC", "DASH", "DOGE",
    "DOT", "EGLD", "ENJ", "ETH", "FIL", "HBAR", "IOTA", "LINK", "LTC", "NEAR", "OP", "POL", "QTUM", "SOL",
    "SUI", "SUSHI", "TAO", "TON", "TRX", "UNI", "XLM", "XMR", "XRP", "ZEC",
]

# Статические составы (участник входит, когда проходит правило 90 дней истории).
UNIVERSES: dict[str, list[str]] = {
    # мажоры
    "MAJ": ["BTC", "ETH"],
    # топ-10 по капитализации на 26.10.2026 (CoinGecko) без стейблкоинов (USDT/USDC/USDS/USDe/DAI/USD1),
    # RWA (FIGR_HELOC), биржевых токенов без perp (WBT, LEO) и HYPE (нет данных Binance perp в проекте)
    "TOP10": ["BTC", "ETH", "BNB", "XRP", "SOL", "TRX", "ZEC", "DOGE", "XMR", "LINK"],
    # экосистемы / платформы смарт-контрактов без BTC (интерес к блокчейнам, а не к BTC как активу)
    "ECO": ["ETH", "BNB", "SOL", "ADA", "AVAX", "DOT", "TRX", "NEAR", "ATOM", "HBAR", "EGLD", "OP", "SUI", "TON", "POL"],
    # широта альткоинов: весь пул без BTC и ETH
    "ALT": [p for p in POOL if p not in ("BTC", "ETH")],
    # секторы
    "DEFI": ["UNI", "AAVE", "LINK", "1INCH", "SUSHI", "BAND"],
    "PAY": ["XRP", "LTC", "BCH", "XLM", "DASH", "XMR", "ZEC", "DOGE"],
}
# Динамические составы: топ-n по обороту за 90 дней, пересмотр ежеквартально, буфер по рангу.
DYNAMIC: dict[str, dict] = {
    "TOP10L": {"pool": POOL, "n": 10, "buffer": 12},
}
SCHEMES: tuple[str, ...] = ("ew", "cap", "liq")

# Соответствие символов CoinGecko → пара в данных Binance.
_CG_SYMBOL_MAP = {"SHIB": "1000SHIB", "GRAM": "TON"}


@dataclass
class Panel:
    """Панель 1h по парам: закрытия, оборот (USDT), фандинг; границы данных."""
    close: pd.DataFrame
    quote: pd.DataFrame
    funding: pd.DataFrame
    first: pd.Series
    last: pd.Series
    grid: pd.DatetimeIndex = field(default_factory=lambda: pd.DatetimeIndex([], tz="UTC"))


def pair_file(pair: str, kind: str = "futures", tf: str = "1h") -> str:
    """Путь к feather-файлу пары (kind: futures | funding_rate | mark)."""
    return f"{DATA_DIR}/{pair}_USDT_USDT-{tf}-{kind}.feather"


def load_ohlcv(pair: str) -> pd.DataFrame:
    """OHLCV 1h perp пары, индекс — date (UTC), плюс оборот quote ≈ volume × close."""
    df = pd.read_feather(pair_file(pair))
    df = df.sort_values("date").drop_duplicates("date").set_index("date")
    if df.index.tz is None:
        df.index = df.index.tz_localize("UTC")
    df["quote"] = df["volume"] * df["close"]
    return df[["open", "high", "low", "close", "volume", "quote"]]


def load_funding(pair: str, grid: pd.DatetimeIndex) -> pd.Series:
    """Ставка фандинга пары на сетке 1h (ffill между выплатами; до первой выплаты — NaN)."""
    path = pair_file(pair, "funding_rate")
    if not os.path.exists(path):
        return pd.Series(np.nan, index=grid, name=pair)
    f = pd.read_feather(path)
    col = "open" if "open" in f.columns else [c for c in f.columns if c != "date"][0]
    s = f.sort_values("date").drop_duplicates("date").set_index("date")[col].astype(float)
    if s.index.tz is None:
        s.index = s.index.tz_localize("UTC")
    return s.reindex(grid, method="ffill").rename(pair)


def load_supply(path: str = SUPPLY_CSV) -> dict[str, float]:
    """Оборотное предложение по парам из снимка CoinGecko (для 1000SHIB — предложение SHIB / 1000).

    При дублях символа берётся запись с лучшим рангом капитализации.
    """
    df = pd.read_csv(path)
    df["rank"] = pd.to_numeric(df["rank"], errors="coerce").fillna(10**9)
    df = df.sort_values("rank")
    out: dict[str, float] = {}
    for _, r in df.iterrows():
        sym = str(r["symbol"]).upper()
        pair = _CG_SYMBOL_MAP.get(sym, sym)
        if pair not in POOL or pair in out:
            continue
        sup = float(r["circulating_supply"]) if pd.notna(r["circulating_supply"]) else np.nan
        if pair == "1000SHIB":
            sup = sup / 1000.0
        if np.isfinite(sup) and sup > 0:
            out[pair] = sup
    return out


def load_panel(pairs: list[str] | None = None, with_funding: bool = True) -> Panel:
    """Собрать панель 1h по парам на общей сетке от GLOBAL_START до последнего бара."""
    pairs = list(pairs or POOL)
    raw = {p: load_ohlcv(p) for p in pairs}
    first = pd.Series({p: raw[p].index.min() for p in pairs})
    last = pd.Series({p: raw[p].index.max() for p in pairs})
    grid = pd.date_range(GLOBAL_START, last.max(), freq="h", tz="UTC")
    close = pd.DataFrame({p: raw[p]["close"].reindex(grid) for p in pairs})
    quote = pd.DataFrame({p: raw[p]["quote"].reindex(grid) for p in pairs})
    funding = pd.DataFrame({p: load_funding(p, grid) for p in pairs}) if with_funding else pd.DataFrame(index=grid)
    return Panel(close=close, quote=quote, funding=funding, first=first, last=last, grid=grid)


def rebalance_dates(grid: pd.DatetimeIndex, start: pd.Timestamp = BASE_DATE) -> list[pd.Timestamp]:
    """Даты ребалансировки: первый бар каждого месяца (00:00 UTC) от start до конца сетки."""
    months = pd.date_range(start, grid[-1], freq="MS")
    return [m for m in months if m in grid]


def is_reconstitution(date: pd.Timestamp) -> bool:
    """Квартальный пересмотр состава: январь, апрель, июль, октябрь."""
    return date.month in (1, 4, 7, 10)


def eligible(panel: Panel, members: list[str], date: pd.Timestamp) -> list[str]:
    """Участники, имеющие право на включение на дату ребалансировки.

    Правило: история ≥ MIN_HISTORY_DAYS (или данные с общего старта), данные есть на дату и цена
    последнего закрытого бара перед датой известна.
    """
    cutoff = max(GLOBAL_START, date - pd.Timedelta(days=MIN_HISTORY_DAYS))
    prev = date - pd.Timedelta(hours=1)
    out = []
    for p in members:
        if p not in panel.close.columns:
            continue
        if panel.first[p] <= cutoff and panel.last[p] >= date and pd.notna(panel.close.at[prev, p]):
            out.append(p)
    return out


def apply_caps(raw: pd.Series, cap_max: float = CAP_MAX, cap_other: float = CAP_OTHER) -> pd.Series:
    """Ограничение весов: крупнейший по сырому весу ≤ cap_max, остальные ≤ cap_other; избыток
    перераспределяется пропорционально свободным участникам (итеративно). Если ограничения
    невыполнимы при данном числе участников (мало участников) — веса без ограничений.
    """
    w = raw.astype(float).clip(lower=0)
    w = w / w.sum()
    n = len(w)
    if n <= 1 or cap_max + (n - 1) * cap_other < 1 - 1e-9:
        return w
    caps = pd.Series(cap_other, index=w.index)
    caps[w.idxmax()] = cap_max
    for _ in range(100):
        over = w > caps + 1e-12
        if not over.any():
            break
        excess = float((w[over] - caps[over]).sum())
        w[over] = caps[over]
        free = ~over
        if w[free].sum() <= 0:
            break
        w[free] = w[free] + excess * w[free] / w[free].sum()
    return w


def scheme_weights(panel: Panel, members: list[str], date: pd.Timestamp, scheme: str,
                   supply: dict[str, float]) -> tuple[pd.Series, pd.Series]:
    """Веса участников по схеме на дату ребалансировки (по данным до date − 1h).

    Возвращает (веса, базовая величина схемы: капитализация / оборот / 1).
    """
    prev = date - pd.Timedelta(hours=1)
    if scheme == "ew":
        base = pd.Series(1.0, index=members)
    elif scheme == "cap":
        base = pd.Series({p: supply.get(p, np.nan) * panel.close.at[prev, p] for p in members}).dropna()
    elif scheme == "liq":
        win = panel.quote.loc[prev - pd.Timedelta(hours=LIQ_WINDOW_H - 1): prev, members]
        cnt = win.notna().sum()
        base = win.sum()[cnt >= MIN_LIQ_HOURS]
    else:
        raise ValueError(f"неизвестная схема весов: {scheme}")
    base = base[base > 0]
    if base.empty:
        return pd.Series(dtype=float), base
    w = apply_caps(base) if scheme != "ew" else base / base.sum()
    return w, base


def dynamic_members(panel: Panel, spec: dict, date: pd.Timestamp, prev_members: list[str]) -> list[str]:
    """Состав динамического индекса на дату пересмотра: топ-n по обороту за 90 дней с буфером."""
    prev = date - pd.Timedelta(hours=1)
    pool = eligible(panel, spec["pool"], date)
    win = panel.quote.loc[prev - pd.Timedelta(hours=RECON_WINDOW_H - 1): prev, pool]
    cnt = win.notna().sum()
    turn = win.sum()[cnt >= MIN_LIQ_HOURS].sort_values(ascending=False)
    rank = pd.Series(np.arange(1, len(turn) + 1), index=turn.index)
    n, buf = int(spec["n"]), int(spec["buffer"])
    keep = [p for p in prev_members if p in rank.index and rank[p] <= buf][:n]
    for p in turn.index:
        if len(keep) >= n:
            break
        if p not in keep:
            keep.append(p)
    return keep


@dataclass
class IndexResult:
    """Результат расчёта одного индекса по одной схеме."""
    name: str
    scheme: str
    level: pd.Series
    weights: pd.DataFrame      # reb_date, pair, weight, base
    members: pd.DataFrame      # reb_date, n, members
    fund_w: pd.Series          # фандинг, взвешенный по текущим весам индекса
    aux: pd.DataFrame          # scheme-независимые агрегаты (оборот, широта, дисперсия) — считаются один раз


def _aux_frames(panel: Panel) -> dict[str, pd.DataFrame]:
    """Предрасчёт по-парных рядов для агрегатов индекса."""
    close = panel.close
    ret24 = np.log(close / close.shift(24))
    sma480 = close.rolling(480, min_periods=240).mean()
    quote24 = panel.quote.rolling(24, min_periods=12).sum()
    relvol = np.log(quote24 / quote24.rolling(720, min_periods=240).median())
    above = (close > sma480).astype(float).where(close.notna() & sma480.notna())
    return {"ret24": ret24, "above_sma480": above, "quote24": quote24, "relvol": relvol}


def compute_index(name: str, scheme: str, panel: Panel, supply: dict[str, float],
                  aux_pre: dict[str, pd.DataFrame] | None = None, with_aux: bool = True) -> IndexResult:
    """Рассчитать индекс по методу делителя на сетке 1h."""
    grid = panel.grid
    rebs = rebalance_dates(grid)
    level = pd.Series(np.nan, index=grid, dtype=float)
    fund_w = pd.Series(np.nan, index=grid, dtype=float)
    aux_cols = ["turn_usdt", "turn24_usdt", "relvol_ew", "breadth_up24", "breadth_sma480", "disp24", "n"]
    aux = pd.DataFrame(np.nan, index=grid, columns=aux_cols, dtype=float) if with_aux else pd.DataFrame(index=grid)
    if with_aux and aux_pre is None:
        aux_pre = _aux_frames(panel)
    wrows: list[dict] = []
    mrows: list[dict] = []
    dyn = DYNAMIC.get(name)
    members: list[str] = []
    prev_level = BASE_LEVEL
    level.loc[BASE_DATE - pd.Timedelta(hours=1)] = BASE_LEVEL
    for i, t in enumerate(rebs):
        t_end = rebs[i + 1] - pd.Timedelta(hours=1) if i + 1 < len(rebs) else grid[-1]
        if dyn is not None:
            if i == 0 or is_reconstitution(t):
                members = dynamic_members(panel, dyn, t, members)
            members = eligible(panel, members, t)
        else:
            members = eligible(panel, UNIVERSES[name], t)
        w, base = scheme_weights(panel, members, t, scheme, supply)
        if w.empty:
            mrows.append({"reb_date": t, "n": 0, "members": ""})
            continue
        prev = t - pd.Timedelta(hours=1)
        p0 = panel.close.loc[prev, w.index]
        q = w * prev_level / p0
        seg = panel.close.loc[t:t_end, w.index].ffill()   # заморозка цены при остановке данных
        lv = (seg * q).sum(axis=1)
        level.loc[t:t_end] = lv.values
        wt = seg.mul(q, axis=1).div(lv, axis=0)            # текущие веса внутри периода
        fund_w.loc[t:t_end] = (wt * panel.funding.loc[t:t_end, w.index]).sum(axis=1, min_count=1).values
        if with_aux:
            a = aux_pre
            mem = list(w.index)
            aux.loc[t:t_end, "turn_usdt"] = panel.quote.loc[t:t_end, mem].sum(axis=1, min_count=1).values
            aux.loc[t:t_end, "turn24_usdt"] = a["quote24"].loc[t:t_end, mem].sum(axis=1, min_count=1).values
            aux.loc[t:t_end, "relvol_ew"] = a["relvol"].loc[t:t_end, mem].mean(axis=1).values
            r24 = a["ret24"].loc[t:t_end, mem]
            aux.loc[t:t_end, "breadth_up24"] = (r24 > 0).astype(float).where(r24.notna()).mean(axis=1).values
            aux.loc[t:t_end, "breadth_sma480"] = a["above_sma480"].loc[t:t_end, mem].mean(axis=1).values
            aux.loc[t:t_end, "disp24"] = a["ret24"].loc[t:t_end, mem].std(axis=1).values
            aux.loc[t:t_end, "n"] = float(len(mem))
        prev_level = float(lv.iloc[-1])
        for p in w.index:
            wrows.append({"reb_date": t, "pair": p, "weight": float(w[p]), "base": float(base.get(p, np.nan))})
        mrows.append({"reb_date": t, "n": len(w), "members": " ".join(w.index)})
    return IndexResult(name, scheme, level.rename(f"{name}_{scheme}"), pd.DataFrame(wrows), pd.DataFrame(mrows),
                       fund_w.rename(f"{name}_{scheme}_fund"), aux.add_prefix(f"{name}_"))


# ──────────────────────────── утилиты для аналитических скриптов ────────────────────────────

def log_returns(level: pd.Series | pd.DataFrame, bars: int = 1) -> pd.Series | pd.DataFrame:
    """Лог-доходность за bars баров."""
    return np.log(level / level.shift(bars))


def resample_close(s: pd.Series | pd.DataFrame, tf: str) -> pd.Series | pd.DataFrame:
    """Закрытия на старшем ТФ по закрытым барам (метка = начало бара, как в freqtrade).

    tf: '2h', '4h', '1D', '1W'. Значение бара = последнее 1h-закрытие внутри бара.
    """
    return s.resample(tf, label="left", closed="left").last()


def year_of(idx: pd.DatetimeIndex) -> pd.Index:
    """Год каждой метки (для таблиц «пара × индекс × год»)."""
    return idx.year


def circular_shift(s: pd.Series, shift_h: int) -> pd.Series:
    """Плацебо: циклический сдвиг ряда на shift_h баров (разрушает связь по времени, сохраняет
    распределение и автокорреляцию). Используется для порога p95 при проверке лид-лаг и состояний."""
    v = np.roll(s.to_numpy(), shift_h)
    return pd.Series(v, index=s.index, name=s.name)


def placebo_shifts(n: int, n_bars: int, min_shift_h: int = 24 * 7, seed: int = 42) -> np.ndarray:
    """n случайных сдвигов в [min_shift_h, n_bars − min_shift_h] (сид фиксирован)."""
    rng = np.random.default_rng(seed)
    return rng.integers(min_shift_h, max(min_shift_h + 1, n_bars - min_shift_h), size=n)


def load_levels(out: str = OUT) -> pd.DataFrame:
    """Уровни всех индексов (1h) из выхода idx_build.py."""
    return pd.read_parquet(f"{out}/levels_1h.parquet")


def load_aux(out: str = OUT) -> pd.DataFrame:
    """Агрегаты индексов (оборот, широта, дисперсия, фандинг) из выхода idx_build.py."""
    return pd.read_parquet(f"{out}/aux_1h.parquet")


def load_panel_out(out: str = OUT) -> dict[str, pd.DataFrame]:
    """Сохранённые панели пар (close / quote / funding) из выхода idx_build.py."""
    return {k: pd.read_parquet(f"{out}/panel_{k}.parquet") for k in ("close", "quote", "funding")}
