#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — разложение ML-гейтов на входе против контроля и несмещённое плацебо отбора (14.10.2026; правило
«хуже случайного = дефект стенда», п. 5: долю для плацебо считать по ОСТАВЛЕННЫМ сделкам контроля, не N_точки / N_контроля).

Почему: штатный `_m2h_pairs_eval.py` разыгрывает случайный отсев размера N_гейта из сделок контроля и сравнивает с Σ гейта.
При одной позиции на пару вето освобождает слот, и гейт берёт следующий крест, которого в контроле нет («новые»); Σ гейта
содержит новые сделки, а розыгрыш — нет. Это смещение конструкции «гейт на входе», не свойство модели.

Для каждого конфига из `--controls` (cfg, pair, control) по IS-годам: сделки сопоставляются по времени входа и направлению.
  оставлены — вход контроля есть у гейта; паритет выхода: |profit гейта − profit контроля| > 0.01 → «расхождений выхода»;
  отвергнуты — входа контроля нет у гейта и он не попал внутрь открытой сделки гейта;
  слот — вход контроля внутри открытой сделки гейта (гейт держал другую позицию);
  новые — входы гейта, которых нет в контроле.
Плацебо отбора: пул года = оставленные + отвергнутые (то, что гейт «видел»), розыгрыш — случайные k_оставл. из пула
(`--draws`, сид 42); факт = Σ контроля по оставленным; «отбор %» = доля розыгрышей ниже факта (< 50 — отбор хуже случайного).
К3 по правилу п. 5: Σ IS гейта (оставленные + новые) против случайных k_оставл. из ВСЕХ сделок контроля года; «К3 ✓» — Σ IS ≥ p95.
Выход: `--out` CSV по конфигам + печать сводки по парам (медиана «отбор %», доля < 50, К3, Σ новых, расхождения выхода)
и `--detail <пара>` — построчно. Только stdlib. ЗАПУСК (хост VPS-2, /root/freqtrade-ai):
  python3 analytics/runs/_m2h_t3_gate_decomp.py --controls analytics/runs/m2h/t3/p3/controls_t3p3.csv --out analytics/runs/m2h/t3/p3/t3p3_decomp.csv [--detail BTC]
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import statistics as st
import zipfile
from pathlib import Path

ZDIR = next((d for d in (Path("/root/freqtrade-ai/backtest_results/m2h/m2h"), Path("/freqtrade/backtest_results/m2h/m2h")) if d.exists()),
            Path("/root/freqtrade-ai/backtest_results/m2h/m2h"))           # хост VPS-2 или контейнер (`_m2h_t3_gen.py` → k3_map)
IS = (2022, 2023, 2024, 2025)
# Первая возможная дата ML (бриф К0): начало 2h-данных + startup_candle_count 2400 + train_period_days 365 (4380 баров) = 6780 баров; у пар с короткой
# историей окно ML 2022 неполное — сделки контроля раньше этой даты гейт не видит и в сравнении не участвуют. Даты — строка «Backtesting with data from»
# логов t3p3 (разбор bt-analyst 14.10; данные 1INCH с 2020-12-25 10:00, 1000SHIB с 2021-05-10 16:00). У остальных 9 пар окно полное.
ML_START_MS = {"1INCH": 1657706400000, "1000SHIB": 1669478400000}   # 2022-07-13 10:00 UTC, 2022-11-26 16:00 UTC


def trades(cfg: str, y: int) -> list[dict] | None:
    """Сделки прогона `<cfg>_<год>.zip`: вход, выход (мс), направление, profit_abs, причина выхода; нет zip — None."""
    z = ZDIR / f"{cfg}_{y}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [{"o": int(t["open_timestamp"]), "c": int(t["close_timestamp"]), "s": bool(t["is_short"]),
             "p": float(t["profit_abs"]), "x": t.get("exit_reason", "")}
            for s in d["strategy"].values() for t in s["trades"]]


def decomp(cfg: str, ctrl: str, draws: int, rng: random.Random, pair: str = "") -> dict | None:
    """Разложение и плацебо отбора по IS-годам; нет zip какого-то года — None. pair из ML_START_MS → сделки контроля до первой даты ML отброшены."""
    cut = ML_START_MS.get(pair.upper(), 0)
    agg = {k: 0 for k in ("nC", "nG", "kept", "veto", "slot", "new", "mism")}
    sums = {k: 0.0 for k in ("SC", "SG", "Skept", "Sveto", "Sslot", "Snew", "SkeptG")}
    plc = [0.0] * draws
    k3 = [0.0] * draws                                   # К3 по правилу п. 5: случайные k_оставл. из ВСЕХ сделок контроля года
    for y in IS:
        C, G = trades(ctrl, y), trades(cfg, y)
        if C is None or G is None:
            return None
        C = [t for t in C if t["o"] >= cut]                      # общее окно с ML (пары с короткой историей, 2022)
        gk ={(t["o"], t["s"]): t for t in G}
        ck = {(t["o"], t["s"]) for t in C}
        kept, veto, slot = [], [], []
        for t in C:
            g = gk.get((t["o"], t["s"]))
            if g is not None:
                kept.append(t)
                sums["SkeptG"] += g["p"]
                agg["mism"] += abs(g["p"] - t["p"]) > 0.01
            elif any(u["o"] < t["o"] < u["c"] for u in G):
                slot.append(t)
            else:
                veto.append(t)
        new = [t for t in G if (t["o"], t["s"]) not in ck]
        agg["nC"] += len(C); agg["nG"] += len(G); agg["kept"] += len(kept); agg["veto"] += len(veto)
        agg["slot"] += len(slot); agg["new"] += len(new)
        sums["SC"] += sum(t["p"] for t in C); sums["SG"] += sum(t["p"] for t in G)
        sums["Skept"] += sum(t["p"] for t in kept); sums["Sveto"] += sum(t["p"] for t in veto)
        sums["Sslot"] += sum(t["p"] for t in slot); sums["Snew"] += sum(t["p"] for t in new)
        pool, allc = [t["p"] for t in kept + veto], [t["p"] for t in C]
        for k in range(draws):
            plc[k] += sum(rng.sample(pool, len(kept)))
            k3[k] += sum(rng.sample(allc, len(kept)))
    sel = 100.0 * sum(1 for v in plc if v < sums["Skept"]) / draws
    k3s = sorted(k3)
    return {**agg, **{k: round(v, 1) for k, v in sums.items()}, "sel_pct": round(sel, 1),
            "plc_p50": round(sorted(plc)[draws // 2], 1), "plc_p95": round(sorted(plc)[int(0.95 * draws)], 1),
            "k3_pct": round(100.0 * sum(1 for v in k3 if v < sums["SG"]) / draws, 1), "k3_p95": round(k3s[int(0.95 * draws)], 1),
            "k3_pass": sums["SG"] >= k3s[int(0.95 * draws)]}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--controls", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=1000)
    ap.add_argument("--detail", nargs="*", default=[])
    a = ap.parse_args()
    rng = random.Random(42)
    rows = []
    for c in csv.DictReader(open(a.controls)):
        r = decomp(c["cfg"], c["control"], a.draws, rng, c["pair"])
        if r is None:
            print(f"нет zip: {c['cfg']} / {c['control']}")
            continue
        rows.append({"pair": c["pair"], "cfg": c["cfg"], "control": c["control"], **r})
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"Разложение гейтов против контроля, IS 2022–25, {len(rows)} конфигов → {a.out}")
    print("Отбор % — где Σ контроля по оставленным стоит среди случайных выборок того же размера из «оставлены + отвергнуты» (< 50 — хуже случайного).\n")
    print("К3 % — где Σ IS гейта (с новыми) стоит среди случайных k_оставл. из всех сделок контроля (правило п. 5); К3 ✓ — Σ IS ≥ p95.\n")
    print("| пара | гейтов | отбор %: медиана · < 50 · < 5 | К3 %: медиана · К3 ✓ | сделок контроля / год | оставл. · отверг. · слот · новые (ср. на гейт, IS) | Σ отверг. · Σ слот · Σ новые (ср., USDT IS) | расхождений выхода у оставленных |")
    print("|---|---|---|---|---|---|---|---|")
    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(r["pair"], []).append(r)
    for p, rs in sorted(by.items()):
        s = [r["sel_pct"] for r in rs]
        m = lambda k: st.mean(r[k] for r in rs)                                     # noqa: E731
        print(f"| {p} | {len(rs)} | {st.median(s):.0f} · {sum(v < 50 for v in s)} · {sum(v < 5 for v in s)} | "
              f"{st.median(r['k3_pct'] for r in rs):.0f} · {sum(r['k3_pass'] for r in rs)} | {rs[0]['nC'] / 4:.0f} | "
              f"{m('kept'):.0f} · {m('veto'):.0f} · {m('slot'):.0f} · {m('new'):.0f} | {m('Sveto'):+.0f} · {m('Sslot'):+.0f} · {m('Snew'):+.0f} | "
              f"{sum(r['mism'] for r in rs)} |")
    for p in a.detail:
        print(f"\n**{p}**\n")
        print("| конфиг | Σ контроля · Σ гейта | оставл. / отверг. / слот / новые | Σ оставл. (контр.) · Σ отверг. · Σ слот · Σ новые | отбор % · p50 / p95 плацебо | К3 % · p95 | расх. выхода |")
        print("|---|---|---|---|---|---|---|")
        for r in sorted(by.get(p, []), key=lambda r: r["cfg"]):
            print(f"| `{r['cfg']}` | {r['SC']:+.0f} · {r['SG']:+.0f} | {r['kept']} / {r['veto']} / {r['slot']} / {r['new']} | "
                  f"{r['Skept']:+.0f} · {r['Sveto']:+.0f} · {r['Sslot']:+.0f} · {r['Snew']:+.0f} | {r['sel_pct']:.0f} · {r['plc_p50']:+.0f} / {r['plc_p95']:+.0f} | "
                  f"{r['k3_pct']:.0f} · {r['k3_p95']:+.0f} | {r['mism']} |")


if __name__ == "__main__":
    main()
