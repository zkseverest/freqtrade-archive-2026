#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h, Итерация 0 — таблица Т0 «каденция 7 против 30» по zip (08.10.2026, бриф Tier2 §4).

Для каждого конфига эшелона 1 сравниваются zip прежней каденции (`<cfg>_<год>.zip`, переобучение раз в 7 дней)
и копии с каденцией 30 (`t2c_<cfg>_<год>.zip`): по году — сделок, Σ USDT, PF, макс. просадка кривой сделок года;
«общих» — доля сделок каденции 7 с тем же временем входа и стороной в каденции 30. Итог по конфигу: Σ IS 2022–2025,
PF ср и мин по IS-годам, 2026. Только stdlib (host-python VPS-2).

ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t2_t0.py <cfg1> <cfg2> …
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ZDIR = Path("backtest_results/m2h/m2h")
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)


def trades(z: Path) -> list[dict] | None:
    """Сделки первой стратегии из zip freqtrade; None — zip нет."""
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [t for s in d["strategy"].values() for t in s["trades"]]


def stats(tr: list[dict]) -> dict:
    """N, Σ, PF и макс. просадка кривой сделок (по времени закрытия)."""
    pa = [float(t["profit_abs"]) for t in sorted(tr, key=lambda t: t["close_timestamp"])]
    gp, gl = sum(p for p in pa if p > 0), -sum(p for p in pa if p < 0)
    eq = peak = dd = 0.0
    for p in pa:
        eq += p
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    pf = gp / gl if gl > 0 else (float("inf") if gp > 0 else float("nan"))
    return {"n": len(pa), "s": sum(pa), "pf": pf, "dd": dd}


def fmt(st: dict | None) -> str:
    if st is None:
        return "—"
    return f"{st['s']:+.0f} / {st['pf']:.2f} / {st['n']}"


def main() -> None:
    cfgs = sys.argv[1:]
    print("# Т0 — каденция 7 против 30 (сид 42, WARMUP 6, DETAIL 1h); ячейка: Σ USDT / PF / N; общих = доля сделок к7 с тем же входом в к30\n")
    print("| Конфиг | Каденция | " + " | ".join(str(y) for y in YEARS) + " | Σ IS | PF ср IS | PF мин IS | DD макс | общих IS |")
    print("|---" * (len(YEARS) + 7) + "|")
    for c in cfgs:
        res: dict[str, dict[int, dict | None]] = {"7": {}, "30": {}}
        common_n = base_n = 0
        for y in YEARS:
            a, b = trades(ZDIR / f"{c}_{y}.zip"), trades(ZDIR / f"t2c_{c}_{y}.zip")
            res["7"][y] = stats(a) if a is not None else None
            res["30"][y] = stats(b) if b is not None else None
            if a is not None and b is not None and y in IS:
                kb = {(t["open_timestamp"], bool(t.get("is_short"))) for t in b}
                base_n += len(a)
                common_n += sum((t["open_timestamp"], bool(t.get("is_short"))) in kb for t in a)
        for cad in ("7", "30"):
            r = res[cad]
            iss = [r[y] for y in IS if r[y] is not None]
            s_is = sum(x["s"] for x in iss)
            pfs = [x["pf"] for x in iss if x["pf"] == x["pf"]]
            dd = max((r[y]["dd"] for y in YEARS if r[y] is not None), default=float("nan"))
            pf_avg = sum(min(p, 10.0) for p in pfs) / len(pfs) if pfs else float("nan")
            com = f"{100 * common_n / base_n:.0f} %" if cad == "30" and base_n else ""
            print(f"| {c} | {cad} | " + " | ".join(fmt(r[y]) for y in YEARS)
                  + f" | {s_is:+.0f} | {pf_avg:.2f} | {min(pfs) if pfs else float('nan'):.2f} | {dd:.0f} | {com} |")


if __name__ == "__main__":
    main()
