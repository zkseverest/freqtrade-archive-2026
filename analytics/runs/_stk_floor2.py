"""
Пол различимости AUC двумя способами из готовых перемешанных предсказаний
(журнал MACross_StackVsPair_SL_Research.md, F4/F6).

Стенд пишет пол как p95 ОРИЕНТИРОВАННОГО AUC — max(AUC, 1−AUC) по 10 перемешанным меткам.
Такой пол корректен, когда знак связи модели с меткой заранее не фиксирован. В этой ветке
знак фиксирован конструкцией (больше предсказание — выше вероятность стопа), поэтому
осмысленнее односторонний пол: p95 сырого AUC. Скрипт считает оба и сводит в одну таблицу.

Запуск:  python3 analytics/runs/_stk_floor2.py --out /tmp/floor.md
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

RUN = Path("/home/dev/trade/analytics/runs/stk1")


def _auc(y: np.ndarray, p: np.ndarray) -> float:
    """AUC; NaN при одном классе или малой выборке."""
    ok = np.isfinite(y) & np.isfinite(p)
    if ok.sum() < 10 or len(set(y[ok].tolist())) < 2:
        return float("nan")
    return float(roc_auc_score(y[ok], p[ok]))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=str(RUN))
    ap.add_argument("--arm", default="pair")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    run = Path(args.run)
    sh = pd.read_parquet(run / f"preds_shuffle_{args.arm}_s{args.seed}.parquet")
    sh["year"] = pd.DatetimeIndex(sh["date"]).year
    rows: list[dict] = []
    for (head, pair), g0 in sh.groupby(["head", "pair"]):
        groups = [(str(y), g) for y, g in g0.groupby("year")]
        groups.append(("pooled", g0[g0["year"] <= 2025]))
        for yr, g in groups:
            one, two = [], []
            for _, gs in g.groupby("sh_seed"):
                a = _auc(gs[f"y_{head}"].to_numpy(float), gs["pred"].to_numpy(float))
                if np.isfinite(a):
                    one.append(a)
                    two.append(max(a, 1.0 - a))
            if len(one) >= 5:
                rows.append({"head": head, "pair": pair, "year": yr, "n_seeds": len(one),
                             "floor_p95_1sided": round(float(np.percentile(one, 95)), 4),
                             "floor_p95_2sided": round(float(np.percentile(two, 95)), 4),
                             "shuffle_auc_median": round(float(np.median(one)), 4)})
    out = pd.DataFrame(rows)
    out.to_csv(run / f"shuffle_floor_2sided_{args.arm}_s{args.seed}.csv", index=False)

    m = pd.read_csv(run / "metrics_model.csv")
    m = m[(m["mcw"] == 10)]
    L: list[str] = []
    for head in sorted(out["head"].unique()):
        f = out[out["head"] == head]
        for kind, col in (("односторонний", "floor_p95_1sided"),
                          ("ориентированный", "floor_p95_2sided")):
            t = f.pivot_table(index="pair", columns="year", values=col)
            t.index.name = f"пол p95 ({kind}), голова {head}"
            L.append(f"\n**Пол различимости AUC, {kind}, голова `{head}`** "
                     f"(p95 по 10 перемешанным меткам; медиана pooled "
                     f"{f[f['year'] == 'pooled'][col].median():.4f}).\n")
            L.append("| " + " | ".join([t.index.name] + [str(c) for c in t.columns]) + " |")
            L.append("|" + "---|" * (len(t.columns) + 1))
            for i, r in t.iterrows():
                L.append("| " + " | ".join([str(i)] + [f"{v:.4f}" if pd.notna(v) else "—"
                                                       for v in r]) + " |")
            L.append("")
        # сравнение фактического AUC с полом
        g = m[(m["head"] == head) & (m["year"] == "pooled")]
        fl1 = f[f["year"] == "pooled"].set_index("pair")["floor_p95_1sided"]
        fl2 = f[f["year"] == "pooled"].set_index("pair")["floor_p95_2sided"]
        tab = pd.DataFrame({"пол 1-сторонний": fl1, "пол ориентированный": fl2})
        for arm in ("pair", "stack"):
            a = g[g["arm"] == arm].groupby("pair")["auc"].mean()
            tab[f"AUC {arm}"] = a
            tab[f"{arm} − пол 1-ст."] = a - fl1
        tab.index.name = f"pooled AUC против пола, голова {head}"
        L.append(f"\n**pooled-AUC против пола, голова `{head}`** (AUC — среднее по доступным "
                 f"сидам).\n")
        L.append("| " + " | ".join([tab.index.name] + [str(c) for c in tab.columns]) + " |")
        L.append("|" + "---|" * (len(tab.columns) + 1))
        for i, r in tab.iterrows():
            L.append("| " + " | ".join([str(i)] + [f"{v:.4f}" if pd.notna(v) else "—"
                                                   for v in r]) + " |")
        L.append("")
        for arm in ("pair", "stack"):
            d = (tab[f"AUC {arm}"] - fl1).dropna()
            L.append(f"Ветвь `{arm}`: пар с pooled-AUC выше одностороннего пола — "
                     f"{int((d > 0).sum())} из {len(d)}; медиана превышения {d.median():+.4f}\n")
    txt = "\n".join(L)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
        print(f"записано: {args.out}")
    print(txt[:1500])


if __name__ == "__main__":
    main()
