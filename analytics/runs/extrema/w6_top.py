#!/usr/bin/env python3
"""
Extrema_Swing цикл 4 — w6 (бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3 w6): таблица лучших узлов стенда в формате пользователя —
«Узел (словами), ТФ, 2022, 2023, 2024, 2025, 2026 (Σ / PF / N), USDT в год, PF ср, PF мин, DD, Капитал ×3, Капитал ×5, Топ-10 дней»; две сортировки —
по PF ср. и по PF мин.; только узлы с N ≥ 100 в каждом году IS.

    python3 analytics/runs/extrema/w6_top.py --json a.json,b.json --nodes @x.txt,@y.txt --out runs/extrema/z/w6/top_w6.md --top 12
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Dict, List

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema.w_tables import IS_YEARS, YEARS, words  # noqa: E402


def cell(y: Dict) -> str:
    pf = y["pf"]
    pfs = "—" if pf is None or not math.isfinite(pf) else f"{pf:.2f}"
    return f"{y['sum']:+.0f} / {pfs} / {y['n']}"


def table(rows: List[tuple], title: str) -> List[str]:
    md = [f"### {title}\n",
          "| # | Узел (словами) | ТФ | 2022 | 2023 | 2024 | 2025 | 2026 (янв–сен) | USDT в год | PF ср | PF мин | DD K2′ | Капитал ×3 | Капитал ×5 | Топ-10 дней | класс |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, (nid, m) in enumerate(rows, 1):
        Y = m["years"]
        tf = dict(x.split("=", 1) for x in nid.split("|"))["tf"]
        md.append(f"| {i} | {words(nid)} | {tf} | " + " | ".join(cell(Y[str(y)]) for y in YEARS) +
                  f" | {m['usdt_per_year']:+.0f} | {m['pf_mean']:.2f} | {m['pf_min']:.2f} | {m['dd_k2_is']:.0f} | "
                  f"{100 * m['ret_cap3']:.1f} % | {100 * m['ret_cap5']:.1f} % | {100 * m.get('top10_days_share', float('nan')):.0f} % | {m['cls']} |")
    md.append("")
    return md


def main() -> None:
    ap = argparse.ArgumentParser(description="w6: лучшие узлы стенда")
    ap.add_argument("--json", required=True)
    ap.add_argument("--nodes", required=True, help="@файл,@файл")
    ap.add_argument("--out", required=True)
    ap.add_argument("--top", type=int, default=12)
    a = ap.parse_args()
    res: Dict[str, Dict] = {}
    for fp in a.json.split(","):
        res.update(json.loads(Path(fp).read_text(encoding="utf-8")))
    ids: List[str] = []
    for spec in a.nodes.split(","):
        ids += [x.strip() for x in Path(spec.lstrip("@")).read_text().splitlines() if x.strip()]
    ids = list(dict.fromkeys(ids))
    pool = [(x, res[x]) for x in ids if x in res and res[x].get("cls") not in (None, "empty")
            and min(res[x]["years"][str(y)]["n"] for y in IS_YEARS) >= 100]
    by_mean = sorted(pool, key=lambda r: (-r[1]["pf_mean"], -r[1]["pf_min"]))[:a.top]
    by_min = sorted(pool, key=lambda r: (-r[1]["pf_min"], -r[1]["is_sum"]))[:a.top]
    by_cap = sorted(pool, key=lambda r: -r[1]["ret_cap3"])[:a.top]
    md = [f"# Extrema цикл 4 — лучшие узлы стенда (пул {len(pool)} узлов с N ≥ 100 в каждом году IS из {len(ids)}; шорт, 36 пар, стейк 100 × 3; "
          "годы — Σ USDT / PF / N; DD — K2′; капитал ×3 = пик маржи + 2 × DD K2′)\n"]
    md += table(by_mean, f"По PF ср. (топ-{a.top})")
    md += table(by_min, f"По PF мин. (топ-{a.top})")
    md += table(by_cap, f"По доходу на капитал × 3 (топ-{a.top}, справочно)")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"пул {len(pool)} из {len(ids)}")


if __name__ == "__main__":
    main()
