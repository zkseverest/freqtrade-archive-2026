"""
XLM VolState — L2.1–L2.3 (бриф `agent/factory/briefs/XLM_vol_state_2026-08.md` §4):
разметка «провальных участков» стратегии на уровне бара и скрин признаков «как ведут себя
признаки на провалах» по годам с циркулярным плацебо.

L2.1 Разметка (по сделкам лайт q80×tc1 сид 42, 2021–2026; устойчивость — совпадение с разметкой по
     сидам 44/46; база trailc1 — контроль «провал каркаса»):
  окно  : K = 10 последних сделок  |  30 календарных дней (минимум MIN_D сделок в окне, иначе NaN)
  провал: PF окна < 1.0            |  PnL окна < 0
L2.2 Горизонты: H-A «уже в провале» — окно из сделок, ЗАКРЫТЫХ до открытия бара t (лаг ≥ 1 бар);
     H-B «провал начнётся» — окно из сделок, ОТКРЫТЫХ начиная со следующего бара (forward-метка).
     Итого 2 × 2 × 2 = 8 разметок; метка бара ∈ {1 провал, 0 нет, NaN окно не набрано}.
L2.3 Скрин: 129 лаб-признаков (`fl_ma_geometry` 51 + `_ext` 22 + `fl_ma_cross_context` 56, при PRIMARY
     как в движке) + `vol_rank` (базовая линия). Для каждой разметки и года 2021–2026: AUC(признак → провал)
     на всех барах года, знак (AUC−0.5), стабильность знака (≥5 из 6 лет), циркулярное плацебо —
     N_PLACEBO сдвигов метки внутри года, p95 |AUC−0.5|; pooled по 6 годам с тем же плацебо.
     Ядро разметки: знак стабилен И выше плацебо в ≥ MIN_BEATS годах → дедуп |corr|>0.90, VIF>10.

Запуск (из /home/dev/trade): python3 analytics/runs/_xvg_l2_screen.py [--placebo 200]
Выход: analytics/runs/xlm_vg/l2_screen/{labels.csv, label_summary.csv, screen_<разметка>.csv,
       core_<разметка>.json, summary.txt}
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from scipy.stats import rankdata

sys.path.insert(0, "/home/dev/trade/user-data-ai/strategies_macross")
import fl_ma_geometry, fl_ma_geometry_ext, fl_ma_cross_context  # noqa: E402
import vol_state  # noqa: E402

FEATHER = Path("/home/dev/trade/user-data-ai/data/binance/futures/XLM_USDT_USDT-4h-futures.feather")
TRADES = Path("/home/dev/trade/user-data-ai/analysis/xlm_regime_map/trades.jsonl")
OUT = Path("/home/dev/trade/analytics/runs/xlm_vg/l2_screen")
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
K_TRADES = 10
DAYS = 30
MIN_D = 2                 # минимум сделок в 30-дневном окне
MIN_BEATS = 3             # лет выше плацебо для ядра
SIGN_YEARS = 5            # лет с одним знаком для «стабильности»
BAR = pd.Timedelta(hours=4)


# ─────────────────────────────────────────────────────────────────────────────
# Данные
# ─────────────────────────────────────────────────────────────────────────────
def load_bars() -> pd.DataFrame:
    """Свечи XLM 4h (полная история) с датой в UTC."""
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    return df.sort_values("date").reset_index(drop=True)


def load_trades(kind: str, seed: int | None) -> pd.DataFrame:
    """Сделки из trades.jsonl (§7 FeatureCycle); у базы отбрасывается 4-летний дубль-прогон."""
    t = pd.DataFrame([json.loads(l) for l in open(TRADES, encoding="utf-8")])
    t = t[t.kind == kind]
    if kind == "base":
        t = t[~t.bt_end.str.startswith("2026-08-18")]
    if seed is not None:
        t = t[t.seed == seed]
    t = t.assign(open=pd.to_datetime(t.open_date, utc=True).astype("datetime64[ns, UTC]"),
                 close=pd.to_datetime(t.close_date, utc=True).astype("datetime64[ns, UTC]"),
                 pnl=t.profit_abs.astype(float))
    return t[["open", "close", "pnl"]].reset_index(drop=True)


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """129 лаб-признаков движка (PRIMARY без мутации) + vol_rank."""
    parts = [("ma_geometry", fl_ma_geometry.build(df)),
             ("ma_geometry_ext", fl_ma_geometry_ext.build(df)),
             ("ma_cross_context", fl_ma_cross_context.build(df))]
    cols = {}
    for grp, block in parts:
        for c in block.columns:
            cols[f"{grp}__{c}"] = block[c].to_numpy(float)
    cols["vol_rank"] = vol_state.vol_rank(df).to_numpy(float)
    return pd.DataFrame(cols, index=df.index)


# ─────────────────────────────────────────────────────────────────────────────
# Разметка
# ─────────────────────────────────────────────────────────────────────────────
def _window_bad(gain_lo: np.ndarray, gain_hi: np.ndarray, loss_lo: np.ndarray, loss_hi: np.ndarray,
                ok: np.ndarray, crit: str) -> np.ndarray:
    """Метка окна по кумулятивным суммам: PF<1 либо PnL<0; NaN где окно не набрано."""
    g = gain_hi - gain_lo
    l = loss_hi - loss_lo
    if crit == "pf":
        bad = (l > 0) & (g < l)               # PF = g/l < 1 (при l=0 PF=inf → не провал)
    else:
        bad = (g - l) < 0
    out = bad.astype(float)
    out[~ok] = np.nan
    return out


def make_labels(bar_dates: pd.Series, tr: pd.DataFrame) -> dict[str, np.ndarray]:
    """8 разметок для набора сделок: ключ `<A|B>_<k10|d30>_<pf|pnl>`."""
    t = bar_dates.to_numpy("datetime64[ns]")
    res: dict[str, np.ndarray] = {}
    # H-A: сделки, закрытые до открытия бара
    trc = tr.sort_values("close")
    closes = trc["close"].to_numpy("datetime64[ns]")
    pnl_c = trc["pnl"].to_numpy(float)
    cg = np.concatenate([[0.0], np.cumsum(np.clip(pnl_c, 0, None))])
    cl = np.concatenate([[0.0], np.cumsum(np.clip(-pnl_c, 0, None))])
    hi = np.searchsorted(closes, t, side="left")                     # сделок с close < t
    lo_k = np.maximum(hi - K_TRADES, 0)
    ok_k = hi >= K_TRADES
    lo_d = np.searchsorted(closes, t - np.timedelta64(DAYS, "D"), side="left")
    ok_d = (hi - lo_d) >= MIN_D
    for crit in ("pf", "pnl"):
        res[f"A_k10_{crit}"] = _window_bad(cg[lo_k], cg[hi], cl[lo_k], cl[hi], ok_k, crit)
        res[f"A_d30_{crit}"] = _window_bad(cg[lo_d], cg[hi], cl[lo_d], cl[hi], ok_d, crit)
    # H-B: сделки, открытые начиная со следующего бара
    tro = tr.sort_values("open")
    opens = tro["open"].to_numpy("datetime64[ns]")
    pnl_o = tro["pnl"].to_numpy(float)
    og = np.concatenate([[0.0], np.cumsum(np.clip(pnl_o, 0, None))])
    ol = np.concatenate([[0.0], np.cumsum(np.clip(-pnl_o, 0, None))])
    lo = np.searchsorted(opens, t + np.timedelta64(4, "h"), side="left")   # open ≥ следующий бар
    hi_k = np.minimum(lo + K_TRADES, len(opens))
    ok_k = (lo + K_TRADES) <= len(opens)
    hi_d = np.searchsorted(opens, t + np.timedelta64(DAYS, "D"), side="right")
    ok_d = (hi_d - lo) >= MIN_D
    for crit in ("pf", "pnl"):
        res[f"B_k10_{crit}"] = _window_bad(og[lo], og[hi_k], ol[lo], ol[hi_k], ok_k, crit)
        res[f"B_d30_{crit}"] = _window_bad(og[lo], og[hi_d], ol[lo], ol[hi_d], ok_d, crit)
    return res


# ─────────────────────────────────────────────────────────────────────────────
# Скрин
# ─────────────────────────────────────────────────────────────────────────────
def auc_all(R: np.ndarray, y: np.ndarray) -> np.ndarray:
    """AUC каждого столбца рангов R (n×F) для бинарной метки y (Манн–Уитни)."""
    n1 = float(y.sum())
    n0 = float(len(y) - n1)
    if n1 == 0 or n0 == 0:
        return np.full(R.shape[1], np.nan)
    return (y @ R - n1 * (n1 + 1) / 2.0) / (n1 * n0)


def screen_block(X: np.ndarray, y: np.ndarray, rng: np.random.Generator, n_placebo: int
                 ) -> tuple[np.ndarray, np.ndarray]:
    """AUC признаков и p95 |AUC−0.5| циркулярного плацебо (сдвиг метки на случайный лаг ≥ 1)."""
    R = np.column_stack([rankdata(X[:, j]) for j in range(X.shape[1])])
    real = auc_all(R, y)
    n = len(y)
    dev = np.empty((n_placebo, X.shape[1]))
    for s in range(n_placebo):
        k = int(rng.integers(1, n - 1))
        dev[s] = np.abs(auc_all(R, np.roll(y, k)) - 0.5)
    return real, np.nanpercentile(dev, 95, axis=0)


def run_screen(F: pd.DataFrame, years: np.ndarray, lab: np.ndarray, name: str, rng: np.random.Generator,
               n_placebo: int) -> pd.DataFrame:
    """Таблица скрина одной разметки: AUC/p95/beats по годам, pooled, стабильность знака."""
    feats = list(F.columns)
    X_all = F.to_numpy(float)
    rows = {f: {"feature": f} for f in feats}
    per_year_sign: dict[str, list[int]] = {f: [] for f in feats}
    n_beats = np.zeros(len(feats), int)
    share = {}
    for y in YEARS:
        m = (years == y) & ~np.isnan(lab)
        if m.sum() < 100 or lab[m].sum() < 20 or (m.sum() - lab[m].sum()) < 20:
            for f in feats:
                rows[f][f"auc_{y}"] = np.nan
                rows[f][f"p95_{y}"] = np.nan
                rows[f][f"beats_{y}"] = np.nan
            share[y] = (int(m.sum()), float("nan"))
            continue
        real, p95 = screen_block(X_all[m], lab[m], rng, n_placebo)
        share[y] = (int(m.sum()), float(lab[m].mean()))
        for j, f in enumerate(feats):
            rows[f][f"auc_{y}"] = real[j]
            rows[f][f"p95_{y}"] = p95[j]
            beat = abs(real[j] - 0.5) > p95[j]
            rows[f][f"beats_{y}"] = int(beat)
            n_beats[j] += int(beat)
            per_year_sign[f].append(int(np.sign(real[j] - 0.5)))
    m = ~np.isnan(lab)
    real, p95 = screen_block(X_all[m], lab[m], rng, n_placebo)
    for j, f in enumerate(feats):
        s = per_year_sign[f]
        pos, neg = s.count(1), s.count(-1)
        rows[f]["years_avail"] = len(s)
        rows[f]["sign_pos"] = pos
        rows[f]["sign_neg"] = neg
        rows[f]["sign_stable"] = int(max(pos, neg) >= SIGN_YEARS)
        rows[f]["n_beats"] = int(n_beats[j])
        rows[f]["pooled_auc"] = real[j]
        rows[f]["pooled_p95"] = p95[j]
        rows[f]["pooled_beats"] = int(abs(real[j] - 0.5) > p95[j])
        rows[f]["core"] = int(rows[f]["sign_stable"] and n_beats[j] >= MIN_BEATS)
    tab = pd.DataFrame(list(rows.values()))
    tab["abs_pooled"] = (tab["pooled_auc"] - 0.5).abs()
    tab = tab.sort_values(["core", "n_beats", "abs_pooled"], ascending=False).reset_index(drop=True)
    tab.attrs["share"] = share
    return tab


def multicollinearity(F: pd.DataFrame, core: list[str], tab: pd.DataFrame) -> dict:
    """Дедуп |corr|>0.90 (остаётся признак с большим n_beats/|pooled−0.5|), затем VIF>10."""
    order = tab.set_index("feature").loc[core].sort_values(["n_beats", "abs_pooled"], ascending=False).index.tolist()
    kept: list[str] = []
    dropped_corr: list[tuple[str, str, float]] = []
    C = F[order].corr()
    for f in order:
        hit = [(k, float(C.loc[f, k])) for k in kept if abs(C.loc[f, k]) > 0.90]
        if hit:
            dropped_corr.append((f, hit[0][0], hit[0][1]))
        else:
            kept.append(f)
    dropped_vif: list[tuple[str, float]] = []
    while len(kept) > 1:
        Cm = F[kept].corr().to_numpy()
        try:
            vif = np.diag(np.linalg.inv(Cm))
        except np.linalg.LinAlgError:
            break
        j = int(np.argmax(vif))
        if vif[j] > 10:
            dropped_vif.append((kept[j], float(vif[j])))
            kept.pop(j)
        else:
            break
    max_vif = float(np.max(np.diag(np.linalg.inv(F[kept].corr().to_numpy())))) if len(kept) > 1 else 1.0
    return {"core_raw": core, "core": kept, "dropped_corr": dropped_corr, "dropped_vif": dropped_vif,
            "max_vif": max_vif}


# ─────────────────────────────────────────────────────────────────────────────
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--placebo", type=int, default=200)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--ext", action="store_true", help="дополнение: U-преобразование и профиль по квинтилям vol_rank")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    bars = load_bars()
    F_full = build_features(bars)
    years_all = bars["date"].dt.year.to_numpy()
    m_rng = (years_all >= YEARS[0]) & (years_all <= YEARS[-1])
    F = F_full.loc[m_rng].reset_index(drop=True)
    dates = bars.loc[m_rng, "date"].reset_index(drop=True)
    years = years_all[m_rng]
    # NaN признаков: доля в диапазоне; >5% → признак исключается, остальное ffill/bfill
    nan_share = F.isna().mean()
    bad_feats = nan_share[nan_share > 0.05].index.tolist()
    F = F.drop(columns=bad_feats).ffill().bfill()
    # вырожденные (константные) столбцы
    const = [c for c in F.columns if F[c].nunique() <= 1]
    F = F.drop(columns=const)

    lines = [f"баров 2021–2026: {len(F)} · признаков {F.shape[1]} (исключено NaN>5%: {bad_feats}; констант: {const})",
             f"плацебо сдвигов {args.placebo} · K={K_TRADES} · D={DAYS} (min {MIN_D} сделок) · ядро: знак ≥{SIGN_YEARS}/6 и выше p95 в ≥{MIN_BEATS} годах"]

    # ── L2.1 разметки: лайт с42 (объект), с44/с46 (устойчивость), база (контроль) ─────────
    lab42 = make_labels(dates, load_trades("lite_ref", 42))
    lab44 = make_labels(dates, load_trades("lite_ref", 44))
    lab46 = make_labels(dates, load_trades("lite_ref", 46))
    labb = make_labels(dates, load_trades("base", None))
    L = pd.DataFrame({"date": dates, "year": years})
    for k, v in lab42.items():
        L[f"s42_{k}"] = v
    for k, v in labb.items():
        L[f"base_{k}"] = v
    L.to_csv(OUT / "labels.csv", index=False)

    summ_rows = []
    for k in lab42:
        row = {"labeling": k}
        for y in YEARS:
            m = (years == y)
            v = lab42[k][m]
            row[f"bad_{y}"] = float(np.nanmean(v)) if np.isfinite(v).any() else np.nan
            row[f"n_{y}"] = int(np.isfinite(v).sum())
        v = lab42[k]
        row["bad_all"] = float(np.nanmean(v))
        for nm, other in (("agree_s44", lab44[k]), ("agree_s46", lab46[k]), ("agree_base", labb[k])):
            m = np.isfinite(v) & np.isfinite(other)
            row[nm] = float((v[m] == other[m]).mean()) if m.any() else np.nan
        vb = labb[k]
        row["base_bad_all"] = float(np.nanmean(vb))
        # доля провальных эпизодов и их средняя длина (в барах) у с42
        s = pd.Series(np.nan_to_num(v, nan=0.0))
        starts = ((s == 1) & (s.shift(1) != 1)).sum()
        row["episodes"] = int(starts)
        row["mean_len_bars"] = float((s == 1).sum() / starts) if starts else np.nan
        summ_rows.append(row)
    S = pd.DataFrame(summ_rows)
    S.to_csv(OUT / "label_summary.csv", index=False)
    lines.append("\n== L2.1 доля провальных баров по годам (с42) · согласие с с44/с46/базой ==")
    lines.append(S.round(3).to_string(index=False))

    # ── L2.3 скрин по каждой разметке ────────────────────────────────────────────────────
    cores = {}
    for k, lab in lab42.items():
        tab = run_screen(F, years, lab, k, rng, args.placebo)
        tab.to_csv(OUT / f"screen_{k}.csv", index=False)
        core = tab.loc[tab.core == 1, "feature"].tolist()
        mc = multicollinearity(F, core, tab) if len(core) > 1 else {"core_raw": core, "core": core,
                                                                    "dropped_corr": [], "dropped_vif": [], "max_vif": 1.0}
        cores[k] = mc
        (OUT / f"core_{k}.json").write_text(json.dumps(mc, ensure_ascii=False, indent=1))
        vr = tab[tab.feature == "vol_rank"].iloc[0]
        sh = tab.attrs["share"]
        lines.append(f"\n== {k}: бар/доля провала по годам " +
                     " ".join(f"{y}:{sh[y][0]}/{sh[y][1]:.2f}" for y in YEARS) + " ==")
        lines.append(f"признаков с n_beats≥3: {(tab.n_beats >= 3).sum()} · ядро (знак≥5/6 и beats≥3): {len(core)} → после "
                     f"дедупа/VIF: {len(mc['core'])} (max VIF {mc['max_vif']:.2f}); pooled выше плацебо: {int(tab.pooled_beats.sum())}")
        lines.append(f"vol_rank: AUC по годам " + " ".join(f"{vr[f'auc_{y}']:.3f}" for y in YEARS) +
                     f" · beats {int(vr.n_beats)} · pooled {vr.pooled_auc:.3f} (p95 {vr.pooled_p95:.3f}) · знак +{int(vr.sign_pos)}/−{int(vr.sign_neg)}")
        top = tab.head(15)
        lines.append("топ-15 (feature · AUC 2021…2026 · beats · pooled · знак):")
        for _, r in top.iterrows():
            lines.append(f"  {r.feature:42s} " + " ".join(f"{r[f'auc_{y}']:.3f}" if pd.notna(r[f'auc_{y}']) else "  nan" for y in YEARS) +
                         f"  b{int(r.n_beats)} p{r.pooled_auc:.3f} +{int(r.sign_pos)}/−{int(r.sign_neg)} core{int(r.core)}")
        if mc["core"]:
            lines.append("ядро после мультиколлинеарности: " + ", ".join(mc["core"]))
        if mc["dropped_corr"]:
            lines.append("снято corr>0.90: " + "; ".join(f"{a}~{b} ({c:.2f})" for a, b, c in mc["dropped_corr"]))
        if mc["dropped_vif"]:
            lines.append("снято VIF>10: " + "; ".join(f"{a} ({v:.1f})" for a, v in mc["dropped_vif"]))
    (OUT / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))

    # ── Дополнение (директор, 2026-08-25): связь «состояние → провал» может быть немонотонной
    # (§7 FeatureCycle: платит Q4, теряют Q5 и низкая вола) — AUC этого не видит. Два скрина:
    # (а) U-преобразование u_<f> = |f − скользящая медиана 365д| (причинное), тот же протокол;
    # (б) профиль доли провальных баров по квинтилям vol_rank по годам (описательный).
    if args.ext:
        ext_lines = ["\n\n===== ДОПОЛНЕНИЕ: U-преобразование |f − медиана_365д| ====="]
        U = pd.DataFrame({f"u_{c}": (F[c] - F_full[c].rolling(6 * 365, min_periods=6 * 90).median().loc[m_rng].reset_index(drop=True)).abs()
                          for c in F.columns}).ffill().bfill()
        U = U.loc[:, U.nunique() > 1]
        for k in ("A_k10_pf", "A_d30_pf", "B_k10_pf", "B_d30_pf"):
            tab = run_screen(U, years, lab42[k], k, rng, args.placebo)
            tab.to_csv(OUT / f"screen_u_{k}.csv", index=False)
            core = tab.loc[tab.core == 1, "feature"].tolist()
            mc = multicollinearity(U, core, tab) if len(core) > 1 else {"core_raw": core, "core": core, "dropped_corr": [], "dropped_vif": [], "max_vif": 1.0}
            (OUT / f"core_u_{k}.json").write_text(json.dumps(mc, ensure_ascii=False, indent=1))
            vr = tab[tab.feature == "u_vol_rank"].iloc[0]
            ext_lines.append(f"\n== U · {k}: n_beats≥3: {(tab.n_beats >= 3).sum()} · ядро: {len(core)} → {len(mc['core'])} · pooled выше плацебо: {int(tab.pooled_beats.sum())} ==")
            ext_lines.append(f"u_vol_rank: " + " ".join(f"{vr[f'auc_{y}']:.3f}" for y in YEARS) + f" · beats {int(vr.n_beats)} · pooled {vr.pooled_auc:.3f} (p95 {vr.pooled_p95:.3f}) · +{int(vr.sign_pos)}/−{int(vr.sign_neg)}")
            for _, r in tab.head(10).iterrows():
                ext_lines.append(f"  {r.feature:44s} " + " ".join(f"{r[f'auc_{y}']:.3f}" if pd.notna(r[f'auc_{y}']) else "  nan" for y in YEARS) +
                                 f"  b{int(r.n_beats)} p{r.pooled_auc:.3f} +{int(r.sign_pos)}/−{int(r.sign_neg)} core{int(r.core)}")
            if mc["core"]:
                ext_lines.append("ядро: " + ", ".join(mc["core"]))
        ext_lines.append("\n===== профиль доли провальных баров по квинтилям vol_rank (с42) =====")
        q = pd.cut(F["vol_rank"], [0, .2, .4, .6, .8, 1.0], labels=["Q1", "Q2", "Q3", "Q4", "Q5"], include_lowest=True)
        for k in ("A_k10_pf", "A_d30_pf", "B_k10_pf", "B_d30_pf"):
            d = pd.DataFrame({"year": years, "q": q, "bad": lab42[k]}).dropna()
            p = d.pivot_table(index="year", columns="q", values="bad", aggfunc="mean", observed=False)
            p["all"] = d.groupby("year")["bad"].mean()
            ext_lines.append(f"\n{k}:\n" + p.round(2).to_string())
        (OUT / "summary_ext.txt").write_text("\n".join(ext_lines), encoding="utf-8")
        print("\n".join(ext_lines))


if __name__ == "__main__":
    main()
