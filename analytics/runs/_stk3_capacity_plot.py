"""
Кривые «OOS по ёмкости» для сессии 3 (§14.4 п. 3).

По осям: ёмкость модели (число деревьев × ограничение листа, в порядке возрастания
эффективной сложности) → pooled gate-space AUC; отдельные линии для ветви P и ветви S,
две панели — выборка отбора (2023–2024) и удержанные годы (2025+2026).

ЗАПУСК
  python3 analytics/runs/_stk3_capacity_plot.py \
      --dir analytics/runs/stk3 --prefix-is s3 --prefix-oos s3oos \
      --out user-data-ai/strategies/MACross_StackVsPair_SL_capacity.png
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

#: Порядок конфигураций сетки по возрастанию эффективной сложности (лист крупнее → проще).
GRID_ORDER: list[str] = [
    "g_d2_n100_f20", "g_d4_n100_f20", "g_d6_n100_f20",
    "g_d2_n400_f20", "g_d4_n400_f20", "g_d6_n400_f20",
    "g_d2_n100_f05", "g_d4_n100_f05", "g_d6_n100_f05",
    "g_d2_n400_f05", "g_d4_n400_f05", "g_d6_n400_f05",
    "v0",
]
ES_ORDER: list[str] = ["es_d2_f20", "es_d4_f20", "es_d6_f20",
                       "es_d2_f05", "es_d4_f05", "es_d6_f05"]


def series(pooled: pd.DataFrame, arm: str, tags: list[str], scope: str) -> list[float]:
    """Средний по сидам gate-space AUC для набора конфигураций одной ветви."""
    out = []
    for t in tags:
        g = pooled[(pooled.arm == arm) & (pooled.tag == t) & (pooled.scope == scope)]
        out.append(float(g.auc_gate.mean()) if len(g) else float("nan"))
    return out


def panel(ax, pooled: pd.DataFrame, scope: str, title: str, anchor: float | None) -> None:
    """Одна панель: сетка (сплошная) и ранняя остановка (пунктир) для обеих ветвей."""
    x = range(len(GRID_ORDER))
    for arm, color, label in (("pair", "#C05746", "ветвь P (попарно)"),
                              ("stack", "#2E6F95", "ветвь S (стек)")):
        ax.plot(list(x), series(pooled, arm, GRID_ORDER, scope), "o-", color=color,
                label=f"{label}, сетка", linewidth=1.8, markersize=4)
        es_vals = series(pooled, arm, ES_ORDER, scope)
        ax.plot(list(range(len(ES_ORDER))), es_vals, "s--", color=color, alpha=0.55,
                label=f"{label}, ранняя остановка", linewidth=1.4, markersize=4)
    ax.axhline(0.5, color="#888", linewidth=0.8, linestyle=":")
    if anchor is not None:
        ax.axhline(anchor, color="#4A7C59", linewidth=1.2, linestyle="-.",
                   label=f"якорь vol_rank_200 ({anchor:.3f})")
    ax.set_xticks(list(x))
    ax.set_xticklabels(GRID_ORDER, rotation=60, ha="right", fontsize=7)
    ax.set_title(title, fontsize=10)
    ax.set_ylabel("pooled gate-space AUC")
    ax.grid(alpha=0.25)
    ax.legend(fontsize=7, loc="lower left")


def main() -> None:
    ap = argparse.ArgumentParser(description="Кривые OOS по ёмкости (§14.4 п. 3)")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--prefix-is", dest="prefix_is", default="s3")
    ap.add_argument("--prefix-oos", dest="prefix_oos", default="s3oos")
    ap.add_argument("--anchor-is", dest="anchor_is", type=float, default=None)
    ap.add_argument("--anchor-oos", dest="anchor_oos", type=float, default=None)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    d = Path(args.dir)
    p_is = pd.read_csv(d / f"{args.prefix_is}_pooled.csv")
    p_oos = pd.read_csv(d / f"{args.prefix_oos}_pooled.csv")

    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.6), sharey=True)
    panel(axes[0], p_is, "IS", "Выборка отбора: 2023 + 2024", args.anchor_is)
    panel(axes[1], p_oos, "IS", "Удержанные годы: 2025 + 2026", args.anchor_oos)
    fig.suptitle("MACross 4h, стоп-голова: OOS по ёмкости модели "
                 "(события-only, набор 14, сиды усреднены)", fontsize=11)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.text(0.5, 0.005, "подписи оси — конфигурации сетки (лист 20 % → 5 %, слева направо "
                         "растёт эффективная сложность); пунктир — ранняя остановка в порядке "
                         + ", ".join(ES_ORDER), ha="center", fontsize=7.5)
    out = Path(args.out)
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"сохранено: {out}")


if __name__ == "__main__":
    main()
