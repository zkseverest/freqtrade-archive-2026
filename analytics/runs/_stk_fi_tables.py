"""
Markdown-таблицы теста важности П1–П3 для журнала MACross_StackVsPair_SL_Research.md (§3.5).

Читает `fi_concordance.csv` и `fi_ranks.csv`, собранные `_stk_concordance.py`, и печатает
матрицы ранговых корреляций между парами (Spearman / Kendall τ / взвешенный τ), устойчивость
рангов внутри пары по годам, сопоставление рейтинга стека с рейтингами пар и средние ранги
признаков. Вердиктов не выставляет — только числа.

Запуск:  python3 analytics/runs/_stk_fi_tables.py --out /tmp/f7.md
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

RUN = Path("/home/dev/trade/analytics/runs/stk1")


def _md(df: pd.DataFrame, nd: int = 3) -> list[str]:
    """DataFrame → строки markdown-таблицы."""
    cols = list(df.columns)
    out = ["| " + " | ".join([df.index.name or ""] + [str(x) for x in cols]) + " |",
           "|" + "---|" * (len(cols) + 1)]
    for i, row in df.iterrows():
        cells = []
        for x in cols:
            v = row[x]
            if isinstance(v, (int, float, np.floating)) and pd.notna(v):
                cells.append(f"{v:.{nd}f}")
            else:
                cells.append("—" if pd.isna(v) else str(v))
        out.append("| " + " | ".join([str(i)] + cells) + " |")
    out.append("")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default=str(RUN))
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    run = Path(args.run)
    c = pd.read_csv(run / "fi_concordance.csv")
    r = pd.read_csv(run / "fi_ranks.csv")
    L: list[str] = []

    for head in ("sl", "tp"):
        b = c[(c["head"] == head) & (c["kind"] == "BETWEEN")]
        if b.empty:
            continue
        pairs = sorted(set(b["pair_a"]) | set(b["pair_b"]))
        for metric, name in (("spearman", "Spearman"), ("kendall", "Kendall τ"),
                             ("wkendall", "взвешенный τ")):
            m = pd.DataFrame(index=pairs, columns=pairs, dtype=float)
            for _, row in b.iterrows():
                m.loc[row["pair_a"], row["pair_b"]] = row[metric]
                m.loc[row["pair_b"], row["pair_a"]] = row[metric]
            for p in pairs:
                m.loc[p, p] = 1.0
            m.index.name = f"{name}, голова {head}"
            L.append(f"\n**Матрица ранговой корреляции важности между парами — {name}, "
                     f"голова `{head}`.** Медиана внедиагонали **{b[metric].median():.3f}**, "
                     f"размах {b[metric].min():.3f}…{b[metric].max():.3f}.\n")
            L += _md(m)
        w = c[(c["head"] == head) & (c["kind"].str.startswith("WITHIN"))].copy()
        w["pair"] = w["kind"].str.split(":").str[1]
        w["years"] = w["kind"].str.split(":").str[2]
        for metric, name in (("spearman", "Spearman"), ("kendall", "Kendall τ"),
                             ("wkendall", "взвешенный τ")):
            t = w.pivot_table(index="pair", columns="years", values=metric)
            t["медиана"] = t.median(axis=1)
            t.index.name = f"внутри пары, {name}, голова {head}"
            L.append(f"**Устойчивость рангов внутри пары между годами — {name}, "
                     f"голова `{head}`.** Медиана по всем ячейкам **{w[metric].median():.3f}**.\n")
            L += _md(t)
        s = c[(c["head"] == head) & (c["kind"] == "STACK_VS_PAIR")]
        if not s.empty:
            t = s.set_index("pair_b")[["spearman", "kendall", "wkendall"]]
            t.index.name = f"стек против пары, голова {head}"
            L.append(f"**Рейтинг ветви S против рейтинга каждой пары ветви P, голова `{head}`.** "
                     f"Медиана Spearman **{s['spearman'].median():.3f}**.\n")
            L += _md(t)
        rr = r[(r["head"] == head) & (r["arm"] == "pair")]
        t = rr.pivot_table(index="feature", columns="pair", values="rank_pooled")
        st = r[(r["head"] == head) & (r["arm"] == "stack")].set_index("feature")["rank_pooled"]
        t.insert(0, "STACK", st)
        t["медиана по парам"] = t[[x for x in t.columns if x != "STACK"]].median(axis=1)
        t = t.sort_values("медиана по парам")
        t.index.name = f"средний ранг признака, голова {head}"
        L.append(f"**Средний ранг признаков по окнам IS 2023–2025, голова `{head}`** "
                 f"(1 = самый важный; колонка STACK — ветвь S, информационно).\n")
        L += _md(t, 2)

    txt = "\n".join(L)
    if args.out:
        Path(args.out).write_text(txt, encoding="utf-8")
        print(f"записано: {args.out} ({len(txt)} символов)")
    else:
        print(txt)


if __name__ == "__main__":
    main()
