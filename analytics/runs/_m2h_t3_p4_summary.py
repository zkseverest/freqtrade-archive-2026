#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — сводка осей фазы 4 над носителями A / B (бриф Tier3 §4 «фаза 4»; 14.10.2026). Только для журнала директора:
ML-числа в промежуточные таблицы не идут (указание пользователя 09.10).

Вход: `p4/<tag>_eval.csv` (`_m2h_pairs_eval.py`; контроль = носитель) — по умолчанию все из t3p4 / t3p4x / t3ixm, какие есть;
метрики носителей — из `p3/t3p3{,b,c}_eval.csv` (та же схема). Дефектные конфиги (`defects.txt`) исключаются.
Экв. = ret_IS × N_yr (USDT/год при стейке 100). Правило «лучшей точки оси» = `_m2h_t3_gen.py: axis_best` (предрегистрация 09.10 02:50):
max экв. среди точек оси выше носителя по экв. И не ниже по PF мин.
Ориентиры: экв. ≥ 300, PF ср ≥ 1.5, все IS-годы ≥ 0, 2026 ≥ 0.
Выход (stdout, markdown): по носителю — метрики носителя, число точек «выше по экв. И PF мин» из всех, лучшая точка каждой оси;
затем список точек с ориентирами (все четыре).
Только stdlib. ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_p4_summary.py [--evals t3p4_eval.csv ...]
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

T3 = Path("/root/freqtrade-ai/analytics/runs/m2h/t3")
P3_EVALS = ("p3/t3p3_eval.csv", "p3/t3p3b_eval.csv", "p3/t3p3c_eval.csv")
IS = ("2022", "2023", "2024", "2025")
IXM_RE = re.compile(r"^t3ixm_[a-z0-9]+_[AB]_k([\d.]+)_m([\d.]+)$")


def num(x: str | None) -> float:
    """Число из ячейки CSV; пусто / «—» → nan."""
    try:
        return float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return float("nan")


def eq(r: dict) -> float:
    """USDT/год при стейке 100: ret_IS (%) × сделок/год."""
    return num(r.get("ret_IS")) * num(r.get("N_yr"))


def orient(r: dict) -> bool:
    """Все четыре ориентира: экв. ≥ 300, PF ср ≥ 1.5, все IS-годы ≥ 0, 2026 ≥ 0."""
    return (eq(r) >= 300 and num(r.get("PF_avg")) >= 1.5 and all(num(r.get(f"S{y}")) >= 0 for y in IS)
            and num(r.get("S2026")) >= 0)


def cell(r: dict) -> str:
    """экв. · PF мин · PF ср · 2026 Σ · сделок/год."""
    return (f"{eq(r):+.0f} · {num(r.get('PF_min')):.2f} · {num(r.get('PF_avg')):.2f} · {num(r.get('S2026')):+.0f} · "
            f"{num(r.get('N_yr')):.0f}")


def axis_tag(r: dict) -> tuple[str, str]:
    """(ось, точка) строки eval: блок `<A|B>-<ось>-<точка>`; у сетки докупки t3ixm — ось I, точка ir<k>_<m>."""
    mi = IXM_RE.match(r["cfg"])
    if mi:
        return "I", f"ir{float(mi.group(1)):g}_{float(mi.group(2)):g}"
    b = r.get("block", "").split("-")
    return (b[1], "-".join(b[2:])) if len(b) >= 3 else ("?", r["cfg"])


def read(path: Path) -> list[dict]:
    with path.open() as f:
        return list(csv.DictReader(f))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evals", nargs="*", default=["t3p4_eval.csv", "t3p4x_eval.csv", "t3ixm_eval.csv"])
    a = ap.parse_args()
    bad = set((T3 / "defects.txt").read_text().split()) if (T3 / "defects.txt").exists() else set()
    base = {r["cfg"]: r for f in P3_EVALS if (T3 / f).exists() for r in read(T3 / f)}
    rows = [r for f in a.evals if (T3 / "p4" / f).exists() for r in read(T3 / "p4" / f)
            if r.get("status") == "ok" and r["cfg"] not in bad]
    by_car: dict[str, list[dict]] = {}
    for r in rows:
        by_car.setdefault(r["control"], []).append(r)
    axes = ("S", "I", "M", "X", "XC", "RF")
    print("| пара | носитель | носитель: экв. · PF мин · PF ср · 2026 · N | выше носителя (экв. И PF мин) / точек | "
          + " | ".join(f"лучшая {ax}" for ax in axes) + " |")
    print("|---|---|---|---|" + "---|" * len(axes))
    hits: list[tuple[str, dict]] = []
    for car in sorted(by_car, key=lambda c: (by_car[c][0]["pair"], c)):
        b = base.get(car)
        if b is None:
            print(f"| {by_car[car][0]['pair']} | `{car}` | нет в p3 eval | | " + " | " * len(axes))
            continue
        be, bp = eq(b), num(b.get("PF_min"))
        up = [r for r in by_car[car] if eq(r) > be and num(r.get("PF_min")) >= bp]
        best: dict[str, dict] = {}
        for r in up:
            ax, _ = axis_tag(r)
            if ax not in best or eq(r) > eq(best[ax]):
                best[ax] = r
        cells = [f"{axis_tag(best[ax])[1]}: {cell(best[ax])}" if ax in best else "—" for ax in axes]
        print(f"| {b['pair']} | `{car}` | {cell(b)} | {len(up)} / {len(by_car[car])} | " + " | ".join(cells) + " |")
        hits += [(car, r) for r in by_car[car] if orient(r)]
    print(f"\nТочек с ориентирами (все четыре): {len(hits)}")
    for car, r in sorted(hits, key=lambda t: -eq(t[1])):
        print(f"- {r['pair']} `{r['cfg']}` ({axis_tag(r)[0]}): {cell(r)}; годы IS "
              + " / ".join(f"{num(r.get('S' + y)):+.0f}" for y in IS))


if __name__ == "__main__":
    main()
