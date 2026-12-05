#!/usr/bin/env python3
"""Эшелон 2, добор «докупка (интра) — расширенная сетка» (решение пользователя 12.10.2026, бриф Tier2 §15 v6).

Сетка докупки по касанию цены (`macross.intra {enabled, pullback_atr k, target_atr m, trigger rate}` + `position_adjustment_enable true`):
откат k ∈ {0.25, 0.35, 0.5, 0.75, 1} ATR × цель m ∈ {1, 1.5, 2, 3} ATR, **с учётом стопа и тейка каркаса пары** (указание пользователя:
«если стоп 2 и тейк 6 — все варианты; если стоп 1 / тейк 3 — диапазон хода меньше»): k ≤ 0.5 × стоп (докупка не глубже половины стопа),
m ≤ 0.75 × тейк. Итог: 20 точек у пар со стопом ≥ 2 и тейком ≥ 4; ARPA (1 / 6) — 12; QTUM (1.5 / 3) — 12.

Режимы:
  base  — `t2ix_<пара>_k{k}_m{m}[_sz025|_sz05]`: каркас «чемпион» без ML (`t2p1_*`), докупка отдельно и с сайзингом нед. ×2/×0.25 и ×2/×0.5 (672 конфига);
  combo — `t2ixc_<пара>_k{k}_m{m}_sz{025|05}_tc{X}`: 3 лучшие точки докупки пары (ранг по `t2ix` без сайзинга: место по USDT/год + место по PF ср 2022–26)
          поверх сайзинга ×2/×0.25 и ×2/×0.5 + трейла по закрытиям X (лучшая точка оси «трейл + сайзинг» добора `t2bx`) (72 конфига);
  ml    — `t2ixm_<пара>_{A|B}_k{k}_m{m}`: та же сетка на ML-носителе пары (носитель лучших ML-модификаций пары), сид 42, каденция 30 (212 конфигов).
Запуск — хост VPS-2 (стандартная библиотека): python3 analytics/runs/_m2h_t2_ix_gen.py {base|combo|ml} --write
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
BASES = {"ENJ": "t2p1_enj_s10_50_s2.5t5_h48", "AAVE": "t2p1_aave_w10_50_s3t5_h72", "AVAX": "t2p1_avax_e10_40_s2t6_h72",
         "DASH": "t2p1_dash_e8_34_s3t4_h96", "EGLD": "t2p1_egld_w10_50_s2.5t6_h96", "FIL": "t2p1_fil_w10_50_s3t4_h72",
         "ARPA": "t2p1_arpa_e5_20_s1t6_h96", "DOGE": "t2p1_doge_w10_50_s2t8_h48", "ADA": "t2p1_ada_e12_48_s2.5t6_h96",
         "LTC": "t2p1_ltc_w10_50_s3t4_h96", "SOL": "t2p1_sol_e12_48_s3t6_h96", "QTUM": "t2p1_qtum_s5_20_s1.5t3_h48"}
# лучшая точка трейла оси «трейл + сайзинг ×2/×0.25» добора t2bx (сводка эшелона 2 §1.1, редакция 12.10)
BEST_TRAIL = {"DASH": 4.0, "AAVE": 2.5, "ENJ": 5.0, "ADA": 4.0, "LTC": 2.0, "SOL": 5.0, "AVAX": 3.0, "EGLD": 5.0, "DOGE": 4.0,
              "QTUM": 4.0, "FIL": 5.0, "ARPA": 2.0}
# ML-носитель пары = носитель её лучших ML-модификаций (сводка §3, редакция 12.10; AVAX — по рангу без фильтра 2026)
ML_CARRIER = {"DASH": ("B", "t2p3c_dash_E_sc24_l2_c25_em50"), "AAVE": ("A", "t2p3_aave_mae18_c40"),
              "ENJ": ("B", "t2p3c_enj_D_tp24c50_m18c25_em60"), "ADA": ("B", "t2p3c_ada_D_r36c50_m36c25_dq67"),
              "LTC": ("B", "t2p3c_ltc_D_r24c50_m36c25_em50"), "SOL": ("A", "t2p3c_sol_tp24_c25_dq67"),
              "EGLD": ("B", "t2p3b_egld_E_sc36_l2_c60"), "DOGE": ("B", "t2p3c_doge_D_r36c25_m24c25_em50"),
              "QTUM": ("B", "t2p3b_qtum_D_r24c25_m8c40"), "AVAX": ("B", "t2p3c_avax_E_sc24_l2_c25_vs67")}
K = (0.25, 0.35, 0.5, 0.75, 1.0)
M = (1.0, 1.5, 2.0, 3.0)
SIZ = {"sz025": {"wtrend": {"up": 2.0, "down": 0.25}}, "sz05": {"wtrend": {"up": 2.0, "down": 0.5}}}
YEARS = (2022, 2023, 2024, 2025, 2026)


def g(x: float) -> str:
    return f"{x:g}"


def grid(sl: float, tp: float) -> list[tuple[float, float]]:
    """Точки (откат, цель) с учётом стопа и тейка: k ≤ 0.5·стоп, m ≤ 0.75·тейк."""
    return [(k, m) for k in K for m in M if k <= 0.5 * sl + 1e-9 and m <= 0.75 * tp + 1e-9]


def intra(k: float, m: float) -> dict:
    return {"enabled": True, "pullback_atr": k, "target_atr": m, "trigger": "rate"}


def write(name: str, c: dict, q: list[str], group: str, model: str, do: bool) -> None:
    c["bot_name"] = f"MACross-2H-{name}"
    if "freqai" in c:
        c["freqai"]["identifier"] = name
    if do:
        (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
    q.append(f"{group}\tm2h/{name}\t-\t{model}")


def load_pool_mod():
    spec = importlib.util.spec_from_file_location("pool", ROOT / "runs/_m2h_t2_summary_pool.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def rank_points(pair: str) -> list[tuple[float, float]]:
    """Ранг точек `t2ix` пары без сайзинга по zip: место по USDT/год 2022–25 + место по PF ср 2022–26 (PF ≤ 10)."""
    P = load_pool_mod()
    c0 = json.loads((CDIR / f"{BASES[pair]}.json").read_text())["macross"]
    met = {}
    for k, m in grid(float(c0["sl_mult"]), float(c0["tp_mult"])):
        name = f"t2ix_{pair.lower()}_k{g(k)}_m{g(m)}"
        s_is, pfs = 0.0, []
        for y in YEARS:
            zp = P.zip_path(name, y)
            if zp is None:
                raise SystemExit(f"нет zip {name} {y} — режим combo только после t2ix")
            pr = [x[1] for x in P.trades(zp)]
            w, l = sum(x for x in pr if x > 0), -sum(x for x in pr if x < 0)
            pfs.append(min(w / l if l > 0 else (10.0 if w > 0 else 0.0), 10.0))
            if y < 2026:
                s_is += sum(pr)
        met[(k, m)] = (s_is / 4, sum(pfs) / len(pfs))
    rp = {p: i for i, p in enumerate(sorted(met, key=lambda p: -met[p][0]))}
    rf = {p: i for i, p in enumerate(sorted(met, key=lambda p: -met[p][1]))}
    return sorted(met, key=lambda p: (rp[p] + rf[p], rp[p]))[:3]


def main() -> None:
    mode, do = sys.argv[1], "--write" in sys.argv
    q: list[str] = []
    if mode == "base":
        for pair, base in BASES.items():
            c0 = json.loads((CDIR / f"{base}.json").read_text())
            assert "freqai" not in c0
            for k, m in grid(float(c0["macross"]["sl_mult"]), float(c0["macross"]["tp_mult"])):
                for sz in ("", "sz025", "sz05"):
                    c = copy.deepcopy(c0)
                    c["position_adjustment_enable"] = True
                    c["macross"]["intra"] = intra(k, m)
                    if sz:
                        c["macross"]["sizing"] = copy.deepcopy(SIZ[sz])
                    write(f"t2ix_{pair.lower()}_k{g(k)}_m{g(m)}" + (f"_{sz}" if sz else ""), c, q, "T2IX", "base", do)
        tag = "t2ix"
    elif mode == "combo":
        for pair, base in BASES.items():
            c0 = json.loads((CDIR / f"{base}.json").read_text())
            pts = rank_points(pair)
            print(pair, "лучшие точки докупки:", pts, "трейл", BEST_TRAIL[pair])
            for k, m in pts:
                for sz in ("sz025", "sz05"):
                    c = copy.deepcopy(c0)
                    c["position_adjustment_enable"] = True
                    c["macross"].update({"intra": intra(k, m), "sizing": copy.deepcopy(SIZ[sz]),
                                         "runner_mode": "trailc", "runner_trail_atr": BEST_TRAIL[pair]})
                    write(f"t2ixc_{pair.lower()}_k{g(k)}_m{g(m)}_{sz}_tc{g(BEST_TRAIL[pair])}", c, q, "T2IXC", "base", do)
        tag = "t2ixc"
    elif mode == "ml":
        for pair, car in ML_CARRIER.items():
            if car is None:
                continue
            ab, src = car
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            assert "freqai" in c0, src
            fr = json.loads((CDIR / f"{BASES[pair]}.json").read_text())["macross"]
            assert (c0["macross"]["sl_mult"], c0["macross"]["tp_mult"]) == (fr["sl_mult"], fr["tp_mult"]), f"{src}: стоп/тейк ≠ каркас"
            for k, m in grid(float(fr["sl_mult"]), float(fr["tp_mult"])):
                c = copy.deepcopy(c0)
                c["position_adjustment_enable"] = True
                c["macross"]["intra"] = intra(k, m)
                write(f"t2ixm_{pair.lower()}_{ab}_k{g(k)}_m{g(m)}", c, q, "T2IXM", "XGBoostMultiMACross", do)
        tag = "t2ixm"
    else:
        raise SystemExit("режим: base | combo | ml")
    if do:
        (ROOT / f"run_queue_{tag}.tsv").write_text("\n".join(q) + "\n")
    print(f"{tag}: конфигов {len(q)}, прогонов {len(q) * 5}")


if __name__ == "__main__":
    main()
