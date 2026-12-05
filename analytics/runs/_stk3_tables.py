"""
Markdown-таблицы сессии 3 (§14 журнала ветки «стек против попарного»).

Собирает из выходов `_stk_audit_report.py` (`<prefix>_pooled.csv`, `<prefix>_fit.csv`,
`<prefix>_money.csv`, `<prefix>_anchor.csv`, `<prefix>_bootstrap.csv`) таблицы для журнала:
  capacity — «конфигурация × ветвь»: AUC по годам, число деревьев/листа, AUC на обучении, разрыв R8;
  money    — деньги в R по q для заданных конфигураций;
  boot     — парный bootstrap Δ AUC.

ЗАПУСК
  python3 analytics/runs/_stk3_tables.py --dir analytics/runs/stk3 --prefix s3 --what capacity
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def capacity_table(d: Path, prefix: str, scopes: list[str]) -> None:
    """Таблица «конфигурация × ветвь»: gate-space AUC по годам + режим обучения."""
    p = pd.read_csv(d / f"{prefix}_pooled.csv")
    f = pd.read_csv(d / f"{prefix}_fit.csv")
    g = p[p.scope.isin(scopes)]
    if g.empty:
        print("нет строк для заданных scope")
        return
    m = g.pivot_table(index=["arm", "tag"], columns="scope", values="auc_gate")
    r = g.pivot_table(index=["arm", "tag"], columns="scope", values="auc_raw")
    cols = [c for c in ["rows_med", "trees_med", "mcw_med", "train_auc", "gap", "es_share"]
            if c in f.columns]
    ff = f.groupby(["arm", "tag"])[cols].mean()
    t = m.join(r, rsuffix="_raw").join(ff).reset_index()
    last = scopes[-1]
    year_cols = scopes[:-1]
    for arm, title in (("pair", "Ветвь P (попарно)"), ("stack", "Ветвь S (стек 9 пар)")):
        s = t[t.arm == arm].sort_values(last, ascending=False)
        if s.empty:
            continue
        print(f"\n**{title}** (сортировка по gate-space `{last}`):\n")
        head = " | ".join(year_cols)
        print(f"| конфигурация | {head} | {last} | сырой {last} | строк | деревьев | "
              f"лист (шт) | AUC обуч. | разрыв R8 | ES сраб. |")
        print("|---" * (6 + len(year_cols)) + "|---|---|---|" if False else
              "|" + "---|" * (9 + len(year_cols)))
        for _, x in s.iterrows():
            ys = " | ".join(f"{x[c]:.4f}" for c in year_cols)
            es = f"{x.es_share:.0%}" if "es_share" in s.columns and pd.notna(x.get("es_share")) else "—"
            print(f"| `{x.tag}` | {ys} | **{x[last]:.4f}** | {x[f'{last}_raw']:.4f} | "
                  f"{x.rows_med:.0f} | {x.trees_med:.0f} | {x.mcw_med:.0f} | "
                  f"{x.train_auc:.4f} | {x.gap:.4f} | {es} |")


def money_table(d: Path, prefix: str, keys: list[tuple[str, str]]) -> None:
    """Деньги в R (ΣR / PF_R / WR / maxDD) по q для заданных конфигураций."""
    m = pd.read_csv(d / f"{prefix}_money.csv")
    sub = m[[(a, t) in keys for a, t in zip(m.arm, m.tag)]]
    base = sub[sub.gate == "base"].head(1)
    print("\n| ветвь | конфигурация | гейт | q | N | ΣR | PF_R | WR | maxDD_R |")
    print("|---|---|---|---|---|---|---|---|---|")
    for _, x in base.iterrows():
        print(f"| — | база (все кресты) | base | — | {x.n:.0f} | {x.sumR:.2f} | "
              f"{x.pf_r:.3f} | {x.wr:.4f} | {x.maxdd_r:.2f} |")
    for _, x in sub[sub.gate.astype(str).str.startswith("vol_rank")].drop_duplicates("gate").iterrows():
        print(f"| — | правило `{x.gate}` | rule | — | {x.n:.0f} | {x.sumR:.2f} | "
              f"{x.pf_r:.3f} | {x.wr:.4f} | {x.maxdd_r:.2f} |")
    for _, x in sub[sub.gate == "model"].sort_values(["arm", "tag", "q"]).iterrows():
        print(f"| {x.arm} | `{x.tag}` | model | {x.q:.0f} | {x.n:.0f} | {x.sumR:.2f} | "
              f"{x.pf_r:.3f} | {x.wr:.4f} | {x.maxdd_r:.2f} |")


def boot_table(d: Path, prefix: str) -> None:
    """Парный bootstrap Δ gate-space AUC (b − a) по сидам и периодам."""
    b = pd.read_csv(d / f"{prefix}_bootstrap.csv")
    print("\n| сравнение (b − a) | сид | период | N | AUC a | AUC b | Δ | CI95 | P(Δ>0) |")
    print("|---|---|---|---|---|---|---|---|---|")
    for _, x in b.iterrows():
        print(f"| `{x['compare']}` | {x.seed} | {x.scope} | {x.n} | {x.auc_a:.4f} | "
              f"{x.auc_b:.4f} | **{x.delta:+.4f}** | [{x.ci_lo:+.4f}; {x.ci_hi:+.4f}] | {x.p_gt0:.3f} |")


def main() -> None:
    ap = argparse.ArgumentParser(description="Markdown-таблицы сессии 3")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--prefix", default="s3")
    ap.add_argument("--what", default="capacity", choices=["capacity", "money", "boot"])
    ap.add_argument("--scopes", default="2023,2024,IS")
    ap.add_argument("--keys", default="", help="'arm:tag,arm:tag' для таблицы денег")
    args = ap.parse_args()

    d = Path(args.dir)
    if args.what == "capacity":
        capacity_table(d, args.prefix, [s.strip() for s in args.scopes.split(",") if s.strip()])
    elif args.what == "money":
        keys = [tuple(k.split(":")) for k in args.keys.split(",") if k]
        money_table(d, args.prefix, keys)
    else:
        boot_table(d, args.prefix)


if __name__ == "__main__":
    main()
