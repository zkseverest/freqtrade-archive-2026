"""
XLM Feature Cycle (фабрика) — win6-отбор устойчивости признаков в IS-разрезе (бриф §5.A1, H1).

Процедура = MP §2 V3.3 / ETH Ч2 §4.6 (per-year AUC по метке + циркулярное плацебо 200 сдвигов
p95; критерий «один знак во всех IS-годах И pooled выше плацебо»; один проход, критерий не
ослаблять; «набора нет» — легальный ответ). Отличия от `_pairs_v3_select.py`:

  1. Признаки считаются при PRIMARY (EMA 10/50) БЕЗ мутации — ровно так их считает движок
     `MACrossFreqAI_4h` (лаб-модули `fl_ma_*` читают PRIMARY; крест сделки из секции `macross`
     конфига задаёт только событие/метку). Найдено в Итерации 0 (2026-08-24): V3-скрипт
     мутировал PRIMARY → признаки по 5/20 ≠ признаки движка (ошибка класса #30).
  2. Метка — по явному кресту пары (`ma_cross_outcome.compute(short, long, kind)`).
  3. Годы — только IS (по умолчанию 2023–2025); OOS-2026 в отбор не входит.
  4. Блок мультиколлинеарности (бриф §5.A1): дедуп попарной |corr|>0.90 среди прошедших
     (остаётся признак с большим |pooled−0.5|), VIF>10 → исключение, corr-матрица ядра в файл.
  5. Плацебо-контроль отбора (Ч2 P-11a): K случайных наборов того же размера из полного пула —
     JSON для генерации money-конфигов.

Запуск (из /home/dev/trade):
  python3 analytics/runs/_xfc_win6_select.py --pair XLM --short 5 --long 20 --sl 1.5 --tp 3.0 \
      --h 24 --years 2023 2024 2025 --tag it1
Выход: analytics/runs/xlm_fc/win6_<tag>/{auc_by_year.csv, core.json, core_corr.csv,
       random_sets.json, summary.txt}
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
from scipy.stats import mannwhitneyu

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")

from signals import _ma_cross_core as core                       # noqa: E402
from feature_lab.core.pipeline import build_all_groups           # noqa: E402
from feature_lab.core.selection import compute_vif               # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as t40   # noqa: E402

DATA_DIR = Path("/home/dev/trade/user-data-ai/data/binance/futures")
OUT_ROOT = Path("/home/dev/trade/analytics/runs/xlm_fc")
GROUPS = ["ma_geometry", "ma_geometry_ext", "ma_cross_context"]
N_PLACEBO = 200


def _auc(x: np.ndarray, pos: np.ndarray) -> float:
    """AUC Манна-Уитни (NaN при малых классах или NaN в x)."""
    ok = ~np.isnan(x)
    x, pos = x[ok], pos[ok]
    a, b = x[pos], x[~pos]
    if len(a) < 5 or len(b) < 5:
        return float("nan")
    return float(mannwhitneyu(a, b, alternative="two-sided").statistic / (len(a) * len(b)))


def load_pair(pair: str) -> pd.DataFrame:
    """Свечи 4h futures из единственного источника данных ветки (user-data-ai)."""
    df = pd.read_feather(DATA_DIR / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def score_features(Xe: pd.DataFrame, pos: np.ndarray, years: list[int], yr: pd.Series,
                   rng: np.random.Generator) -> pd.DataFrame:
    """Per-year AUC, pooled AUC и плацебо p95 для каждого признака на событиях."""
    rows: list[dict] = []
    for feat in Xe.columns:
        x_all = Xe[feat].to_numpy(float)
        r: dict = {"feature": feat}
        for year in years:
            m = (yr == year).to_numpy()
            p = pos[m]
            r[f"auc_{year}"] = (_auc(x_all[m], p)
                                if m.sum() >= 15 and p.sum() >= 5 and (~p).sum() >= 5 else np.nan)
        r["auc_pool"] = _auc(x_all, pos)
        shifts = rng.integers(5, len(pos) - 5, size=N_PLACEBO)
        r["placebo_p95"] = float(np.percentile(
            [abs(_auc(x_all, np.roll(pos, s)) - 0.5) for s in shifts], 95)) + 0.5
        rows.append(r)
    a = pd.DataFrame(rows)
    auc_cols = [f"auc_{y}" for y in years]
    dev = a[auc_cols].sub(0.5)
    a["n_valid_years"] = a[auc_cols].notna().sum(axis=1)
    a["all_pos"] = dev.gt(0).where(a[auc_cols].notna(), True).all(axis=1) & (a.n_valid_years == len(years))
    a["all_neg"] = dev.lt(0).where(a[auc_cols].notna(), True).all(axis=1) & (a.n_valid_years == len(years))
    a["one_sign"] = a.all_pos | a.all_neg
    a["strength"] = a.auc_pool.sub(0.5).abs() + 0.5
    a["strong"] = a.strength > a.placebo_p95
    a["margin"] = a.strength - a.placebo_p95
    return a.sort_values("strength", ascending=False)


def dedup_corr(Xe: pd.DataFrame, ranked: list[str], threshold: float) -> tuple[list[str], list[tuple]]:
    """Жадный дедуп по |corr|>threshold в порядке ранга (первый = сильнейший остаётся)."""
    keep: list[str] = []
    dropped: list[tuple] = []
    corr = Xe[ranked].corr().abs()
    for f in ranked:
        hit = [k for k in keep if corr.loc[f, k] > threshold]
        if hit:
            dropped.append((f, hit[0], round(float(corr.loc[f, hit[0]]), 3)))
        else:
            keep.append(f)
    return keep, dropped


def main() -> None:
    """Точка входа CLI."""
    ap = argparse.ArgumentParser(description="win6-отбор в IS-разрезе, признаки как в движке")
    ap.add_argument("--pair", default="XLM")
    ap.add_argument("--short", type=int, default=5)
    ap.add_argument("--long", type=int, default=20)
    ap.add_argument("--kind", default="ema")
    ap.add_argument("--sl", type=float, default=1.5)
    ap.add_argument("--tp", type=float, default=3.0)
    ap.add_argument("--h", type=int, default=24)
    ap.add_argument("--years", type=int, nargs="+", default=[2023, 2024, 2025])
    ap.add_argument("--corr", type=float, default=0.90)
    ap.add_argument("--vif", type=float, default=10.0)
    ap.add_argument("--max-core", type=int, default=25)
    ap.add_argument("--n-random", type=int, default=30)
    ap.add_argument("--tag", default="it1")
    args = ap.parse_args()

    out = OUT_ROOT / f"win6_{args.tag}"
    out.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []

    def say(s: str = "") -> None:
        print(s)
        lines.append(s)

    df = load_pair(args.pair)
    sp, lp, kd = core.primary_params()
    say(f"PRIMARY признаков (как в движке): {kd} {sp}/{lp}; крест метки/события: "
        f"{args.kind} {args.short}/{args.long}; метка sl{args.sl}/tp{args.tp}×{args.h}; годы {args.years}")

    X, _ = build_all_groups(df, GROUPS)
    y = t40(df, horizon=args.h, sl_mult=args.sl, tp_mult=args.tp,
            short=args.short, long=args.long, kind=args.kind)
    ev = (core.cross_mask(df, args.short, args.long, args.kind) & y.notna()
          & pd.Index(X.index.year).isin(args.years))
    Xe, ye = X.loc[ev], y.loc[ev]
    yr = pd.Series(Xe.index.year, index=Xe.index)
    pos = (ye > 0).to_numpy()
    say(f"событий {len(Xe)} · ненулевых меток {(ye != 0).sum()} ({100 * (ye != 0).mean():.1f}%) · "
        f"прибыльных {pos.sum()} ({100 * pos.mean():.1f}%) · признаков {X.shape[1]}")
    for year in args.years:
        m = (yr == year).to_numpy()
        say(f"  {year}: событий {m.sum()} · прибыльных {pos[m].sum()} ({100 * pos[m].mean():.1f}%)")

    a = score_features(Xe, pos, args.years, yr, np.random.default_rng(7))
    a.to_csv(out / "auc_by_year.csv", index=False)
    auc_cols = [f"auc_{y}" for y in args.years]

    passed_pos = a[a.all_pos & a.strong]
    passed_any = a[a.one_sign & a.strong]
    say(f"\nпрошли критерий (строго AUC>0.5 во всех годах, как V3): {len(passed_pos)}; "
        f"с учётом инвертированных (AUC<0.5 во всех годах): {len(passed_any)}")
    fmt = lambda v: f"{v:.3f}"  # noqa: E731
    cols = ["feature"] + auc_cols + ["auc_pool", "placebo_p95", "margin"]
    if len(passed_any):
        say(passed_any.head(30)[cols].to_string(index=False, float_format=fmt))
    else:
        say("НАБОРА НЕТ (легальный ответ — работать структурными наборами)")

    # ── блок мультиколлинеарности (бриф §5.A1) ─────────────────────────────────
    ranked = passed_any.feature.tolist()
    keep, dropped = dedup_corr(Xe, ranked, args.corr) if ranked else ([], [])
    say(f"\nдедуп |corr|>{args.corr}: осталось {len(keep)}, снято {len(dropped)}")
    for f, k, c in dropped:
        say(f"  − {f} (corr {c} c {k})")
    vif_dropped: list[tuple] = []
    core_set = keep[: args.max_core]
    while len(core_set) > 1:
        vif = compute_vif(Xe[core_set].dropna(), max_features=60)
        worst = vif.idxmax()
        if float(vif.max()) <= args.vif:
            break
        vif_dropped.append((worst, round(float(vif.max()), 2)))
        core_set.remove(worst)
    say(f"VIF>{args.vif}: снято {len(vif_dropped)} {vif_dropped}; ядро {len(core_set)}")
    if core_set:
        vif = compute_vif(Xe[core_set].dropna(), max_features=60) if len(core_set) > 1 else pd.Series()
        say("max VIF ядра: " + (f"{float(vif.max()):.2f}" if len(vif) else "n/a"))
        cm = Xe[core_set].corr()
        cm.to_csv(out / "core_corr.csv")
        say("corr-матрица ядра (|r|>0.5):")
        for i, f1 in enumerate(core_set):
            for f2 in core_set[i + 1:]:
                if abs(cm.loc[f1, f2]) > 0.5:
                    say(f"  {f1} ~ {f2}: {cm.loc[f1, f2]:.2f}")
        sign = {f: ("+" if bool(a.set_index("feature").loc[f, "all_pos"]) else "−") for f in core_set}
        say("\nЯДРО: " + ", ".join(f"{f}[{sign[f]}]" for f in core_set))
    core_json = {
        "pair": args.pair, "cross": [args.kind, args.short, args.long],
        "label": {"sl": args.sl, "tp": args.tp, "h": args.h}, "years": args.years,
        "n_events": int(len(Xe)), "pos_share": round(float(pos.mean()), 4),
        "passed_strict": passed_pos.feature.tolist(), "passed_any": ranked,
        "core": core_set, "corr_dropped": dropped, "vif_dropped": vif_dropped,
        "engine_cols": [f"%-{c}" for c in core_set],
    }
    (out / "core.json").write_text(json.dumps(core_json, ensure_ascii=False, indent=1))

    # ── плацебо-контроль отбора: K случайных наборов того же размера (Ч2 P-11a) ──
    if core_set and args.n_random > 0:
        rng = np.random.default_rng(11)
        pool = list(X.columns)
        rand = {f"rnd{len(core_set)}_{i:02d}": sorted(rng.choice(pool, size=len(core_set), replace=False).tolist())
                for i in range(args.n_random)}
        (out / "random_sets.json").write_text(json.dumps(rand, ensure_ascii=False, indent=1))
        say(f"случайных наборов размера {len(core_set)}: {args.n_random} → random_sets.json")

    (out / "summary.txt").write_text("\n".join(lines) + "\n")
    say(f"\nвыход: {out}")


if __name__ == "__main__":
    main()
