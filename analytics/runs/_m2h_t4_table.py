#!/usr/bin/env python3
"""
Эшелон 4 MACross-2h (бриф Tier4, 19.10.2026) — КОПИЯ `_m2h_t3_table.py` (не меняется): IS-окно — по паре и классу конфига (`_m2h_t4_win.py`:
без ML OP 2023–2025 / SUI 2024–2025, с ML OP 2024–2025 / SUI 2025), колонка «окно»; `--win ml` — база без ML на окне ML пары (сравнение «ML ↔ без ML»).
Исходная шапка: Эшелон 3 MACross-2h — таблица в формате §12.1 эшелона 1 по zip (копия `_m2h_t2_table.py` 13.10.2026; отличие — подписи фаз `t3*`).

На конфиг: ML да (гейт, головы, отсечения) / нет; слои словами; USDT/год факт (средний стейк) и экв. при плоском стейке 100
(= доход на капитал IS % (100·Σ / Σ стейков 2022–2025 целиком) × сделок/год IS — формула брифа, с 09.10 17:05); PF ср (среднее годовых PF IS),
PF мин IS; сделок/год IS; макс. просадка закрытых сделок IS в USDT (кривая по годам подряд); 2026 Σ и экв.; годы 2022–2026 «Σ / PF / N».
Строки сортируются по паре, внутри — как в списке. Только stdlib (host-python VPS-2).

ЗАПУСК (VPS-2, /root/freqtrade-ai):
  python3 analytics/runs/_m2h_t4_table.py --cfgs t4p1_btc_s10_40_s3t6_h96 … [--csv out.csv] [--title "Т1"]
  python3 analytics/runs/_m2h_t4_table.py --controls analytics/runs/m2h/t4/g1b/controls_t4g.csv --with-controls
"""
from __future__ import annotations

import argparse
import csv
import json
import zipfile
from pathlib import Path

ZDIR = Path("backtest_results/m2h/m2h")
CDIR = Path("configs/pairs/m2h")
YEARS = (2023, 2024, 2025, 2026)
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import is_years, pair_of  # noqa: E402
WIN_ML = False                                    # --win ml: IS = окно ML пары у любого конфига
STOPS = ("stop_loss", "trailing_stop_loss")


def trades(cfg: str, y: int) -> list[dict] | None:
    z = ZDIR / f"{cfg}_{y}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return sorted((t for s in d["strategy"].values() for t in s["trades"]), key=lambda t: t["close_timestamp"])


def describe(cfg: str) -> tuple[str, str]:
    """(ML: да/нет с гейтом, слои словами) из конфига."""
    p = CDIR / f"{cfg}.json"
    if not p.exists():
        return "?", "?"
    c = json.loads(p.read_text())
    m = c["macross"]
    fr = f"{m['kind']}{m['short']}/{m['long']} стоп {m['sl_mult']:g} тейк {m['tp_mult']:g} барьер {m['max_bars']}"
    ml = "нет"
    if "freqai" in c:
        fq = c["freqai"]
        hb = m.get("head_bars") or {}
        lb = m.get("label_bars", 0)
        heads = [f"{h} H{hb.get(h, lb)}" for h in fq.get("macross_heads", [])]
        g = m.get("gate", "none")
        q = m.get("pred_quantile")
        q2 = m.get("pred_quantile_2")
        cut = f" q {q:g}" + (f" / {q2:g}" if q2 is not None and g in ("and_up", "and2") else "") if q is not None and g != "none" else ""
        lam = f" λ {m.get('score_lam'):g}" if g == "score" and m.get("score_lam") is not None else ""
        ml = f"да: {g}{cut}{lam} ({', '.join(heads)})"
    lay = []
    if (m.get("vol_state") or {}).get("gate_long") is not None:
        lay.append(f"vol_state {m['vol_state']['gate_long']:g}")
    if m.get("dtrend_gate"):
        lay.append(f"dtrend max_q {m['dtrend_gate'].get('max_q'):g}")
    if (m.get("regime") or {}).get("enabled"):
        lay.append(f"EmV p{round(100 * m['regime']['gate_p'])}")
    if m.get("sizing"):
        w = m["sizing"].get("wtrend")
        lay.append(f"сайзинг нед. {w['up']:g}/{w['down']:g}" if w else f"сайзинг {json.dumps(m['sizing'])}")
    if (m.get("intra") or {}).get("enabled"):
        i = m["intra"]
        lay.append(f"докупка {i.get('trigger')} {i.get('pullback_atr'):g}/{i.get('target_atr'):g}")
    if m.get("runner_mode"):
        lay.append(f"runner {m['runner_mode']}" + (f" {m['runner_trail_atr']:g}" if m.get("runner_trail_atr") else ""))
    if m.get("tp_trail_atr"):
        lay.append(f"тейк-трейл {m['tp_trail_atr']:g}")
    if m.get("be12_bars"):
        lay.append(f"безубыток {m['be12_bars']} / пик {m.get('be12_min_peak_atr', 0):g}")
    if m.get("exit_be_r"):
        lay.append(f"безубыток {m['exit_be_r']:g} R")
    if (m.get("maturn") or {}).get("mode") == "solo" and float((m.get("maturn") or {}).get("act", 0)) >= 99:
        lay.append("тейк снят")
    if m.get("exit_cross"):
        lay.append(f"выход на кресте {json.dumps(m['exit_cross'], ensure_ascii=False)}")
    if m.get("regime_dcbb"):
        lay.append(f"режим флэта {json.dumps(m['regime_dcbb'], ensure_ascii=False)}")
    return ml, fr + ("; " + ", ".join(lay) if lay else "")


def row(cfg: str) -> dict:
    p = CDIR / f"{cfg}.json"
    ml_cls = bool((json.loads(p.read_text()).get("freqai") or {}).get("enabled")) if p.exists() else False
    IS = is_years(pair_of(cfg), ml_cls or WIN_ML)
    ys: dict[int, dict] = {}
    curve: list[float] = []
    stakes_is: list[float] = []
    for y in YEARS:
        tr = trades(cfg, y)
        if tr is None:
            continue
        pa = [float(t["profit_abs"]) for t in tr]
        st = [float(t.get("stake_amount") or 0.0) for t in tr]
        gp, gl = sum(x for x in pa if x > 0), -sum(x for x in pa if x < 0)
        ms = sum(st) / len(st) if st else 100.0
        ys[y] = {"s": sum(pa), "pf": gp / gl if gl > 0 else (9.99 if gp > 0 else float("nan")), "n": len(pa),
                 "eq": sum(pa) * 100.0 / ms if ms > 0 else 0.0}
        if y in IS:
            curve += pa
            stakes_is += st
    eq = peak = dd = 0.0
    for x in curve:
        eq += x
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    isy = [ys[y] for y in IS if y in ys]
    pfs = [min(v["pf"], 9.99) for v in isy if v["pf"] == v["pf"]]
    ml, lay = describe(cfg)
    # экв. при плоском стейке 100 — формула брифа (§1): доход на капитал IS % (100·Σ / Σ стейков, 2022–2025 целиком) × сделок в год IS;
    # совпадает с `_m2h_pairs_eval.py` (ret_IS × N_yr) и рендером сводки (до 09.10 17:05 здесь было среднее годовых экв. — отличалось у вариантов с сайзингом)
    s_is, n_is = sum(v["s"] for v in isy), sum(v["n"] for v in isy)
    eq_is = (100.0 * s_is / sum(stakes_is)) * n_is / len(isy) if isy and stakes_is and sum(stakes_is) > 0 else float("nan")
    return {"cfg": cfg, "ml": ml, "layers": lay, "win": f"{IS[0]}–{IS[-1]}" if len(IS) > 1 else str(IS[0]), "n_is_years": len(isy),
            "usdt_year": s_is / len(isy) if isy else float("nan"),
            "eq100_year": eq_is,
            "pf_avg": sum(pfs) / len(pfs) if pfs else float("nan"), "pf_min": min(pfs) if pfs else float("nan"),
            "n_year": sum(v["n"] for v in isy) / len(isy) if isy else float("nan"), "dd_is": dd,
            "dd_stakes": dd / (sum(stakes_is) / len(stakes_is)) if stakes_is and sum(stakes_is) > 0 else float("nan"),
            "s2026": ys[2026]["s"] if 2026 in ys else float("nan"), "eq2026": ys[2026]["eq"] if 2026 in ys else float("nan"),
            **{str(y): (f"{ys[y]['s']:+.0f} / {ys[y]['pf']:.2f} / {ys[y]['n']}" if y in ys else "—") for y in YEARS}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cfgs", nargs="*", default=[])
    ap.add_argument("--controls", default="")
    ap.add_argument("--with-controls", action="store_true")
    ap.add_argument("--csv", default="")
    ap.add_argument("--title", default="")
    ap.add_argument("--win", default="own", choices=["own", "ml"])
    a = ap.parse_args()
    global WIN_ML
    WIN_ML = a.win == "ml"
    order: list[tuple[str, str, str]] = [("", c, "") for c in a.cfgs]       # (пара, конфиг, роль)
    if a.controls:
        seen = set()
        for r in csv.DictReader(open(a.controls)):
            if a.with_controls and r["control"] not in seen:
                order.append((r["pair"], r["control"], "контроль"))
                seen.add(r["control"])
            order.append((r["pair"], r["cfg"], r.get("block", "")))
    rows = []
    for p, c, role in order:
        r = row(c)
        pref = {"t4p1": "1 база", "t4g": "1b", "t4s": "1c", "t4ix": "1c докупка", "t4bx": "1c выходы", "t4ixc": "1c связки",
                "t4u": "U2", "t4ub": "U2 база"}.get(c.split("_")[0], "")
        r["pair"], r["role"] = p or c.split("_")[1].upper(), role or pref
        rows.append(r)
    rows.sort(key=lambda r: r["pair"])
    if a.title:
        print(f"### {a.title}\n")
    print("| пара | вариант | роль | ML | слои | окно IS | USDT/год факт | экв. стейк 100 | PF ср | PF мин | сделок/год | DD USDT | DD ср. стейков | 2026 Σ | "
          + " | ".join(str(y) for y in YEARS) + " |")
    print("|---" * (14 + len(YEARS)) + "|")                         # 13 колонок + годы (до 09.10 18:20 было 14 — разделитель длиннее заголовка)
    f = lambda x, d=0: "—" if x != x else f"{x:+.{d}f}" if d == 0 else f"{x:.{d}f}"
    for r in rows:
        print(f"| {r['pair']} | {r['cfg']} | {r['role']} | {r['ml']} | {r['layers']} | {r['win']} | {f(r['usdt_year'])} | {f(r['eq100_year'])} | "
              f"{f(r['pf_avg'], 2)} | {f(r['pf_min'], 2)} | {f(r['n_year'], 1)} | {r['dd_is']:.0f} | {f(r['dd_stakes'], 2)} | {f(r['s2026'])} | "
              + " | ".join(r[str(y)] for y in YEARS) + " |")
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
