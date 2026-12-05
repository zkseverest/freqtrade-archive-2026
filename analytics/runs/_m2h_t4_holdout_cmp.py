#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_holdout_cmp.py` (не меняется): фаза 5, hold-out против исходного объекта для OP / SUI. Отличия:
  • hold-out наборов эшелона 4 (бриф §4 фаза 5): OP — признаки голов отобраны на 2023–2024, SUI — на 2024 (один год, пометка); проверка у обеих пар — 2025;
  • метрики — `_m2h_t4_table.row` (IS = окно ML пары: OP 2024–2025, SUI 2025 — один год; экв. — формула брифа §1); колонки «окно IS (ML)» и «отбор HO»;
    годы в строке — IS-годы окна ML пары, а не 2022–2025;
  • пары объектов: `t4p5h_<so>` ↔ `t4p4c_<so>` / `t4p4cx_<so>` (комбо C1–C6; C6 расширенного движка пишется под `t4p4c_*_C6`, батч `t4p4cx`) или `t4p4_<so>` (ось);
    запасные префиксы `t4p3_` / `t4p3b_` / `t4p3c_` — для К2-объектов фазы 3 (`_m2h_t4_gen.p5_objects` их включает; в эшелоне 3 такие строки молча выпадали);
  • hold-out с расширенным движком (`t4p5hx`, C6 / XC / RF) пишет те же имена `t4p5h_<so>` — сравниваются тем же правилом.
Ниже — шапка эшелона 3 (логика та же).

Эшелон 3 MACross-2h, фаза 5 — hold-out против исходного объекта (копия `_m2h_t2_holdout_cmp.py` 15.10.2026): признаки голов отобраны на 2022–2024 (`t3p5h_*`), смотреть 2025.
Пара объектов: `t3p5h_<so>` ↔ `t3p4c_<so>` (комбо C1–C6; в эшелоне 3 C6 тоже лежат под `t3p4c_` — батч `T3P4CX` писал конфиги `t3p4c_*_C6`;
запасной вариант — `t3p4cx_<so>`, если такой zip появится) или `t3p4_<so>` (ось). Ветка U2 (`t3p5uh_` ↔ `t3u_`) убрана — в эшелоне 3 таких конфигов нет.
Метрики — `_m2h_t3_table.row` (экв. — формула брифа). `--cfgs` — проверить вручную названные hold-out-конфиги (в т. ч. ещё без zip 2025, строки неполные).
Только stdlib (host-python VPS-2). ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_holdout_cmp.py [--cfgs t4p5h_… …] [--csv out.csv] > holdout_cmp.md
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _m2h_t4_table as T  # noqa: E402
from _m2h_t4_win import is_years, pair_of  # noqa: E402  окна лет по паре и классу (бриф §1.1)

CHECK_YEAR = 2025                                                   # год проверки hold-out у обеих пар (бриф §4 фаза 5)
HO_SEL = {"OP": "2023–2024", "SUI": "2024 (один год)"}              # годы отбора признаков hold-out (`_m2h_t4_gen.HO_TR`)


def orig_of(ho: str) -> str:
    """Исходный объект для hold-out-конфига: первый префикс, у которого есть zip 2025 (иначе — основной префикс)."""
    so = ho.split("_", 1)[1]
    pres = ("t4p4c_", "t4p4cx_") if re.search(r"_C\d$", so) else ("t4p4_", "t4p3_", "t4p3b_", "t4p3c_")
    for pre in pres:
        if (T.ZDIR / f"{pre}{so}_{CHECK_YEAR}.zip").exists():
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
    # только hold-out (`t4p5h_*`, по готовому zip 2025) или вручную названные конфиги
    hos = sorted(set(manual)) if manual else sorted({p.name.rsplit("_", 1)[0] for p in T.ZDIR.glob(f"t4p5h_*_{CHECK_YEAR}.zip")})
    rows = []
    for ho in hos:
        o = orig_of(ho)
        if not (T.ZDIR / f"{o}_{CHECK_YEAR}.zip").exists():
            continue
        pair = pair_of(o)
        isy = is_years(pair, True)                                  # эшелон 3: T.IS = 2022–2025
        a, b = T.row(o), T.row(ho)
        rows.append({"pair": pair, "win": a["win"], "ho_sel": HO_SEL.get(pair, "?"), "orig": o, "ho": ho,
                     "o2025": a[str(CHECK_YEAR)], "h2025": b[str(CHECK_YEAR)],
                     "o_eq": a["eq100_year"], "h_eq": b["eq100_year"], "o_pfmin": a["pf_min"], "h_pfmin": b["pf_min"],
                     "o_pfavg": a["pf_avg"], "h_pfavg": b["pf_avg"], "o26": a["s2026"], "h26": b["s2026"],
                     "o_years": " | ".join(a[str(y)] for y in isy), "h_years": " | ".join(b[str(y)] for y in isy)})
    print(f"| Пара | окно IS (ML) | отбор HO | Объект (исходный) | {CHECK_YEAR} исходный | {CHECK_YEAR} hold-out | экв. исх. / HO | PF мин исх. / HO | "
          "PF ср исх. / HO | 2026 исх. / HO |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (r["pair"], r["orig"])):
        print(f"| {r['pair']} | {r['win']}{' (IS = 1 год)' if '–' not in r['win'] else ''} | {r['ho_sel']} | `{r['orig']}` | {r['o2025']} | {r['h2025']} | "
              f"{r['o_eq']:+.0f} / {r['h_eq']:+.0f} | {r['o_pfmin']:.2f} / {r['h_pfmin']:.2f} | "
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
