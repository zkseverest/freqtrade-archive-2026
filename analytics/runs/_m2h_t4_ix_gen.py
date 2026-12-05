#!/usr/bin/env python3
"""Эшелон 4 (бриф MACross2h_Pairs_Tier4, 19.10.2026) — КОПИЯ `_m2h_t3_ix_gen.py` (не меняется): реестр `t4/frames.json`, префиксы `t4ix*`;
ранги combo — по годам пары без ML (`_m2h_t4_win.py`: IS OP 2023–2025 / SUI 2024–2025, + 2026 в PF ср), вместо общих 2022–2026.
Исходная шапка эшелона 3: Эшелон 3 — «докупка (интра) по сетке с правилом стопа / тейка» (бриф MACross2h_Pairs_Tier4 §4, 13.10.2026). Копия `_m2h_t2_ix_gen.py`
(эшелон 2, не меняется): пары и каркасы — из реестра `analytics/runs/m2h/t4/frames.json`, префикс `t4ix`; отличия — (1) лучший трейл связок
считается по zip `t4bx` (в эшелоне 2 был вписан руками из сводки), (2) режим ml — на ОБОИХ ML-носителях пары A и B (бриф Tier4 §4, фаза 4).

Сетка докупки по касанию цены (`macross.intra {enabled, pullback_atr k, target_atr m, trigger rate}` + `position_adjustment_enable true`):
откат k ∈ {0.25, 0.35, 0.5, 0.75, 1} ATR × цель m ∈ {1, 1.5, 2, 3} ATR, с учётом стопа и тейка каркаса пары: k ≤ 0.5 × стоп, m ≤ 0.75 × тейк.

Режимы:
  base  — `t4ix_<пара>_k{k}_m{m}[_sz025|_sz05]`: каркас «чемпион» без ML (`t4p1_*`), докупка отдельно и с сайзингом нед. ×2/×0.25 и ×2/×0.5;
  combo — `t4ixc_<пара>_k{k}_m{m}_sz{025|05}_tc{X}`: 3 лучшие точки докупки пары (ранг по `t4ix` без сайзинга: место по USDT/год + место по PF ср
          2022–26) поверх сайзинга ×2/×0.25 и ×2/×0.5 + трейл по закрытиям X — лучшая точка оси «трейл + сайзинг ×2/×0.25» (`t4bx_<пара>_tcX_sz025`,
          ранг: место по экв. при стейке 100 + место по PF ср 2022–26, как сводка эшелона 2 §1.1);
  ml    — `t4ixm_<пара>_{A|B}_k{k}_m{m}`: та же сетка на ML-носителях A и B пары (`frames[p]["carriers"]`), сид 42, каденция 30.
Запуск — хост VPS-2 (стандартная библиотека): python3 analytics/runs/_m2h_t4_ix_gen.py {base|combo|ml} --write
"""
from __future__ import annotations

import copy
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path("/root/freqtrade-ai")
CDIR = ROOT / "configs/pairs/m2h"
FRAMES = ROOT / "analytics/runs/m2h/t4/frames.json"
K = (0.25, 0.35, 0.5, 0.75, 1.0)
M = (1.0, 1.5, 2.0, 3.0)
TRAIL = (2.0, 2.5, 3.0, 4.0, 5.0, 6.0)
SIZ = {"sz025": {"wtrend": {"up": 2.0, "down": 0.25}}, "sz05": {"wtrend": {"up": 2.0, "down": 0.5}}}
sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import is_years, years as win_years  # noqa: E402  окна по паре (бриф §1.1)


def frames() -> dict:
    return json.loads(FRAMES.read_text())


def bases() -> dict[str, str]:
    """Пара → конфиг каркаса «чемпион» (`t4p1_*`)."""
    return {p: v["ch_cfg"] for p, v in frames().items() if v.get("ch_cfg")}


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
        assert c["freqai"]["backtest_period_days"] == 30 and c["freqai"]["live_retrain_hours"] == 720, f"{name}: каденция ≠ 30"
        assert c["freqai"]["model_training_parameters"]["seed"] == 42, f"{name}: сид ≠ 42"
    if do:
        (CDIR / f"{name}.json").write_text(json.dumps(c, ensure_ascii=False, indent=1))
    q.append(f"{group}\tm2h/{name}\t-\t{model}")


def load_pool_mod():
    spec = importlib.util.spec_from_file_location("pool", ROOT / "runs/_m2h_t2_summary_pool.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def year_rows(P, name: str, pair: str) -> list[list[tuple[int, float, float]]]:
    """Сделки по годам пары без ML (IS-годы, затем 2026)."""
    out = []
    for y in win_years(pair, False):
        zp = P.zip_path(name, y)
        if zp is None:
            raise SystemExit(f"нет zip {name} {y} — режим combo только после t4ix и t4bx")
        out.append(P.trades(zp))
    return out


def pf_capped(pr: list[float]) -> float:
    w, l = sum(x for x in pr if x > 0), -sum(x for x in pr if x < 0)
    return min(w / l if l > 0 else (10.0 if w > 0 else 0.0), 10.0)


def rank_points(P, pair: str, base: str) -> list[tuple[float, float]]:
    """Ранг точек `t4ix` пары без сайзинга по zip: место по USDT/год 2022–25 + место по PF ср 2022–26 (PF ≤ 10)."""
    c0 = json.loads((CDIR / f"{base}.json").read_text())["macross"]
    met = {}
    for k, m in grid(float(c0["sl_mult"]), float(c0["tp_mult"])):
        ys = year_rows(P, f"t4ix_{pair.lower()}_k{g(k)}_m{g(m)}", pair)
        ni = len(is_years(pair, False))
        s_is = sum(x[1] for t in ys[:ni] for x in t)
        met[(k, m)] = (s_is / ni, sum(pf_capped([x[1] for x in t]) for t in ys) / len(ys))
    rp = {p: i for i, p in enumerate(sorted(met, key=lambda p: -met[p][0]))}
    rf = {p: i for i, p in enumerate(sorted(met, key=lambda p: -met[p][1]))}
    return sorted(met, key=lambda p: (rp[p] + rf[p], rp[p]))[:3]


def best_trail(P, pair: str) -> float:
    """Лучшая точка оси «трейл + сайзинг ×2/×0.25» (`t4bx_<пара>_tcX_sz025`): место по экв. при стейке 100 (100·Σ/Σст × N/год, IS) + место по PF ср 2022–26."""
    met = {}
    for x in TRAIL:
        ys = year_rows(P, f"t4bx_{pair.lower()}_tc{g(x)}_sz025", pair)
        ni = len(is_years(pair, False))
        s = sum(r[1] for t in ys[:ni] for r in t)
        st = sum(r[2] for t in ys[:ni] for r in t)
        n = sum(len(t) for t in ys[:ni])
        met[x] = ((100.0 * s / st) * n / ni if st > 0 else 0.0, sum(pf_capped([r[1] for r in t]) for t in ys) / len(ys))
    re_ = {x: i for i, x in enumerate(sorted(met, key=lambda x: -met[x][0]))}
    rf = {x: i for i, x in enumerate(sorted(met, key=lambda x: -met[x][1]))}
    return sorted(met, key=lambda x: (re_[x] + rf[x], re_[x]))[0]


def main() -> None:
    mode, do = sys.argv[1], "--write" in sys.argv
    q: list[str] = []
    if mode == "base":
        for pair, base in bases().items():
            c0 = json.loads((CDIR / f"{base}.json").read_text())
            assert "freqai" not in c0
            for k, m in grid(float(c0["macross"]["sl_mult"]), float(c0["macross"]["tp_mult"])):
                for sz in ("", "sz025", "sz05"):
                    c = copy.deepcopy(c0)
                    c["position_adjustment_enable"] = True
                    c["macross"]["intra"] = intra(k, m)
                    if sz:
                        c["macross"]["sizing"] = copy.deepcopy(SIZ[sz])
                    write(f"t4ix_{pair.lower()}_k{g(k)}_m{g(m)}" + (f"_{sz}" if sz else ""), c, q, "T4IX", "base", do)
        tag = "t4ix"
    elif mode == "combo":
        P = load_pool_mod()
        for pair, base in bases().items():
            c0 = json.loads((CDIR / f"{base}.json").read_text())
            pts, tr = rank_points(P, pair, base), best_trail(P, pair)
            print(pair, "лучшие точки докупки:", pts, "трейл", tr)
            for k, m in pts:
                for sz in ("sz025", "sz05"):
                    c = copy.deepcopy(c0)
                    c["position_adjustment_enable"] = True
                    c["macross"].update({"intra": intra(k, m), "sizing": copy.deepcopy(SIZ[sz]),
                                         "runner_mode": "trailc", "runner_trail_atr": tr})
                    write(f"t4ixc_{pair.lower()}_k{g(k)}_m{g(m)}_{sz}_tc{g(tr)}", c, q, "T4IXC", "base", do)
        tag = "t4ixc"
    elif mode == "ml":
        fr = frames()
        for pair, base in bases().items():
            cars = fr[pair].get("carriers") or {}
            fm = json.loads((CDIR / f"{base}.json").read_text())["macross"]
            for ab, src in sorted(cars.items()):
                c0 = json.loads((CDIR / f"{src}.json").read_text())
                assert "freqai" in c0, src
                assert (c0["macross"]["sl_mult"], c0["macross"]["tp_mult"]) == (fm["sl_mult"], fm["tp_mult"]), f"{src}: стоп/тейк ≠ каркас"
                for k, m in grid(float(fm["sl_mult"]), float(fm["tp_mult"])):
                    c = copy.deepcopy(c0)
                    c["position_adjustment_enable"] = True
                    c["macross"]["intra"] = intra(k, m)
                    write(f"t4ixm_{pair.lower()}_{ab}_k{g(k)}_m{g(m)}", c, q, "T4IXM", "XGBoostMultiMACross", do)
        tag = "t4ixm"
    else:
        raise SystemExit("режим: base | combo | ml")
    if do:
        (ROOT / f"run_queue_{tag}.tsv").write_text("\n".join(q) + "\n")
    print(f"{tag}: конфигов {len(q)} (годы — по паре и классу в раннере)")


if __name__ == "__main__":
    main()
