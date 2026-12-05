"""
Grid-Range m2 (бриф §9.1 п. 1): приёмка сводного дампа — стенд `m2_s` (15 узлов сводки + базы, slip 0.02 %, 2022–2026, дамп pred/m2_top15) против сводки пользователя
`out/m1_interim_top15.md` (ячейки года «Σ / PF / N», 2026 «Σ (N сд.)», просадка). Совпадение: Σ ±1 USDT, PF ±0.01, N точно; иначе — строка ✗.

    bash runs/run_py.sh analytics/runs/grid_range/gl_m2_accept.py --tag m2_s
Выход: out/<tag>/accept.md, строка ACCEPT_OK / ACCEPT_FAIL.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from typing import Dict, List

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_digest import max_dd, pf  # noqa: E402

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
YEARS = [2022, 2023, 2024, 2025]


def parse_summary(path: str) -> List[Dict]:
    """Строки сводки: № → {год: (Σ, PF, N)}, 2026 (Σ, N), просадка."""
    rows = []
    for line in open(path):
        if not re.match(r"^\| \d+ \|", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        r: Dict = {"num": int(cells[0])}
        for k, y in enumerate(YEARS):
            s, p, n = [x.strip() for x in cells[3 + k].split("/")]
            r[y] = (float(s.replace("+", "")), float(p), int(n))
        m = re.match(r"([+-]?\d+) \((\d+) сд\.\)", cells[7])
        r[2026] = (float(m.group(1)), int(m.group(2)))
        r["dd"] = float(cells[12])
        rows.append(r)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--summary", default=os.path.join(OUT_DIR, "m1_interim_top15.md"))
    a = ap.parse_args()
    tr = pd.read_feather(os.path.join(OUT_DIR, a.tag, "trades.feather"))
    lines = [f"# Приёмка сводного дампа: стенд {a.tag} против сводки пользователя (Σ ±1, PF ±0.01, N точно)", "",
             "| № | 2022 стенд / сводка | 2023 | 2024 | 2025 | 2026 Σ (N) | DD | ✓ |", "|---|---|---|---|---|---|---|---|"]
    bad = 0
    for r in parse_summary(a.summary):
        t = tr[tr["node"] == r["num"] - 1]
        ok = True
        cells = []
        for y in YEARS:
            ty = t[t["year"] == y]
            s, p, n = float(ty["pnl"].sum()), pf(ty["pnl"]), len(ty)
            hit = abs(s - r[y][0]) <= 1.0 and abs(round(p, 2) - r[y][1]) <= 0.011 and n == r[y][2]
            ok &= hit
            cells.append(f"{s:+.0f} / {p:.2f} / {n} {'=' if hit else '≠ ' + '/'.join(str(x) for x in r[y])}")
        t26 = t[t["year"] == 2026]
        s26, n26 = float(t26["pnl"].sum()), len(t26)
        h26 = abs(s26 - r[2026][0]) <= 1.0 and n26 == r[2026][1]
        dd = max_dd(t[t["year"].isin(YEARS)])
        hdd = abs(dd - r["dd"]) <= 1.0
        ok &= h26 and hdd
        bad += 0 if ok else 1
        lines.append(f"| {r['num']} | " + " | ".join(cells) + f" | {s26:+.0f} ({n26}) {'=' if h26 else '≠ ' + str(r[2026])} | {dd:.0f} {'=' if hdd else '≠ ' + str(r['dd'])} | "
                     f"{'✓' if ok else '✗'} |")
    lines.append("")
    lines.append(f"строк ✗: {bad}")
    md = "\n".join(lines)
    open(os.path.join(OUT_DIR, a.tag, "accept.md"), "w").write(md)
    print(md)
    print("ACCEPT_OK" if bad == 0 else "ACCEPT_FAIL")


if __name__ == "__main__":
    main()
