#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h, фаза 5 — hold-out против исходного объекта (копия `_m2h_t2_holdout_cmp.py` 15.10.2026): признаки голов отобраны на 2022–2024 (`t3p5h_*`), смотреть 2025.
Пара объектов: `t3p5h_<so>` ↔ `t3p4c_<so>` (комбо C1–C6; в эшелоне 3 C6 тоже лежат под `t3p4c_` — батч `T3P4CX` писал конфиги `t3p4c_*_C6`;
запасной вариант — `t3p4cx_<so>`, если такой zip появится) или `t3p4_<so>` (ось). Ветка U2 (`t3p5uh_` ↔ `t3u_`) убрана — в эшелоне 3 таких конфигов нет.
Метрики — `_m2h_t3_table.row` (экв. — формула брифа). `--cfgs` — проверить вручную названные hold-out-конфиги (в т. ч. ещё без zip 2025, строки неполные).
Только stdlib (host-python VPS-2). ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_holdout_cmp.py [--cfgs t3p5h_… …] [--csv out.csv] > holdout_cmp.md
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t3_table as T  # noqa: E402


def orig_of(ho: str) -> str:
    """Исходный объект для hold-out-конфига: первый префикс, у которого есть zip 2025 (иначе — основной префикс)."""
    so = ho.split("_", 1)[1]
    pres = ("t3p4c_", "t3p4cx_") if re.search(r"_C\d$", so) else ("t3p4_",)
    for pre in pres:
        if (T.ZDIR / f"{pre}{so}_2025.zip").exists():
            return pre + so
    return pres[0] + so


def cli_list(flag: str) -> list[str]:
    """Значения флага `flag` из sys.argv до следующего `--…`."""
    if flag not in sys.argv:
        return []
    out = []
    for x in sys.argv[sys.argv.index(flag) + 1:]:
        if x.startswith("--"):
            break
        out.append(x)
    return out


def main() -> None:
    manual = cli_list("--cfgs")
    # только hold-out (`t3p5h_*`, по готовому zip 2025) или вручную названные конфиги
    hos = sorted(set(manual)) if manual else sorted({p.name.rsplit("_", 1)[0] for p in T.ZDIR.glob("t3p5h_*_2025.zip")})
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
    if manual:
        # при ручном списке — какие годы hold-out уже посчитаны (неполные строки не путать с готовыми)
        for ho in hos:
            print(f"<!-- {ho}: годы с zip — {', '.join(str(y) for y in T.YEARS if (T.ZDIR / f'{ho}_{y}.zip').exists()) or 'нет'} -->")
    if "--csv" in sys.argv and rows:
        with open(sys.argv[sys.argv.index("--csv") + 1], "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
