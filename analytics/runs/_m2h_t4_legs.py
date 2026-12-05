#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_legs.py` (не меняется): правило выбора ног — то же, ДОСЛОВНО (бриф §8 п. 2 (4)), ноги только эшелона 4 (OP, SUI).
Отличия от t3 — только годы (бриф §1.1, `_m2h_t4_win.py`):
  • метрики варианта — по IS-годам ЕГО класса: без ML OP 2023–2025 / SUI 2024–2025; с ML OP 2024–2025 / SUI 2025 (у SUI «IS = 1 год (2025)»: PF ср = PF 2025);
    делитель — число IS-лет окна (было `/ 4`); экв. = 100·Σ IS / Σ стейков IS × сделок/год (формула брифа, не среднее годовых);
  • К2 для П2 / П3 («выше базы «чемпион» по экв. и PF мин») — база считается на ОКНЕ ML пары (OP 2024–2025, SUI 2025), а не на своём окне
    (сравнение «ML ↔ без ML» только на общем окне ML); в описании ноги рядом — числа базы на окне ML и на её полном окне;
  • у каждого портфеля в JSON — `ml` (класс ног) и `win` = пересечение IS-окон ног (+ 2026): П1 / REF (OP ∩ SUI без ML) = 2024–2025, П2 / П3 (ML) = 2025
    (если нога одна — её окно); портфели (`_m2h_t4_portfolios*.py`) считают сумму ног на этом окне, а ногу — ещё и на её собственном окне.
Исходная шапка: Эшелон 3 MACross-2h — выбор ног виртуальных портфелей по пулу вариантов (`_m2h_t3_summary_pool.py`, JSON). Копия `_m2h_t2_legs.py` (15.10.2026):
правило выбора ног — ДОСЛОВНО правило журнала эшелона 2 §9 09.10 17:40 (бриф Tier3 §8 п. 2 (4); запрет «подмена поручённого правила аналогом»):
  экв. = 100·Σ IS / Σ стейков IS × сделок/год (формула брифа); PF ср — среднее годовых PF 2022–2025; ориентиры: экв. ≥ 300 И PF ср ≥ 1.5 И 2026 ≥ 0; ≥ 15 сделок/год;
  П1 (без ML): на пару — вариант без ML с ориентирами, лучший по рангу (место по экв. + место по PF ср; равенство → выше PF мин);
  П2 (ML по прибыли): ML-вариант с ориентирами И выше базы «чемпион» пары по экв. и PF мин (К2), максимум экв.;
  П3 (ML по PF): тот же набор, максимум PF ср. REF — базы «чемпион» пар П1.
Отличия t3 от t2: заголовки «Эшелон 3»; ноги bot44 / bot45 и портфели П1all / П3all удалены (решение пользователя 12.10: портфели только из ног эшелона, без чужих ботов).
Только stdlib. ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_legs.py pool.json analytics/runs/m2h/t4/frames.json > legs.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import OOS, WIN, is_years  # noqa: E402


def own_is(r: dict) -> tuple[int, ...]:
    """IS-годы записи пула: поле `win` (`_m2h_t4_summary_pool.py`), иначе — по паре и классу конфига."""
    if r.get("win"):
        return tuple(r["win"]["IS"])
    c = r.get("cfgd") or {}
    return is_years(c["pair"], bool(c.get("ml")))


def wtxt(IS: tuple[int, ...] | list[int]) -> str:
    IS = tuple(IS)
    return f"{IS[0]}–{IS[-1]}" if len(IS) > 1 else f"{IS[0]}, IS = 1 год ({IS[0]})"


def metrics(r: dict, IS: tuple[int, ...] | None = None) -> dict | None:
    """Метрики по IS-годам `IS` (по умолчанию — окно класса записи); нет какого-либо IS-года или 2026 — None."""
    y = {int(k): v for k, v in r["years"].items()}
    IS = tuple(IS or own_is(r))
    if any(k not in y for k in IS) or OOS not in y:
        return None
    s, n, st = sum(y[k]["S"] for k in IS), sum(y[k]["N"] for k in IS), sum(y[k]["ST"] for k in IS)
    pfs = [min(y[k]["PF"], 10.0) for k in IS]
    k = len(IS)
    return {"eq": (100 * s / st) * n / k if st else 0.0, "pf_avg": sum(pfs) / k, "pf_min": min(pfs), "s26": y[OOS]["S"], "nyr": n / k, "IS": IS}


def common_win(pairs: list[str], ml: bool) -> dict:
    """Окно портфеля: пересечение IS-окон ног класса `ml` + 2026 (бриф §8 п. 4; OP ∩ SUI без ML = 2024–2025, с ML = 2025)."""
    s: set[int] | None = None
    for p in pairs:
        w = set(is_years(p, ml))
        s = w if s is None else s & w
    IS = sorted(s or set())
    return {"IS": IS, "Y": IS + [OOS]}


def main() -> None:
    pool, fr = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
    by = {r["cfg"]: r for r in pool}
    out = {"P1": {"title": "Эшелон 4 · П1 — без ML", "ml": False, "legs": {}}, "P2": {"title": "Эшелон 4 · П2 — ML, лучшая прибыль", "ml": True, "legs": {}},
           "P3": {"title": "Эшелон 4 · П3 — ML, лучший PF", "ml": True, "legs": {}}, "REF": {}}
    for p, f in fr.items():
        if p not in WIN:                                     # t4: только пары эшелона 4
            continue
        b = by.get(f.get("ch_cfg"))
        base = metrics(b) if b else None                                   # база на своём окне (без ML)
        base_ml = metrics(b, is_years(p, True)) if b else None             # база на окне ML пары — для К2 у ML-ног
        bml_txt = (f"база на окне ML {wtxt(is_years(p, True))}: экв. {base_ml['eq']:+.0f}, PF мин {base_ml['pf_min']:.2f}" if base_ml else "база на окне ML —")
        bown_txt = (f"база на своём окне {wtxt(is_years(p, False))}: экв. {base['eq']:+.0f}, PF мин {base['pf_min']:.2f}" if base else "база —")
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
            out["P1"]["legs"][p] = [best[0], f"экв. {best[2]['eq']:+.0f}, PF ср {best[2]['pf_avg']:.2f}, мин {best[2]['pf_min']:.2f}, 2026 {best[2]['s26']:+.0f} "
                                             f"(без ML, окно IS {wtxt(best[2]['IS'])})"]
            out["REF"][p] = f["ch_cfg"]
        k2 = [x for x in cand if x[1] and base_ml and x[2]["eq"] > base_ml["eq"] and x[2]["pf_min"] > base_ml["pf_min"]]
        if k2:
            b2 = max(k2, key=lambda x: x[2]["eq"])
            b3 = max(k2, key=lambda x: (x[2]["pf_avg"], x[2]["eq"]))
            for key, bb in (("P2", b2), ("P3", b3)):
                out[key]["legs"][p] = [bb[0], f"экв. {bb[2]['eq']:+.0f}, PF ср {bb[2]['pf_avg']:.2f}, мин {bb[2]['pf_min']:.2f}, 2026 {bb[2]['s26']:+.0f} "
                                              f"(ML, сид 42, каденция 30, окно IS {wtxt(bb[2]['IS'])}); К2: {bml_txt}; {bown_txt}"]
    # t3: «общие» портфели П1all / П3all с ногами bot44 / bot45 удалены (решение пользователя 12.10 — без чужих ботов)
    for k in ("P2", "P3"):
        if not out[k]["legs"]:
            out.pop(k)
    for k in ("P1", "P2", "P3"):                             # t4: окно портфеля = пересечение окон ног
        if k in out:
            out[k]["win"] = common_win(list(out[k]["legs"]), out[k]["ml"])
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
