"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.2): распределение стопов во времени по сделкам стенда (`m2_s`, slip 0.02 %).

Узлы: № 1–5 (без ML), № 8 (К6 + ранг + MAE-вето), базы G / К1 / К3 (порядок узлов стенда m2_s — `gl_m2_nodes.py stand`). IS 2022–2025 (год — по выходу), 2026 отдельно.
По узлу: стопы по годам и месяцам (доля среди сделок, Σ потерь), месяц года, час UTC входа и выхода, день недели входа, время до стопа (p25 / p50 / p75 / p90 и гистограмма),
кластеры — пары со стопом в один день: доля стопов в днях с ≥ 3 стопами по разным парам, доля потерь на стопах в таких днях; нуль — даты стопов из дат выходов сделок
того же узла и года (200 розыгрышей). «Сгущение» — ячейка (месяц / час входа / час выхода / день недели) с долей стопов ≥ 1.5 × средней узла и ≥ 30 стопов IS,
повторяющаяся в ≥ 3 из 4 лет (доля в году ≥ 1.5 × доли узла в этом году) и у ≥ 2 узлов.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_stops.py --tag m2_s
Выход: out/m2/stops.md, out/m2/stops_cells.csv.
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
IS_YEARS = [2022, 2023, 2024, 2025]
# узел стенда m2_s → подпись (№ сводки пользователя / база)
NODES: Dict[int, str] = {0: "№1 К1 + ATR % 40 %", 1: "№2 К3 + ATR % 40 %", 2: "№3 G + ATR % 50 %", 3: "№4 G8 + ATR % 30 %",
                         4: "№5 К1 + ATR % 30 % + ранг 30 %", 7: "№8 К6 + ранг 30 % + MAE-вето 30 %", 15: "база G", 16: "база К1", 17: "база К3"}
WD = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]
MONTHS = ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]


def cluster_share(day: pd.Series, pair: pd.Series, pnl: pd.Series, k: int = 3) -> Dict:
    """Доля стопов и потерь в днях, где стопы были у ≥ k разных пар (день — int64 нс UTC: одно представление для группировки и отбора)."""
    d = pd.DatetimeIndex(pd.to_datetime(day.values, utc=True)).as_unit("ns").asi8
    npairs = pd.DataFrame({"d": d, "p": pair.values}).groupby("d")["p"].nunique()
    big = npairs[npairs >= k].index.values
    m = np.isin(d, big)
    return {"days_big": len(big), "share_stops": float(m.mean()) if len(m) else float("nan"),
            "share_loss": float(pnl.values[m].sum() / pnl.values.sum()) if pnl.values.sum() != 0 else float("nan"),
            "npairs": npairs}


def cells(t: pd.DataFrame, key: str, labels: List[str]) -> pd.DataFrame:
    """Ячейки key: N сделок, стопов, доля стопов, Σ потерь стопов, доля в каждом году IS ≥ 1.5 × доли узла в году (число лет)."""
    g = t.groupby(key)
    out = pd.DataFrame({"N": g.size(), "stops": g["is_stop"].sum(), "loss": g["stop_loss"].sum()})
    out["share"] = out["stops"] / out["N"]
    yr_share = t.groupby("year")["is_stop"].mean()
    hot = t.groupby([key, "year"])["is_stop"].mean().unstack("year").reindex(columns=IS_YEARS)
    out["years_hot"] = sum((hot[y] >= 1.5 * yr_share.get(y, np.nan)).astype(int) for y in IS_YEARS if y in hot.columns)
    out.index = [labels[i] if labels else str(i) for i in out.index]
    return out


def node_block(t_all: pd.DataFrame, name: str, rng: np.random.Generator, draws: int) -> Tuple[List[str], List[Dict]]:
    t = t_all[t_all["year"].isin(IS_YEARS)].copy()
    st = t[t["is_stop"]]
    base_share = float(t["is_stop"].mean())
    L = [f"\n### {name}", "",
         f"IS: сделок {len(t)}, стопов {len(st)} ({base_share:.1%}), Σ потерь на стопах {st['pnl'].sum():+.0f} при Σ узла {t['pnl'].sum():+.0f}; "
         f"2026: сделок {int((t_all['year'] == 2026).sum())}, стопов {int(t_all.loc[t_all['year'] == 2026, 'is_stop'].sum())} "
         f"(Σ стопов {t_all.loc[(t_all['year'] == 2026) & t_all['is_stop'], 'pnl'].sum():+.0f})", ""]
    # годы
    L.append("| год | сделок | стопов | доля | Σ стопов | Σ узла |")
    L.append("|---|---:|---:|---:|---:|---:|")
    for y in IS_YEARS + [2026]:
        ty = t_all[t_all["year"] == y]
        L.append(f"| {y} | {len(ty)} | {int(ty['is_stop'].sum())} | {ty['is_stop'].mean():.1%} | {ty.loc[ty['is_stop'], 'pnl'].sum():+.0f} | {ty['pnl'].sum():+.0f} |")
    # время до стопа
    q = st["dur_h"].quantile([0.25, 0.5, 0.75, 0.9]).values if len(st) else [np.nan] * 4
    bins = [0, 6, 12, 24, 48, 72, 96, 1e9]
    hist = pd.cut(st["dur_h"], bins, right=False).value_counts().sort_index()
    L.append("")
    L.append(f"Время до стопа, ч: p25 {q[0]:.0f} · p50 {q[1]:.0f} · p75 {q[2]:.0f} · p90 {q[3]:.0f}; гистограмма "
             + " · ".join(f"[{int(b.left)}, {int(b.right) if b.right < 1e8 else '∞'}) {v}" for b, v in hist.items()))
    # кластеры
    cs = cluster_share(st["exit_day"], st["pair"], st["pnl"])
    null = []
    for _ in range(draws):
        days = np.empty(len(st), dtype="datetime64[ns]")
        for y in IS_YEARS:
            m = (st["year"] == y).values
            pool = t.loc[t["year"] == y, "exit_day"].values
            if m.any() and len(pool):
                days[m] = rng.choice(pool, size=int(m.sum()), replace=True)
        null.append(cluster_share(pd.Series(pd.to_datetime(days, utc=True)), st["pair"], st["pnl"])["share_stops"])
    p50, p95 = float(np.nanpercentile(null, 50)), float(np.nanpercentile(null, 95))
    npairs = cs["npairs"]
    dist = {"1": int((npairs == 1).sum()), "2": int((npairs == 2).sum()), "3–4": int(((npairs >= 3) & (npairs <= 4)).sum()), "≥5": int((npairs >= 5).sum())}
    L.append(f"Кластеры: дней со стопами {len(npairs)} (пар в день: " + ", ".join(f"{k} — {v}" for k, v in dist.items()) + f"; макс. {int(npairs.max()) if len(npairs) else 0}); "
             f"доля стопов в днях с ≥ 3 парами {cs['share_stops']:.1%} (нуль p50 {p50:.1%} / p95 {p95:.1%} → {'выше p95' if cs['share_stops'] > p95 else 'не выше p95'}), "
             f"доля потерь на стопах в них {cs['share_loss']:.1%}")
    rows = [{"node": name, "kind": "cluster", "cell": "≥3 пар/день", "share": cs["share_stops"], "null_p50": p50, "null_p95": p95, "loss_share": cs["share_loss"],
             "hot": bool(cs["share_stops"] > p95)}]
    # час выхода: стоп исполняется внутри 1h-бара, прочие выходы — на границе бара ТФ → мера — доля ВСЕХ стопов по часу (равномерно 1 / 24)
    cnt = st.groupby("hour_out").size().reindex(range(24), fill_value=0)
    sy = st.groupby(["hour_out", "year"]).size().unstack("year").reindex(index=range(24), columns=IS_YEARS).fillna(0)
    yh = ((sy / sy.sum(0).replace(0, np.nan)) * 24 >= 1.5).sum(1)
    sh = cnt / max(int(cnt.sum()), 1)
    L.append("")
    L.append("час UTC выхода — доля всех стопов (равномерно 4.2 %): " + " · ".join(f"{h} {sh[h]:.0%} ({int(cnt[h])})" for h in range(24)))
    for h in range(24):
        rows.append({"node": name, "kind": "hour_out", "cell": str(h), "stops": int(cnt[h]), "share": float(sh[h]), "ratio": float(sh[h] * 24),
                     "years_hot": int(yh[h]), "hot": bool(sh[h] * 24 >= 1.5 and cnt[h] >= 30 and yh[h] >= 3)})
    # ячейки: месяц, час входа, день недели — доля стопов среди сделок ячейки
    for key, labels, title in (("month", MONTHS, "месяц года (по выходу)"), ("hour_in", None, "час UTC входа"), ("wd", WD, "день недели входа")):
        tk = t.copy()
        if key == "month":
            tk["month"] = tk["exit_t"].dt.month - 1
        c = cells(tk, key, labels)
        hot = c[(c["share"] >= 1.5 * base_share) & (c["stops"] >= 30)]
        L.append("")
        L.append(f"{title}: доля стопов по ячейкам — " + " · ".join(f"{i} {r['share']:.0%} ({int(r['stops'])})" for i, r in c.iterrows()))
        if not hot.empty:
            L.append(f"  ≥ 1.5 × средней ({1.5 * base_share:.1%}) и ≥ 30 стопов: " + ", ".join(f"{i} (лет с ≥ 1.5 × — {int(r['years_hot'])})" for i, r in hot.iterrows()))
        for i, r in c.iterrows():
            rows.append({"node": name, "kind": key, "cell": i, "N": int(r["N"]), "stops": int(r["stops"]), "share": float(r["share"]), "loss": float(r["loss"]),
                         "ratio": float(r["share"] / base_share) if base_share else np.nan, "years_hot": int(r["years_hot"]),
                         "hot": bool(r["share"] >= 1.5 * base_share and r["stops"] >= 30 and r["years_hot"] >= 3)})
    # худшие месяцы (год × месяц) по Σ потерь стопов
    ym = st.groupby(st["exit_t"].dt.strftime("%Y-%m")).agg(stops=("pnl", "size"), loss=("pnl", "sum")).sort_values("loss").head(6)
    L.append("")
    L.append("Худшие месяцы по Σ стопов: " + " · ".join(f"{i} {r['loss']:+.0f} ({int(r['stops'])})" for i, r in ym.iterrows()))
    return L, rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="m2_s")
    ap.add_argument("--draws", type=int, default=200)
    a = ap.parse_args()
    tr = pd.read_feather(os.path.join(OUT_DIR, a.tag, "trades.feather"))
    tr["open"] = pd.to_datetime(tr["open"], utc=True)
    tr["exit_t"] = tr["open"] + pd.to_timedelta(tr["dur_h"], unit="h")
    tr["exit_day"] = tr["exit_t"].dt.floor("D")
    tr["is_stop"] = tr["reason"] == "stop"
    tr["stop_loss"] = np.where(tr["is_stop"], tr["pnl"], 0.0)
    tr["hour_in"] = tr["open"].dt.hour
    tr["hour_out"] = tr["exit_t"].dt.hour
    tr["wd"] = tr["open"].dt.weekday
    rng = np.random.default_rng(42)
    L = [f"# Grid-Range m2 §9.2 — распределение стопов во времени (стенд {a.tag}, slip 0.02 %, IS 2022–2025, год — по выходу)", "",
         f"Причины выхода по узлам — `reason` стенда; «стоп» = стоп 3.5 ATR от первого входа. Нуль кластеров — {a.draws} розыгрышей дат стопов внутри года узла."]
    rows: List[Dict] = []
    for k, name in NODES.items():
        Lk, rk = node_block(tr[tr["node"] == k], name, rng, a.draws)
        L += Lk
        rows += rk
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT_DIR, "m2", "stops_cells.csv"), index=False)
    hot = df[df["hot"]]
    L.append("\n## Сводка «сгущений» (правило §9.2)\n")
    if hot.empty:
        L.append("Ни одной ячейки, прошедшей правило (≥ 1.5 × средней, ≥ 30 стопов, ≥ 3 из 4 лет), и кластеров выше p95 нуля нет.")
    else:
        for (kind, cell), g in hot.groupby(["kind", "cell"]):
            L.append(f"- {kind} · {cell}: узлов {g['node'].nunique()} ({', '.join(g['node'])}) — {'✓ сгущение (≥ 2 узлов)' if g['node'].nunique() >= 2 else 'один узел'}")
    md = "\n".join(L)
    open(os.path.join(OUT_DIR, "m2", "stops.md"), "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
