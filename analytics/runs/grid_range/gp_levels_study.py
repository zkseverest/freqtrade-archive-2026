"""
Grid 1h / 4h, часть 2, блок L, L0 (бриф `agent/factory/briefs/Grid_1h4h_P2_2026-10.md` §2.2): состояния уровней на сигнальном баре у сделок опор (как
`levels_study.py` + m10L ступень 1 линии 2H) — стратегия не меняется, считаются признаки сделок стенда.

Сделки — цепочки стенда 2022–2026 (`--runs "метка=тег:узел:ТФ"`). Сигнальный бар s = вход − ТФ; p_b — экстремум 3 баров ТФ до входа включительно; ATR = atr_pct × p0 / 100
(ATR ТФ сигнального бара стенда: 1h-а ATR14, 4h «во времени» ATR7). Уровни (`grid_levels_tf`): E20 / E50 (дни строго до дня s), both, W8 (8 недель строго до недели s),
для 1h — 4h-экстремум 20 / 50 баров (строго до 4h-бара s); плацебо-уровень — окна E20 / E50 сдвинуты на 30 дней (и на 7 дней для 1h). Состояния — m10L (у уровня ≤ 0.25 ATR)
и вариант брифа (у уровня ≤ 0.5 ATR). MFE — (макс. high 1h от входа до часа выхода − p0) / ATR для лонга.
Таблицы: состояние × вид уровня (IS 36: N, доля, средний P&L, PF, WR, медиана MFE, доля стопов); «прокол − далеко» — разность средних P&L, бутстрэп 95 % ДИ (2000), на 36 / 10 / 26;
PF по годам 2022–2026 по состояниям; доза по d со знаком.
    python analytics/runs/grid_range/gp_levels_study.py --runs "F1а=h_6m1:0:1h" "F1аП=h_14_1h:4:1h" "F4в=h_6m4:1:4h" --out p_2
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.signals import grid_levels_tf as glt  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26: List[str] = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL "
                  "ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
SUB: Dict[str, List[str]] = {"36": P10 + P26, "10": P10, "26": P26}
YEARS = [2022, 2023, 2024, 2025]
TFH = {"1h": 1, "2h": 2, "4h": 4}
RNG = np.random.default_rng(42)


def pf(x: pd.Series) -> float:
    g, l_ = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l_ if l_ > 0 else (float("inf") if g > 0 else float("nan"))


def fpf(x: float) -> str:
    return "—" if x is None or (isinstance(x, float) and np.isnan(x)) else ("∞" if not np.isfinite(x) else f"{x:.2f}")


def boot_diff(a: np.ndarray, b: np.ndarray, n: int = 2000) -> Tuple[float, float, float]:
    if len(a) < 5 or len(b) < 5:
        return float("nan"), float("nan"), float("nan")
    d = a.mean() - b.mean()
    ds = np.array([RNG.choice(a, len(a)).mean() - RNG.choice(b, len(b)).mean() for _ in range(n)])
    return float(d), float(np.percentile(ds, 2.5)), float(np.percentile(ds, 97.5))


def read(pair: str, tf: str) -> pd.DataFrame:
    df = pd.read_feather(os.path.join(DATA, f"{pair}_USDT_USDT-{tf}-futures.feather"), columns=["date", "open", "high", "low", "close"])
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.set_index("date").sort_index()


def pair_levels(pair: str, tf: str) -> Dict:
    """Колонки уровней пары на барах ТФ + 1h-цены для MFE."""
    d = read(pair, tf)
    h, lo = d["high"].values, d["low"].values
    cols: Dict[str, np.ndarray] = {}
    for sh, tag in ((0, ""), (30, "_pl30"), (7, "_pl7")):
        if tag == "_pl7" and tf != "1h":
            continue
        c = glt.level_columns(d.index, h, lo, sh)
        for k in ("lv20_lo", "lv50_lo", "lv20_hi", "lv50_hi"):
            cols[k + tag] = c[k]
        if sh == 0:
            cols["pb_lo"], cols["pb_hi"] = c["pb_lo"], c["pb_hi"]
    cols.update(glt.week_columns(d.index, h, lo, 8))
    if tf == "1h":
        cols.update(glt.htf_columns(d.index, h, lo, "4h", (20, 50)))
    h1 = d if tf == "1h" else read(pair, "1h")
    return {"idx": d.index, "cols": cols, "h1": h1}


def trade_features(t: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Признаки уровней сделок (лонг / шорт — по знаку стороны)."""
    rows = []
    cache: Dict[str, Dict] = {}
    for r in t.itertuples():
        if r.pair not in cache:
            cache[r.pair] = pair_levels(r.pair, tf)
        P = cache[r.pair]
        s_t = r.open - pd.Timedelta(hours=TFH[tf])
        i = int(P["idx"].searchsorted(s_t))
        if i >= len(P["idx"]) or P["idx"][i] != s_t:
            rows.append(None)
            continue
        c = P["cols"]
        atr = float(r.atr_pct) * float(r.p0) / 100.0
        sd = int(r.side)
        sfx = "lo" if sd == 1 else "hi"
        pb = float(c[f"pb_{sfx}"][i])
        f: Dict = {"atr": atr}
        for key, col in (("e20", "lv20"), ("e50", "lv50"), ("e20_pl30", "lv20_pl30"), ("e50_pl30", "lv50_pl30"), ("e20_pl7", "lv20_pl7"),
                         ("e50_pl7", "lv50_pl7"), ("w8", "lvw"), ("h4_20", "lvh20"), ("h4_50", "lvh50")):
            k = f"{col}_{sfx}" if not col.endswith(("_pl30", "_pl7")) else f"{col.rsplit('_', 1)[0]}_{sfx}_{col.rsplit('_', 1)[1]}"
            v = c.get(k)
            lv = float(v[i]) if v is not None else np.nan
            f[f"d_{key}"] = sd * (pb - lv) / atr if (np.isfinite(lv) and np.isfinite(pb) and atr > 0) else np.nan
        # MFE по 1h: от часа входа до часа выхода включительно
        h1 = P["h1"]
        a0 = h1.index.searchsorted(r.open)
        a1 = h1.index.searchsorted(r.open + pd.Timedelta(hours=float(r.dur_h)), side="right")
        seg = h1.iloc[a0:max(a1, a0 + 1)]
        ext = float(seg["high"].max()) if sd == 1 else float(seg["low"].min())
        f["mfe"] = sd * (ext - float(r.p0)) / atr if atr > 0 and np.isfinite(ext) else np.nan
        rows.append(f)
    ok = [x is not None for x in rows]
    F = pd.DataFrame([x for x in rows if x is not None])
    out = t[ok].reset_index(drop=True)
    return pd.concat([out, F], axis=1)


def both_d(t: pd.DataFrame, a: str, b: str) -> np.ndarray:
    x, y = t[a].values, t[b].values
    return np.where(np.isfinite(x) & np.isfinite(y), np.minimum(x, y), np.where(np.isfinite(x), x, y))


def cell(t: pd.DataFrame) -> str:
    if not len(t):
        return "0"
    return (f"{len(t)} · {t['pnl'].mean():+.1f} / {fpf(pf(t['pnl']))} / {100 * (t['pnl'] > 0).mean():.0f} % / {t['mfe'].median():.2f} / "
            f"{100 * (t['reason'] == 'stop').mean():.0f} %")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    od = os.path.join(BASE, "out", a.out)
    os.makedirs(od, exist_ok=True)
    L: List[str] = ["# Блок L, L0 — состояния уровней на сигнальном баре у сделок опор 1h / 4h", "",
                    "Ячейка: N · средний P&L USDT / PF / доля в плюсе / медиана MFE (ATR ТФ) / доля стопов. Состояния: прокол d ≤ 0, у уровня 0 < d ≤ near, недоход near < d ≤ 1, "
                    "далеко d > 1 или нет уровня; near = 0.25 ATR (m10L) — основная, 0.5 ATR — вариант брифа. Уровни: E20 / E50 — дни строго до дня сигнала; both — ближайший из двух; "
                    "W8 — 8 недель; 4h-20 / 4h-50 — бары 4h (только 1h); «пл30» / «пл7» — плацебо-уровень (окно сдвинуто на 30 / 7 дней).", ""]
    all_t = []
    for spec in a.runs:
        label, src = spec.split("=", 1)
        tag, node, tf = src.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[t["node"] == int(node)].copy()
        t["open"] = pd.to_datetime(t["open"], utc=True)
        t = t[t["open"] < pd.Timestamp("2026-10-14", tz="UTC")]
        n0 = len(t)
        t = trade_features(t, tf)
        t["d_both"] = both_d(t, "d_e20", "d_e50")
        t["d_both_pl30"] = both_d(t, "d_e20_pl30", "d_e50_pl30")
        if tf == "1h":
            t["d_both_pl7"] = both_d(t, "d_e20_pl7", "d_e50_pl7")
        t["run"] = label
        t.to_feather(os.path.join(od, f"lv_{label}.feather"))
        all_t.append(t)
        ti = t[t["year"].isin(YEARS)]
        print(f"{label}: сделок {n0}, с уровнями {len(t)}, IS {len(ti)}")
        kinds = [("E20", "d_e20"), ("E50", "d_e50"), ("both", "d_both"), ("W8", "d_w8")]
        if tf == "1h":
            kinds += [("4h-20", "d_h4_20"), ("4h-50", "d_h4_50")]
        kinds += [("E20 пл30", "d_e20_pl30"), ("E50 пл30", "d_e50_pl30"), ("both пл30", "d_both_pl30")]
        if tf == "1h":
            kinds += [("E20 пл7", "d_e20_pl7"), ("E50 пл7", "d_e50_pl7"), ("both пл7", "d_both_pl7")]
        L += [f"## {label} ({tf}): сделок IS {len(ti)}, средний P&L {ti['pnl'].mean():+.1f}, PF {fpf(pf(ti['pnl']))}, медиана MFE {ti['mfe'].median():.2f} ATR", ""]
        for near in (0.25, 0.5):
            L += [f"**Состояния, near = {near} ATR (IS 2022–2025, 36 пар):**", "",
                  "| уровень | прокол | у уровня | недоход | далеко | прокол − далеко, P&L [95 % ДИ] 36 | то же 10 | то же 26 |", "|---|---|---|---|---|---|---|---|"]
            for nm, col in kinds:
                st = glt.states_vec(ti[col].values, near)
                cells = [cell(ti[st == k]) for k in range(4)]
                diffs = []
                for sname in ("36", "10", "26"):
                    m = ti["pair"].isin(SUB[sname]).values
                    d, lo, hi = boot_diff(ti["pnl"].values[m & (st == 0)], ti["pnl"].values[m & (st == 3)])
                    sig = "✓" if np.isfinite(lo) and (lo > 0 or hi < 0) else "—"
                    diffs.append(f"{d:+.1f} [{lo:+.1f}; {hi:+.1f}] {sig}" if np.isfinite(d) else "—")
                L.append(f"| {nm} | " + " | ".join(cells) + " | " + " | ".join(diffs) + " |")
            L.append("")
        # PF по годам по состояниям (near 0.25)
        L += ["**PF по годам по состоянию (near 0.25; N в скобках):**", "", "| уровень | состояние | 2022 | 2023 | 2024 | 2025 | 2026 |", "|---|---|---|---|---|---|---|"]
        for nm, col in [k for k in kinds if "пл" not in k[0]] + [("E50 пл30", "d_e50_pl30")]:
            st = glt.states_vec(t[col].values, 0.25)
            for k in range(4):
                cells = []
                for y in YEARS + [2026]:
                    x = t[(st == k) & (t["year"] == y).values]
                    cells.append(f"{fpf(pf(x['pnl']))} ({len(x)})")
                L.append(f"| {nm} | {glt.STATES[k]} | " + " | ".join(cells) + " |")
        # подмножества
        L += ["", "**Подмножества (IS, near 0.25): PF прокол / у уровня / недоход / далеко**", "", "| уровень | 36 | 10 | 26 |", "|---|---|---|---|"]
        for nm, col in kinds[:4]:
            st = glt.states_vec(ti[col].values, 0.25)
            cs = []
            for sname in ("36", "10", "26"):
                m = ti["pair"].isin(SUB[sname]).values
                cs.append(" / ".join(fpf(pf(ti["pnl"][m & (st == k)])) for k in range(4)))
            L.append(f"| {nm} | " + " | ".join(cs) + " |")
        # доза со знаком
        L += ["", "**Доза со знаком (IS): средний P&L / PF / N по бинам d (ATR; минус — прокол)**", "",
              "| уровень | < −1 | −1…−0.5 | −0.5…0 | 0…0.25 | 0.25…0.5 | 0.5…1 | 1…2 | > 2 / нет |", "|---|---|---|---|---|---|---|---|---|"]
        for nm, col in kinds:
            v = ti[col]
            cells = []
            for lo, hi in ((-np.inf, -1), (-1, -0.5), (-0.5, 0), (0, 0.25), (0.25, 0.5), (0.5, 1), (1, 2), (2, np.inf)):
                m = ((v > lo) & (v <= hi)) if np.isfinite(hi) else ((v > lo) | v.isna())
                x = ti[m.fillna(False).values]
                cells.append(f"{x['pnl'].mean():+.0f} / {fpf(pf(x['pnl']))} / {len(x)}" if len(x) else "—")
            L.append(f"| {nm} | " + " | ".join(cells) + " |")
        L.append("")
    with open(os.path.join(od, "levels_L0.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {od}/levels_L0.md")


if __name__ == "__main__":
    main()
