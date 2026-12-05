"""
Сборка отчётных таблиц ветки «стек против попарного» (журнал MACross_StackVsPair_SL_Research.md).

Читает артефакты стенда из каталога прогона (`runs/stk1`) и печатает markdown-таблицы:
  --what model    AUC/IC по паре × году × ветви + pooled, якоря, пол различимости
  --what money    сетка q × год по паре для обеих ветвей + Δ(стек − попарно) + база
  --what summary  компактная сводка (для чата, не для журнала)

Вердиктов и ярлыков не выставляет — только числа (§7.4 журнала).

Запуск:  python3 analytics/runs/_stk_report.py --what model --out /tmp/model.md
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

RUN_DIR = Path("/home/dev/trade/analytics/runs/stk1")
YEARS = ["2023", "2024", "2025", "2026", "pooled"]


def _fmt(v: float, nd: int = 3) -> str:
    """Число в ячейку markdown; NaN → тире, inf → ∞."""
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "—"
    if isinstance(v, float) and np.isinf(v):
        return "∞"
    return f"{v:.{nd}f}"


def _md(df: pd.DataFrame, nd: int = 3) -> str:
    """DataFrame → markdown-таблица (индекс первой колонкой)."""
    cols = list(df.columns)
    head = "| " + " | ".join([df.index.name or ""] + [str(c) for c in cols]) + " |"
    sep = "|" + "---|" * (len(cols) + 1)
    lines = [head, sep]
    for idx, row in df.iterrows():
        cells = []
        for c in cols:
            v = row[c]
            cells.append(_fmt(v, nd) if isinstance(v, (int, float, np.floating)) else str(v))
        lines.append("| " + " | ".join([str(idx)] + cells) + " |")
    return "\n".join(lines)


def report_model(run: Path, seed: int, mcw: int) -> str:
    """Таблицы качества модели: AUC и IC по паре × году, обе ветви, + якоря и пол."""
    m = pd.read_csv(run / "metrics_model.csv")
    m = m[(m["seed"] == seed) & (m["mcw"] == mcw)]
    fl_files = sorted(run.glob("shuffle_floor_*.csv"))
    floor = pd.concat([pd.read_csv(f) for f in fl_files]) if fl_files else pd.DataFrame()
    out: list[str] = []
    for head in ("sl", "tp"):
        h = m[m["head"] == head]
        if h.empty:
            continue
        out.append(f"\n**Голова `{head}` — AUC по паре × году (сид {seed}, mcw {mcw}).** "
                   f"Столбец `pooled` — 2023–2025; `n` — число событий OOS.\n")
        for arm in ("pair", "stack"):
            a = h[h["arm"] == arm]
            if a.empty:
                continue
            t = a.pivot_table(index="pair", columns="year", values="auc")
            n = a.pivot_table(index="pair", columns="year", values="n_events")
            t = t.reindex(columns=[c for c in YEARS if c in t.columns])
            n = n.reindex(columns=[c for c in YEARS if c in n.columns])
            tab = t.copy()
            tab.columns = [f"AUC {c}" for c in t.columns]
            tab["n 2023"] = n.get("2023")
            tab["n 2024"] = n.get("2024")
            tab["n 2025"] = n.get("2025")
            tab["n pooled"] = n.get("pooled")
            tab.index.name = f"{arm}"
            out.append(_md(tab))
            out.append("")
        # Δ стек − попарно
        p = h[h["arm"] == "pair"].set_index(["pair", "year"])["auc"]
        s = h[h["arm"] == "stack"].set_index(["pair", "year"])["auc"]
        if not s.empty:
            d = (s - p).dropna().reset_index()
            dt = d.pivot_table(index="pair", columns="year", values="auc")
            dt = dt.reindex(columns=[c for c in YEARS if c in dt.columns])
            dt.index.name = "Δ AUC (стек − попарно)"
            out.append(_md(dt))
            out.append("")
        # IC
        for arm in ("pair", "stack"):
            a = h[h["arm"] == arm]
            if a.empty:
                continue
            t = a.pivot_table(index="pair", columns="year", values="ic_spearman")
            t = t.reindex(columns=[c for c in YEARS if c in t.columns])
            t.index.name = f"IC Spearman, {arm}"
            out.append(_md(t))
            out.append("")
        # якоря и пол
        a = h[(h["arm"] == "pair")]
        anc = a.pivot_table(index="pair", columns="year", values="anchor_auc")
        anc = anc.reindex(columns=[c for c in YEARS if c in anc.columns])
        anc.index.name = "AUC лучшего якоря (П7)"
        best = a[a["year"] == "pooled"].set_index("pair")["anchor_best"]
        anc["якорь (pooled)"] = best
        out.append(_md(anc))
        out.append("")
        fa = a.pivot_table(index="pair", columns="year", values="floor_ic_analytic")
        fa = fa.reindex(columns=[c for c in YEARS if c in fa.columns])
        fa.index.name = "аналитический пол IC = 1.65/√N"
        out.append(_md(fa))
        out.append("")
        if not floor.empty:
            f = floor[floor["head"] == head]
            if not f.empty:
                ft = f.pivot_table(index="pair", columns="year", values="floor_p95")
                ft = ft.reindex(columns=[c for c in YEARS if c in ft.columns])
                ft.index.name = "shuffle-пол p95 AUC"
                out.append(_md(ft))
                out.append("")
    return "\n".join(out)


Q_ORDER = ["base", "40", "50", "60", "70", "80", "90"]


def _cell(r: pd.Series) -> str:
    """Одна ячейка сводной денежной таблицы: N / ΣR / PF_R / WR / maxDD_R."""
    pf = r["pf_r"]
    pf_s = "∞" if (isinstance(pf, float) and np.isinf(pf)) else _fmt(pf, 2)
    return (f"{int(r['n_entered'])} / {r['sumR']:+.2f} / {pf_s} / "
            f"{_fmt(r['wr'], 2)} / {_fmt(r['maxdd_r'], 2)}")


def report_money(run: Path, seed: int, mcw: int, thr_mode: str) -> str:
    """
    Деньги в R: сетка q × год по паре для обеих ветвей + Δ PF_R + строка базы.

    Формат ячейки — `N / ΣR / PF_R / WR / maxDD_R` (все пять величин схемы §5 в одной
    ячейке): иначе на каждую метрику пришлось бы по отдельной таблице из 63 строк.
    Строка `base` — все кресты года без вето.
    """
    mo = pd.read_csv(run / "metrics_money.csv")
    mo = mo[(mo["seed"] == seed) & (mo["mcw"] == mcw) & (mo["thr_mode"] == thr_mode)]
    mo["q"] = mo["q"].astype(str)
    out: list[str] = []
    for head in ("sl", "tp"):
        h = mo[mo["head"] == head]
        if h.empty:
            continue
        for arm in ("pair", "stack"):
            a = h[h["arm"] == arm]
            if a.empty:
                continue
            out.append(f"\n**Голова `{head}`, ветвь `{arm}`, порог `{thr_mode}`, сид {seed}, "
                       f"mcw {mcw}.** Ячейка: `N / ΣR / PF_R / WR / maxDD_R`.\n")
            a = a.copy()
            a["cell"] = a.apply(_cell, axis=1)
            t = a.pivot_table(index=["pair", "q"], columns="year", values="cell",
                              aggfunc="first").reset_index()
            t["q"] = pd.Categorical(t["q"], ordered=True, categories=Q_ORDER)
            t = t.sort_values(["pair", "q"])
            t.index = [f"{p} q{q}" for p, q in zip(t["pair"], t["q"])]
            t = t.drop(columns=["pair", "q"])
            t.index.name = "пара / q"
            out.append(_md(t))
            out.append("")
        # Δ PF_R: по ячейке и медиана по сетке q
        p = h[h["arm"] == "pair"].set_index(["pair", "q", "year"])["pf_r"]
        s = h[h["arm"] == "stack"].set_index(["pair", "q", "year"])["pf_r"]
        if not s.empty:
            d = (s - p).replace([np.inf, -np.inf], np.nan).dropna().reset_index()
            d = d[d["q"] != "base"]
            dt = d.pivot_table(index="pair", columns="year", values="pf_r", aggfunc="median")
            dt["медиана по годам IS"] = d[d["year"].astype(str).isin(["2023", "2024", "2025"])
                                          ].groupby("pair")["pf_r"].median()
            dt.index.name = f"медиана Δ PF_R по сетке q, голова {head}, порог {thr_mode}"
            out.append("")
            out.append(_md(dt))
            out.append("")
    return "\n".join(out)


def report_final(run: Path) -> str:
    """
    Сводные величины для итоговой таблицы §4 (П1–П7). Только числа, без ярлыков.

    Усреднение по сидам 42/44/46 там, где сиды есть (голова `sl`); голова `tp` — сид 42
    (по §3.7 фаза F6 подтверждает сидами только стоп-голову).
    """
    m = pd.read_csv(run / "metrics_model.csv")
    mo = pd.read_csv(run / "metrics_money.csv")
    c = pd.read_csv(run / "fi_concordance.csv") if (run / "fi_concordance.csv").exists() \
        else pd.DataFrame()
    L: list[str] = []

    # ── П4: AUC по годам и pooled, среднее по сидам
    for head in ("sl", "tp"):
        g = m[(m["head"] == head) & (m["mcw"] == 10)
              & (m["year"].astype(str).isin(["2023", "2024", "2025"]))]
        if g.empty:
            continue
        p = g[g["arm"] == "pair"].groupby(["pair", "year"])["auc"].mean()
        s = g[g["arm"] == "stack"].groupby(["pair", "year"])["auc"].mean()
        d = (s - p).unstack()
        d["одинаковый знак все 3 года"] = [bool((r > 0).all() or (r < 0).all())
                                           for _, r in d.iterrows()]
        d.index.name = f"Δ AUC (стек − попарно) по годам, голова {head}"
        L.append(f"\n**Δ AUC (стек − попарно) по годам IS, голова `{head}`** "
                 f"(среднее по доступным сидам).\n")
        L.append(_md(d, 4))
        gp = m[(m["head"] == head) & (m["mcw"] == 10) & (m["year"] == "pooled")]
        pp = gp[gp["arm"] == "pair"].groupby("pair")["auc"].mean()
        ss = gp[gp["arm"] == "stack"].groupby("pair")["auc"].mean()
        dd = ss - pp
        L.append(f"pooled: «стек ≥ попарно − 0.01» у {int((dd >= -0.01).sum())} пар из "
                 f"{len(dd)}; «стек ≥ попарно + 0.02» у {int((dd >= 0.02).sum())}; "
                 f"медиана Δ {dd.median():+.4f}\n")
        # ── П7 якорь
        an = gp.groupby(["pair", "arm"])[["auc", "anchor_auc"]].mean().reset_index()
        for arm in ("pair", "stack"):
            a = an[an["arm"] == arm].set_index("pair")
            if a.empty:
                continue
            a = a[["auc", "anchor_auc"]]
            a["модель − якорь"] = a["auc"] - a["anchor_auc"]
            a.index.name = f"П7, голова {head}, ветвь {arm}"
            L.append(f"**П7, голова `{head}`, ветвь `{arm}`:** пар с «модель − якорь ≥ 0.03» — "
                     f"{int((a['модель − якорь'] >= 0.03).sum())} из {len(a)}, "
                     f"медиана разности {a['модель − якорь'].median():+.4f}.\n")
            L.append(_md(a, 4))
    # ── шум по сидам
    gs = m[(m["head"] == "sl") & (m["mcw"] == 10) & (m["year"] == "pooled")]
    for arm in ("pair", "stack"):
        t = gs[gs["arm"] == arm].pivot_table(index="pair", columns="seed", values="auc")
        if t.shape[1] > 1:
            L.append(f"σ AUC по сидам, ветвь `{arm}`: медиана {t.std(axis=1).median():.4f}, "
                     f"максимум {t.std(axis=1).max():.4f}\n")
    # ── П5/П6 деньги
    for head in ("sl", "tp"):
        for thr in ("per-pair", "global"):
            d = mo[(mo["head"] == head) & (mo["mcw"] == 10) & (mo["thr_mode"] == thr)
                   & (mo["q"].astype(str) != "base")]
            if d.empty:
                continue
            res = {}
            for seed in sorted(d["seed"].unique()):
                ds = d[d["seed"] == seed]
                p = ds[ds["arm"] == "pair"].set_index(["pair", "q", "year"])["pf_r"].replace(
                    [np.inf, -np.inf], np.nan)
                s = ds[ds["arm"] == "stack"].set_index(["pair", "q", "year"])["pf_r"].replace(
                    [np.inf, -np.inf], np.nan)
                x = (s - p).dropna().reset_index()
                x = x[x["year"].astype(str).isin(["2023", "2024", "2025"])]
                if not x.empty:
                    res[int(seed)] = x.groupby("pair")["pf_r"].median()
            if not res:
                continue
            t = pd.DataFrame(res)
            t["среднее"] = t.mean(axis=1)
            t.index.name = f"медиана Δ PF_R, голова {head}, порог {thr}"
            L.append(f"**П5/П6, голова `{head}`, порог `{thr}`:** пар со средней медианой Δ ≥ 0 — "
                     f"{int((t['среднее'] >= 0).sum())} из {len(t)}; пар с Δ ≤ −0.15 — "
                     f"{int((t['среднее'] <= -0.15).sum())}.\n")
            L.append(_md(t, 3))
    # ── П1–П3
    if not c.empty:
        for head in ("sl", "tp"):
            b = c[(c["head"] == head) & (c["kind"] == "BETWEEN")]
            w = c[(c["head"] == head) & (c["kind"].str.startswith("WITHIN"))]
            if b.empty:
                continue
            L.append(f"**П1–П3, голова `{head}`:** между парами Spearman {b['spearman'].median():.3f}, "
                     f"Kendall {b['kendall'].median():.3f}, взв. τ {b['wkendall'].median():.3f}; "
                     f"внутри пары по годам Spearman {w['spearman'].median():.3f}, "
                     f"взв. τ {w['wkendall'].median():.3f}\n")
    # ── shuffle-пол
    fl = sorted(run.glob("shuffle_floor_*.csv"))
    if fl:
        f = pd.concat([pd.read_csv(x) for x in fl])
        for head in sorted(f["head"].unique()):
            t = f[(f["head"] == head)].pivot_table(index="pair", columns="year",
                                                   values="floor_p95")
            t.index.name = f"shuffle-пол p95 AUC, голова {head}"
            L.append(f"**Пол различимости (p95 ориентированного AUC на 10 перемешанных метках), "
                     f"голова `{head}`:** медиана pooled "
                     f"{f[(f['head'] == head) & (f['year'] == 'pooled')]['floor_p95'].median():.4f}\n")
            L.append(_md(t, 4))
    return "\n".join(L)


def report_summary(run: Path) -> str:
    """Компактная сводка для чата: pooled-AUC и медианы Δ."""
    m = pd.read_csv(run / "metrics_model.csv")
    lines = []
    for head in ("sl", "tp"):
        for (arm, seed, mcw), g in m[(m["head"] == head) & (m["year"] == "pooled")].groupby(
                ["arm", "seed", "mcw"]):
            lines.append(f"{head} {arm} s{seed} mcw{mcw}: медиана AUC "
                         f"{g['auc'].median():.4f}, пар с AUC>0.5 {int((g['auc']>0.5).sum())}/"
                         f"{len(g)}, n событий {int(g['n_events'].sum())}")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--what", default="summary",
                    choices=["model", "money", "summary", "final"])
    ap.add_argument("--run", default=str(RUN_DIR))
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--mcw", type=int, default=10)
    ap.add_argument("--thr", default="per-pair")
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    run = Path(args.run)
    if args.what == "model":
        txt = report_model(run, args.seed, args.mcw)
    elif args.what == "money":
        txt = report_money(run, args.seed, args.mcw, args.thr)
    elif args.what == "final":
        txt = report_final(run)
    else:
        txt = report_summary(run)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
        print(f"записано: {args.out} ({len(txt)} символов)")
    else:
        print(txt)


if __name__ == "__main__":
    main()
