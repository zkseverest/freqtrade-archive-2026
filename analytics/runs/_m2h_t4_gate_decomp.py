#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_gate_decomp.py` (не меняется): разложение ML-гейтов против контроля и К3 по правилу п. 5
для OP / SUI. Отличия от эшелона 3:
  • годы разложения / плацебо / К3 — IS-годы окна ML ПАРЫ (`_m2h_t4_win.is_years(pair, True)`: OP 2024–2025, SUI 2025 — один год), а не общие 2022–2025
    (бриф §1.1: любое сравнение «ML ↔ без ML» — только на общем окне ML; 2026 вне отбора и сюда не входит);
  • `ML_START_MS` — первая ML-дата по паре (одна константа-словарь): OP 2023-12-18 14:00 UTC (подтверждено логом Итерации 0 «Backtesting with data from»,
    журнал эшелона 4 §6); SUI 2024-11-18 00:00 UTC — ПРЕДВАРИТЕЛЬНАЯ оценка (начало 2h-данных 2023-05-03 16:00 + 2400 свечей + 365 сут),
    уточнить по логу первого ML-прогона SUI. Сделки контроля раньше первой ML-даты пары — вне сравнения (при IS ML OP 2024–25 / SUI 2025 срез
    формально не действует — оставлен как защита при смене окон);
  • сводка по парам: «сделок контроля / год» = nC / число IS-лет ML пары (было / 4), в заголовке — окно лет каждой пары;
  • сигнатура `decomp(cfg, ctrl, draws, rng, pair)` сохранена (её зовёт `_m2h_t4_gen.k3_map`); пустой `pair` → пара из имени конфига (`pair_of`).
Ниже — шапка эшелона 3 (логика та же).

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
  python3 analytics/runs/_m2h_t4_gate_decomp.py --controls analytics/runs/m2h/t4/p3/controls_t4p3.csv --out analytics/runs/m2h/t4/p3/t4p3_decomp.csv [--detail OP]
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import statistics as st
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import is_years, pair_of  # noqa: E402  окна лет по паре и классу (бриф §1.1)

ZDIR = next((d for d in (Path("/root/freqtrade-ai/backtest_results/m2h/m2h"), Path("/freqtrade/backtest_results/m2h/m2h")) if d.exists()),
            Path("/root/freqtrade-ai/backtest_results/m2h/m2h"))           # хост VPS-2 или контейнер (`_m2h_t4_gen.py` → k3_map)
# Эшелон 3: IS = (2022, 2023, 2024, 2025) — общий для всех пар. Эшелон 4: IS-годы окна ML пары (`ml_is`).
# Первая возможная дата ML (бриф §9): начало 2h-данных + startup_candle_count 2400 + train_period_days 365 (4380 баров) = 6780 баров; сделки контроля
# раньше этой даты гейт не видит и в сравнении не участвуют. Дата — строка «Backtesting with data from» ML-лога первого года пары.
ML_START_MS: dict[str, int] = {
    "OP": 1702908000000,     # 2023-12-18 14:00 UTC — подтверждено логом Итерации 0 (ML 2024: бэктест с 2023-12-18 14:00, первая ML-сделка 2024-01-01 12:00)
    "SUI": 1731945600000,    # 2024-11-18 16:00 UTC — подтверждено 19.10 логом AUC `t4a_sui_*` («Backtesting with data from 2024-11-18 16:00», обучений 27, raised exception 0)
}


def ml_is(pair: str) -> tuple[int, ...]:
    """IS-годы окна ML пары (разложение, плацебо и К3 — только на них; бриф §1.1)."""
    return is_years(pair.upper(), True)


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
    """Разложение и плацебо отбора по IS-годам окна ML пары; нет zip какого-то года — None. Сделки контроля до первой ML-даты пары (ML_START_MS) отброшены."""
    pair = (pair or pair_of(cfg)).upper()
    IS = ml_is(pair)
    cut = ML_START_MS.get(pair, 0)
    agg = {k: 0 for k in ("nC", "nG", "kept", "veto", "slot", "new", "mism")}
    sums = {k: 0.0 for k in ("SC", "SG", "Skept", "Sveto", "Sslot", "Snew", "SkeptG")}
    plc = [0.0] * draws
    k3 = [0.0] * draws                                   # К3 по правилу п. 5: случайные k_оставл. из ВСЕХ сделок контроля года
    for y in IS:
        C, G = trades(ctrl, y), trades(cfg, y)
        if C is None or G is None:
            return None
        C = [t for t in C if t["o"] >= cut]                      # общее окно с ML (до первой ML-даты пары гейт сделок не видит)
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
    return {**agg, **{k: round(v, 1) for k, v in sums.items()}, "win": f"{IS[0]}–{IS[-1]}" if len(IS) > 1 else str(IS[0]),
            "sel_pct": round(sel, 1),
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
    if not rows:
        print("нет ни одного конфига со всеми zip IS-лет окна ML — CSV не записан")
        return
    with open(a.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    wins = ", ".join(f"{p} {rs_w}" for p, rs_w in sorted({(r['pair'], r['win']) for r in rows}))
    print(f"Разложение гейтов против контроля, IS = окно ML пары ({wins}; 2026 вне отбора), {len(rows)} конфигов → {a.out}")
    print("Отбор % — где Σ контроля по оставленным стоит среди случайных выборок того же размера из «оставлены + отвергнуты» (< 50 — хуже случайного).\n")
    print("К3 % — где Σ IS гейта (с новыми) стоит среди случайных k_оставл. из всех сделок контроля (правило п. 5); К3 ✓ — Σ IS ≥ p95.\n")
    print("| пара | окно IS (ML) | гейтов | отбор %: медиана · < 50 · < 5 | К3 %: медиана · К3 ✓ | сделок контроля / год | оставл. · отверг. · слот · новые (ср. на гейт, IS) | Σ отверг. · Σ слот · Σ новые (ср., USDT IS) | расхождений выхода у оставленных |")
    print("|---|---|---|---|---|---|---|---|---|")
    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(r["pair"], []).append(r)
    for p, rs in sorted(by.items()):
        s = [r["sel_pct"] for r in rs]
        m = lambda k: st.mean(r[k] for r in rs)                                     # noqa: E731
        ny = len(ml_is(p))                                                          # эшелон 3: / 4 (IS 2022–2025)
        note = " (IS = 1 год)" if ny == 1 else ""
        print(f"| {p} | {rs[0]['win']}{note} | {len(rs)} | {st.median(s):.0f} · {sum(v < 50 for v in s)} · {sum(v < 5 for v in s)} | "
              f"{st.median(r['k3_pct'] for r in rs):.0f} · {sum(r['k3_pass'] for r in rs)} | {rs[0]['nC'] / ny:.0f} | "
              f"{m('kept'):.0f} · {m('veto'):.0f} · {m('slot'):.0f} · {m('new'):.0f} | {m('Sveto'):+.0f} · {m('Sslot'):+.0f} · {m('Snew'):+.0f} | "
              f"{sum(r['mism'] for r in rs)} |")
    for p in a.detail:
        print(f"\n**{p}** (IS = окно ML пары: {', '.join(map(str, ml_is(p)))})\n")
        print("| конфиг | Σ контроля · Σ гейта | оставл. / отверг. / слот / новые | Σ оставл. (контр.) · Σ отверг. · Σ слот · Σ новые | отбор % · p50 / p95 плацебо | К3 % · p95 | расх. выхода |")
        print("|---|---|---|---|---|---|---|")
        for r in sorted(by.get(p, []), key=lambda r: r["cfg"]):
            print(f"| `{r['cfg']}` | {r['SC']:+.0f} · {r['SG']:+.0f} | {r['kept']} / {r['veto']} / {r['slot']} / {r['new']} | "
                  f"{r['Skept']:+.0f} · {r['Sveto']:+.0f} · {r['Sslot']:+.0f} · {r['Snew']:+.0f} | {r['sel_pct']:.0f} · {r['plc_p50']:+.0f} / {r['plc_p95']:+.0f} | "
                  f"{r['k3_pct']:.0f} · {r['k3_p95']:+.0f} | {r['mism']} |")


if __name__ == "__main__":
    main()
