#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h — выбор ног виртуальных портфелей по пулу вариантов (`_m2h_t2_summary_pool.py`, JSON) — правило журнала §9 09.10 17:40 (до расчёта):
  экв. = 100·Σ IS / Σ стейков IS × сделок/год (формула брифа); PF ср — среднее годовых PF 2022–2025; ориентиры: экв. ≥ 300 И PF ср ≥ 1.5 И 2026 ≥ 0; ≥ 15 сделок/год;
  П1 (без ML): на пару — вариант без ML с ориентирами, лучший по рангу (место по экв. + место по PF ср; равенство → выше PF мин);
  П2 (ML по прибыли): ML-вариант с ориентирами И выше базы «чемпион» пары по экв. и PF мин (К2), максимум экв.;
  П3 (ML по PF): тот же набор, максимум PF ср; П1all / П3all — те же ноги + ноги bot44 / bot45 (эшелон 1). REF — базы «чемпион» пар П1.
Только stdlib. ЗАПУСК (VPS-2): python3 analytics/runs/_m2h_t2_legs.py pool.json frames.json > legs.json
"""
from __future__ import annotations

import json
import sys

IS = (2022, 2023, 2024, 2025)
BOT44 = {"IOTA": ["pp1_iota_w20_100_s4t4_h48", "bot44: WMA 20/100, стоп 4, тейк 4, барьер 48 (без ML)"],
         "DOT": ["pg0_dot_base_dq67", "bot44: SMA 10/50, стоп 2.5, тейк 5, барьер 72; dq67 (без ML)"],
         "NEAR": ["pp1_near_e8_34_s2t5_h48_th", "bot44: EMA 8/34, стоп 2, тейк 5, барьер 48; th (без ML)"]}
BOT45 = {"IOTA": ["pp4b_iota_A_c1", "bot45: ML стоп 24 пропуск 30 %; барьер 72; нед. ×2/×0.25; тейк-трейл 0.25"],
         "HBAR": ["pp4b_hbar_B_c2", "bot45: ML R 36 50 % И MAE 12 25 %; барьер 120; нед. ×2/×0.25; докупка; трейл 4"],
         "NEAR": ["pp3c_pp3b_near_ch_D_r24c25_m12c50_dq67", "bot45: ML R 24 25 % И MAE 12 50 %; барьер 48; dq67"],
         "BAND": ["pp4a_band_B_be24p1", "bot45: ML R 24 25 % И MAE 6 25 %; барьер 72; безубыток 24 / пик 1"]}


def metrics(r: dict) -> dict | None:
    y = {int(k): v for k, v in r["years"].items()}
    if any(k not in y for k in IS) or 2026 not in y:
        return None
    s, n, st = sum(y[k]["S"] for k in IS), sum(y[k]["N"] for k in IS), sum(y[k]["ST"] for k in IS)
    pfs = [min(y[k]["PF"], 10.0) for k in IS]
    return {"eq": (100 * s / st) * n / 4 if st else 0.0, "pf_avg": sum(pfs) / 4, "pf_min": min(pfs), "s26": y[2026]["S"], "nyr": n / 4}


def main() -> None:
    pool, fr = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    by = {r["cfg"]: r for r in pool}
    out = {"P1": {"title": "Эшелон 2 · П1 — без ML", "legs": {}}, "P2": {"title": "Эшелон 2 · П2 — ML, лучшая прибыль", "legs": {}},
           "P3": {"title": "Эшелон 2 · П3 — ML, лучший PF", "legs": {}}, "REF": {}}
    for p, f in fr.items():
        base = metrics(by[f["ch_cfg"]]) if f.get("ch_cfg") in by else None
        cand = []
        for r in pool:
            c = r.get("cfgd") or {}
            if c.get("pair") != p:
                continue
            m = metrics(r)
            if m and m["eq"] >= 300 and m["pf_avg"] >= 1.5 and m["s26"] >= 0 and m["nyr"] >= 15:
                cand.append((r["cfg"], bool(c.get("ml")), m))
        noml = [x for x in cand if not x[1]]
        if noml:
            re_ = {c: i for i, (c, _, _) in enumerate(sorted(noml, key=lambda x: -x[2]["eq"]))}
            rp = {c: i for i, (c, _, _) in enumerate(sorted(noml, key=lambda x: -x[2]["pf_avg"]))}
            best = min(noml, key=lambda x: (re_[x[0]] + rp[x[0]], -x[2]["pf_min"]))
            out["P1"]["legs"][p] = [best[0], f"экв. {best[2]['eq']:+.0f}, PF ср {best[2]['pf_avg']:.2f}, мин {best[2]['pf_min']:.2f}, 2026 {best[2]['s26']:+.0f} (без ML)"]
            out["REF"][p] = f["ch_cfg"]
        k2 = [x for x in cand if x[1] and base and x[2]["eq"] > base["eq"] and x[2]["pf_min"] > base["pf_min"]]
        if k2:
            b2 = max(k2, key=lambda x: x[2]["eq"])
            b3 = max(k2, key=lambda x: (x[2]["pf_avg"], x[2]["eq"]))
            for key, b in (("P2", b2), ("P3", b3)):
                out[key]["legs"][p] = [b[0], f"экв. {b[2]['eq']:+.0f}, PF ср {b[2]['pf_avg']:.2f}, мин {b[2]['pf_min']:.2f}, 2026 {b[2]['s26']:+.0f} (ML, сид 42, каденция 30)"]
    out["P1all"] = {"title": "П1 общий — bot44 (эшелон 1) + П1 эшелона 2", "legs": {**BOT44, **out["P1"]["legs"]}}
    out["P3all"] = {"title": "П3 общий — bot45 (эшелон 1) + П3 эшелона 2", "legs": {**BOT45, **out["P3"]["legs"]}}
    for k in ("P2", "P3"):
        if not out[k]["legs"]:
            out.pop(k)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
