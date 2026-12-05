#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h, фаза 5 — hold-out против исходного объекта (09.10.2026): признаки голов отобраны на 2022–2024 (`t2p5h_*` / `t2p5uh_*`), смотреть 2025.
Пара объектов: `t2p5h_<so>` ↔ `t2p4c_<so>` (комбо C1–C6) или `t2p4_<so>` (ось); `t2p5uh_<so>` ↔ `t2u_<so>`. Метрики — `_m2h_t2_table.row` (экв. — формула брифа).
Только stdlib (host-python VPS-2). ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t2_holdout_cmp.py [--csv out.csv] > holdout_cmp.md
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t2_table as T  # noqa: E402


def orig_of(ho: str) -> str:
    """Исходный объект для hold-out-конфига."""
    if ho.startswith("t2p5uh_"):
        return "t2u_" + ho.split("_", 1)[1]
    so = ho.split("_", 1)[1]
    return ("t2p4c_" if re.search(r"_C\d$", so) else "t2p4_") + so


def main() -> None:
    # только hold-out (маска `t2p5*h_*` захватывала бы и `t2p5b_dash_…` — «dash_» содержит «h_»)
    hos = sorted({p.name.rsplit("_", 1)[0] for pre in ("t2p5h_", "t2p5uh_") for p in T.ZDIR.glob(f"{pre}*_2025.zip")})
    rows = []
    for ho in hos:
        o = orig_of(ho)
        if not (T.ZDIR / f"{o}_2025.zip").exists():
            continue
        a, b = T.row(o), T.row(ho)
        rows.append({"pair": o.split("_")[1].upper(), "orig": o, "ho": ho, "o2025": a["2025"], "h2025": b["2025"],
                     "o_eq": a["eq100_year"], "h_eq": b["eq100_year"], "o_pfmin": a["pf_min"], "h_pfmin": b["pf_min"],
                     "o_pfavg": a["pf_avg"], "h_pfavg": b["pf_avg"], "o26": a["s2026"], "h26": b["s2026"],
                     "o_years": " | ".join(a[str(y)] for y in T.IS), "h_years": " | ".join(b[str(y)] for y in T.IS)})
    print("| Пара | Объект (исходный) | 2025 исходный | 2025 hold-out | экв. исх. / HO | PF мин исх. / HO | PF ср исх. / HO | 2026 исх. / HO |")
    print("|---|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r["pair"], r["orig"])):
        print(f"| {r['pair']} | `{r['orig']}` | {r['o2025']} | {r['h2025']} | {r['o_eq']:+.0f} / {r['h_eq']:+.0f} | {r['o_pfmin']:.2f} / {r['h_pfmin']:.2f} | "
              f"{r['o_pfavg']:.2f} / {r['h_pfavg']:.2f} | {r['o26']:+.0f} / {r['h26']:+.0f} |")
    if "--csv" in sys.argv:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
