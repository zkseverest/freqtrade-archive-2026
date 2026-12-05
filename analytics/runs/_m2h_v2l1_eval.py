#!/usr/bin/env python3
"""MACross-2H, фабрика v2, этап 2: оценка линеек надстроек (батч v2l1) против базы-чемпиона пары.

Критерии брифа §5 (пре-регистрация):
  гейт  — PF ≥ 1.15 в каждом IS-году (2022–2025); год с 0 сделок = гейт не взят (помечается);
  К1    — Σ IS > Σ IS базы пары;
  К2    — maxDD ≤ maxDD базы × 1.5 (maxDD = максимум абсолютной просадки среди IS-годов по txt);
  К3    — плацебо (отдельный скрипт, здесь не считается).
2021 и 2026 — всегда в таблице (аннотация), в критерии не входят.

Запуск на VPS-2 (docker python):
  python3 analytics/runs/_m2h_v2l1_eval.py [--batch v2l1] [--base-batch v2b]
Выход: analytics/runs/m2h/v2_lines/<batch>_eval.csv / _pairs.csv / _families.csv / _eval.txt
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd

YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
IS_YEARS = [2022, 2023, 2024, 2025]
GATE = 1.15
DD_MULT = 1.5

# код линейки → (семейство, описание)
FAMILY: dict[str, tuple[str, str]] = {
    "tc33": ("L1", "трейл ⅓ TP"), "tc50": ("L1", "трейл ½ TP"), "tc100": ("L1", "трейл = TP"),
    "atr10": ("L1", "ATR10"), "atr20": ("L1", "ATR20"),
    "dq50": ("L2a", "dtrend q0.50"), "dq67": ("L2a", "dtrend q0.67"), "dq75": ("L2a", "dtrend q0.75"),
    "em30": ("L2b", "EmV p30"), "em40": ("L2b", "EmV p40"), "em50": ("L2b", "EmV p50"),
    "dwa": ("L2c", "по недельному тренду"), "dwc": ("L2c", "против недельного"), "dda": ("L2c", "по дневному тренду"),
    "long": ("L2d", "только long"), "short": ("L2d", "только short"),
    "time": ("L2e", "фильтр времени"),
    "wd": ("L3", "сайзинг down 0.5"), "wu": ("L3", "сайзинг up 1.75"), "w1": ("L3", "сайзинг 1.5/0.67"),
    "w2": ("L3", "сайзинг 1.75/0.5"), "wa": ("L3", "сайзинг 2.0/0.5"),
    "rev": ("L5", "выход на обратном кресте"),
}


def num(t: str, label: str) -> float | None:
    """Первое число в строке таблицы freqtrade с данной меткой."""
    m = re.search(r"│\s*" + re.escape(label) + r"\s*│\s*(-?[\d.]+)", t)
    return float(m.group(1)) if m else None


def parse_txt(path: Path) -> dict | None:
    """Метрики одного прогона (год): N, Σ USDT, PF, абсолютная просадка USDT. None — файла нет."""
    if not path.exists():
        return None
    t = path.read_text(errors="ignore")
    if "Profit factor" not in t:
        # прогон завершён без сделок (таблица стратегии с нулями) либо оборван
        return {"n": 0, "usdt": 0.0, "pf": None, "dd": 0.0, "empty": True} if "MACross" in t else None
    return {"n": int(num(t, "Total/Daily Avg Trades") or 0), "usdt": num(t, "Absolute profit") or 0.0,
            "pf": num(t, "Profit factor"), "dd": num(t, "Absolute drawdown") or 0.0, "empty": False}


def agg(cells: dict[int, dict | None]) -> dict:
    """Агрегаты по IS-годам + аннотации 2021/2026."""
    is_cells = [cells.get(y) for y in IS_YEARS]
    have = [c for c in is_cells if c is not None]
    pfs = [c["pf"] for c in have if c["pf"] is not None]
    zero = [y for y in IS_YEARS if cells.get(y) is not None and cells[y]["empty"]]
    missing = [y for y in IS_YEARS if cells.get(y) is None]
    return {
        "usdt_is": round(sum(c["usdt"] for c in have), 1),
        "pf_min": round(min(pfs), 2) if pfs else None,
        "dd_max": round(max((c["dd"] for c in have), default=0.0), 1),
        "n_year": round(sum(c["n"] for c in have) / 4),
        "years_ok": len(have) - len(zero),
        "gate": bool(len(have) == 4 and not zero and all(p >= GATE for p in pfs)),
        "u2021": None if cells.get(2021) is None else round(cells[2021]["usdt"]),
        "u2026": None if cells.get(2026) is None else round(cells[2026]["usdt"]),
        "zero_years": ",".join(map(str, zero)), "missing_years": ",".join(map(str, missing)),
        "cells": " ".join(
            "—" if cells.get(y) is None else
            (f"{y % 100}:0" if cells[y]["empty"] else f"{y % 100}:{cells[y]['usdt']:+.0f}/{cells[y]['pf']:.2f}/{cells[y]['n']}")
            for y in YEARS),
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: оценка линеек против базы")
    ap.add_argument("--batch", default="v2l1")
    ap.add_argument("--base-batch", default="v2b")
    ap.add_argument("--runs", default="/freqtrade/runs")
    ap.add_argument("--lines-dir", default="/freqtrade/analytics/runs/m2h/v2_lines")
    ap.add_argument("--report", default="/freqtrade/analytics/runs/m2h/batch_reports")
    ap.add_argument("--emv", default="/freqtrade/configs/regime2h/_emv2h_build_summary.csv")
    ap.add_argument("--prefix", default="v2l", help="префикс имён конфигов линеек: v2l (этап 2), v2z (блок ZEC)")
    args = ap.parse_args()

    ldir = Path(args.lines_dir)
    champ = pd.read_csv(ldir / "v2_champions.csv")
    rep = pd.read_csv(Path(args.report) / f"{args.batch}_report.csv")
    construct = dict(zip(rep.cfg, rep.construct))
    emv = pd.read_csv(args.emv).set_index("pair") if Path(args.emv).exists() else None

    # база-чемпион каждой пары
    base: dict[str, dict] = {}
    for _, r in champ.iterrows():
        cells = {y: parse_txt(Path(args.runs) / args.base_batch / "m2h" / f"{r.champion}_{y}.txt") for y in YEARS}
        base[r.pair] = {"cfg": r.champion, "version": r.version, **agg(cells)}

    rows = []
    for _, r in champ.iterrows():
        pl = r.pair.lower()
        for f in sorted((Path(args.runs) / args.batch / "m2h").glob(f"{args.prefix}_{pl}_*_2022.txt")):
            cfg = f.name[:-9]
            code = cfg[len(f"{args.prefix}_{pl}_"):]
            if code in FAMILY:
                fam, desc = FAMILY[code]
            elif code.startswith("i0"):
                fam, desc = "L4", f"интра {code}"
            elif code.startswith("a") and code[1:3].isdigit():      # блок ZEC: окно ATR × SL/TP
                fam, desc = "ZA", f"ATR-окно/барьеры {code}"
            elif code.startswith("b_"):
                fam, desc = "ZB", f"альт. база {code[2:]}"
            elif code.startswith("f_"):
                fam, desc = "ZF", f"фильтр M1b {code[2:]}"
            elif code.startswith("c_"):
                fam, desc = "ZC", f"комбо {code[2:]}"
            elif code.startswith("u") and "d" in code[1:]:                # палитра сайзинга v2s: u<up>d<down>
                fam, desc = "L3g", f"сайзинг {code[1:].split('d')[0]}/{code[1:].split('d')[1]}"
            else:
                fam, desc = "?", code
            cells = {y: parse_txt(f.parent / f"{cfg}_{y}.txt") for y in YEARS}
            a = agg(cells)
            b = base[r.pair]
            row = {"cfg": cfg, "pair": r.pair, "family": fam, "code": code, "desc": desc,
                   "construct": construct.get(cfg, ""), **a,
                   "base_usdt": b["usdt_is"], "base_pf_min": b["pf_min"], "base_dd": b["dd_max"],
                   "d_usdt": round(a["usdt_is"] - b["usdt_is"], 1),
                   "d_usdt_pct": round(100 * (a["usdt_is"] - b["usdt_is"]) / abs(b["usdt_is"]), 1) if b["usdt_is"] else None,
                   "K1": bool(a["usdt_is"] > b["usdt_is"]),
                   "K2": bool(a["dd_max"] <= b["dd_max"] * DD_MULT),
                   "emv_share": ""}
            if fam == "L2b" and emv is not None and r.pair in emv.index:
                row["emv_share"] = str(emv.loc[r.pair, "p" + code[2:]])
            row["all3"] = row["gate"] and row["K1"] and row["K2"]
            rows.append(row)
    df = pd.DataFrame(rows).sort_values(["pair", "usdt_is"], ascending=[True, False])
    df.to_csv(ldir / f"{args.batch}_eval.csv", index=False)

    # сводка по парам: чемпион (макс мин PF среди гейт+К1), вице-чемпион (макс Σ среди гейта)
    prow = []
    for pair, g in df.groupby("pair", sort=False):
        b = base[pair]
        gk = g[g.gate & g.K1]
        gg = g[g.gate]
        ch = gk.sort_values("pf_min", ascending=False).head(1)
        vc = gg.sort_values("usdt_is", ascending=False).head(1)
        best = g.sort_values("usdt_is", ascending=False).head(1)
        prow.append({
            "pair": pair, "base": f"{b['version']} Σ{b['usdt_is']:.0f} PF{b['pf_min']} DD{b['dd_max']:.0f} N{b['n_year']}",
            "base_gate": b["gate"], "n_lines": len(g), "n_gate": int(g.gate.sum()), "n_K1": int(g.K1.sum()),
            "n_K2": int(g.K2.sum()), "n_gate_K1": len(gk), "n_all3": int(g.all3.sum()),
            "champion": "" if ch.empty else f"{ch.code.iloc[0]} Σ{ch.usdt_is.iloc[0]:.0f} PF{ch.pf_min.iloc[0]} DD{ch.dd_max.iloc[0]:.0f} K2={'+' if ch.K2.iloc[0] else '-'}",
            "vice": "" if vc.empty else f"{vc.code.iloc[0]} Σ{vc.usdt_is.iloc[0]:.0f} PF{vc.pf_min.iloc[0]} DD{vc.dd_max.iloc[0]:.0f} K1={'+' if vc.K1.iloc[0] else '-'}",
            "best_usdt": f"{best.code.iloc[0]} Σ{best.usdt_is.iloc[0]:.0f} PF{best.pf_min.iloc[0]} gate={'+' if best.gate.iloc[0] else '-'}",
        })
    pairs = pd.DataFrame(prow)
    pairs.to_csv(ldir / f"{args.batch}_pairs.csv", index=False)

    # сводка по линейкам (кросс-парная аннотация, не фильтр)
    frow = []
    for (fam, code), g in df.groupby(["family", "code"], sort=True):
        frow.append({
            "family": fam, "code": code, "desc": g.desc.iloc[0], "pairs": len(g),
            "K1": int(g.K1.sum()), "gate": int(g.gate.sum()), "gate_K1": int((g.gate & g.K1).sum()),
            "all3": int(g.all3.sum()), "zero_year_pairs": int((g.zero_years != "").sum()),
            "med_d_usdt_pct": round(g.d_usdt_pct.median(), 1),
            "med_d_pf": round((g.pf_min - g.base_pf_min).median(), 2),
            "med_dd_ratio": round((g.dd_max / g.base_dd.replace(0, float("nan"))).median(), 2),
            "K1_pairs": " ".join(g[g.K1].pair), "gate_K1_pairs": " ".join(g[g.gate & g.K1].pair),
        })
    fams = pd.DataFrame(frow).sort_values(["family", "K1"], ascending=[True, False])
    fams.to_csv(ldir / f"{args.batch}_families.csv", index=False)

    pd.set_option("display.width", 320)
    pd.set_option("display.max_columns", 40)
    pd.set_option("display.max_colwidth", 60)
    lines = [f"=== {args.batch}: {len(df)} линеек на {df.pair.nunique()} парах; гейт {GATE}, К2 = DD ≤ база×{DD_MULT} ===",
             f"гейт: {int(df.gate.sum())}, К1: {int(df.K1.sum())}, К2: {int(df.K2.sum())}, гейт+К1: {int((df.gate & df.K1).sum())}, "
             f"все три: {int(df.all3.sum())}; линеек с годом без сделок: {int((df.zero_years != '').sum())}", "",
             "--- ПО ПАРАМ ---", pairs.to_string(index=False), "",
             "--- ПО ЛИНЕЙКАМ (кросс-парная аннотация) ---",
             fams.drop(columns=["K1_pairs"]).to_string(index=False), ""]
    show = ["cfg", "code", "construct", "usdt_is", "pf_min", "dd_max", "n_year", "d_usdt_pct", "gate", "K1", "K2", "u2021", "u2026", "zero_years", "emv_share", "cells"]
    for pair, g in df.groupby("pair", sort=False):
        b = base[pair]
        lines += [f"--- {pair}: база {b['cfg']} {b['version']} · Σ {b['usdt_is']} · мин PF {b['pf_min']} · maxDD {b['dd_max']} · "
                  f"N/год {b['n_year']} · гейт {'+' if b['gate'] else '-'} · {b['cells']}",
                  g[show].to_string(index=False), ""]
    (ldir / f"{args.batch}_eval.txt").write_text("\n".join(lines))
    print("\n".join(lines[:8]))
    print(f"\nфайлы: {ldir}/{args.batch}_eval.csv, _pairs.csv, _families.csv, _eval.txt")


if __name__ == "__main__":
    main()
