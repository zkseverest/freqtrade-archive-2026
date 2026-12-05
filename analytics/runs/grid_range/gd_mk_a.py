"""
Grid 1h / 2h / 4h, часть 6, блок A (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.1): файлы узлов 2h на опорах К1-обе и № 1 (обе стороны, плечо 3 без лимита).
  a1  — GK-шорт: шорт только при gk_vol(30) сигнального бара ≥ порога; пороги — квантили GK шорт-сделок 2h q70 / q80 / q90 (--gk) + порог 1h 0.02536 дословно;
  a2a — цель «средняя ± k·ATR»: k ∈ {0.5, 1.0, 1.5} (base_tp_atr);
  a2b — ширина области ≥ w ATR14 2h: w ∈ {3, 4, 5, 6} + квантиль-эквивалент порога 1h (--weq: та же доля отсечённых сигналов, что «≥ 5 ATR» на 1h);
  a3  — правило H шорта «VHF > v И возраст дневного тренда ≤ a»: дословно (признаки закрытых баров 4h, h_short_src 4h) и «в барах 2h» (VHF 56 баров 2h, b56);
        сетка c·15 v {0.30, 0.347, 0.40} × a {0.70, 0.783, 0.86};
  a4  — флэт мажоров (MAJ / BTC, 50 ч, ранг ≤ 0.3): (а) № 1 со слоями bot50 (одна докупка + перезаход 48 ч / ≤ 1 / окно 70; лимит и плечо — post hoc gd_pf);
        (б) вето только лонга / только шорта (xflat_side) на К1 и № 1; (в) узел G 2h (К1 с рангом ATR % ≥ 0.5 — носитель Crypto Index) ± F1 MAJ.
У узлов № 1 контроль sub_rnd разыгрывает сигналы среди сигналов № 1 (sub_keep_pfa 1).
    python3 analytics/runs/grid_range/gd_mk_a.py --gk 0.03 0.035 0.04 --weq 4.2
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List, Tuple

BASE = os.path.dirname(os.path.abspath(__file__))


def load(tag: str) -> List[Dict]:
    with open(os.path.join(BASE, f"nodes_{tag}.json")) as f:
        return json.load(f)


def save(tag: str, items: List[Tuple[Dict, str]]) -> None:
    with open(os.path.join(BASE, f"nodes_{tag}.json"), "w") as f:
        json.dump([n for n, _ in items], f, ensure_ascii=False, indent=1)
    with open(os.path.join(BASE, f"nodes_{tag}_tags.json"), "w") as f:
        json.dump([t for _, t in items], f, ensure_ascii=False, indent=1)
    print(f"nodes_{tag}: {len(items)} узлов")


def opors() -> List[Tuple[str, Dict]]:
    k1 = load("h_1_2")[0]
    n1 = dict(k1, pf_atr_q=0.4, pf_atr_w=100, sub_keep_pfa=1)
    return [("К1", k1), ("№ 1", n1)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gk", nargs=3, type=float, required=True, help="квантили GK шорт-сделок 2h К1 q70 q80 q90")
    ap.add_argument("--gk1", nargs=3, type=float, required=True, help="то же у № 1")
    ap.add_argument("--weq", nargs=2, type=float, required=True, help="ширина 2h (К1, № 1) с ближайшей долей отсечённых сигналов к «≥ 5 ATR» на 1h")
    a = ap.parse_args()
    ops = opors()
    it: List[Tuple[Dict, str]] = []
    for (nm, b), q in zip(ops, (a.gk, a.gk1)):
        it.append((b, f"{nm} (опора)"))
        gk = [(f"q70 {q[0]:.4f}", q[0]), (f"q80 {q[1]:.4f}", q[1]), (f"q90 {q[2]:.4f}", q[2]), ("1h 0.02536", 0.02536)]
        for lab, v in gk:
            it.append((dict(b, gk_short_min=round(v, 6), gk_n=30), f"{nm} · шорт при GK30 ≥ {lab}"))
    save("d_1", it)
    it = []
    for nm, b in ops:
        it.append((b, f"{nm} (опора)"))
        for k in (0.5, 1.0, 1.5):
            it.append((dict(b, base_tp_atr=k), f"{nm} · цель SMA ± {k:g} ATR"))
    save("d_2a", it)
    it = []
    for (nm, b), weq in zip(ops, a.weq):
        it.append((b, f"{nm} (опора)"))
        ws = [3.0, 4.0, 5.0, 6.0] + ([round(weq, 3)] if round(weq, 3) not in (3.0, 4.0, 5.0, 6.0) else [])
        for w in ws:
            it.append((dict(b, mfilt=f"va_w:{w:g}:"), f"{nm} · ширина области ≥ {w:g} ATR" + (" (квантиль-эквивалент 1h ≥ 5)" if w == round(weq, 3) else "")))
    save("d_2b", it)
    it = []
    for nm, b in ops:
        it.append((b, f"{nm} (опора)"))
        for src, vname in (("4h", "vhf28"), ("b56", "vhf56")):
            for v in (0.30, 0.347, 0.40):
                for ag in (0.70, 0.783, 0.86):
                    it.append((dict(b, h_short=f"{vname}:{v:g}:+htf_age::{ag:g}", h_short_src=src),
                               f"{nm} · шорт при {'VHF28 4h' if src == '4h' else 'VHF56 2h'} ≥ {v:g} И возраст тренда ≤ {ag:g}"))
    save("d_3", it)
    k1, n1 = ops[0][1], ops[1][1]
    n1b = dict(n1, max_adds=1, reentry=48, reentry_max=1, va_vp_n=70)
    it = [(n1b, "№ 1 + слои bot50 (одна докупка, перезаход) (опора)"),
          (dict(n1b, xflat="MAJ|50|0.3"), "№ 1 + слои bot50 · вето при флэте MAJ"),
          (dict(n1b, xflat="BTC|50|0.3"), "№ 1 + слои bot50 · вето при флэте BTC")]
    save("d_4a", it)
    it = []
    for nm, b in ops:
        it.append((b, f"{nm} (опора)"))
        for src in ("MAJ", "BTC"):
            for sd, sl in (("both", "обе"), ("long", "только лонг"), ("short", "только шорт")):
                it.append((dict(b, xflat=f"{src}|50|0.3", xflat_side=sd), f"{nm} · вето при флэте {src} — {sl}"))
    save("d_4b", it)
    g = dict(k1, vol_min=0.5)
    it = [(g, "G 2h (К1 с рангом ATR % ≥ 0.5; носитель Crypto Index) (опора)"), (dict(g, xflat="MAJ|50|0.3"), "G 2h · вето при флэте MAJ (F1)"),
          (dict(g, xflat="BTC|50|0.3"), "G 2h · вето при флэте BTC")]
    save("d_4c", it)


if __name__ == "__main__":
    main()
