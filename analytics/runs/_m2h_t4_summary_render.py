#!/usr/bin/env python3
"""Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_summary_render.py` (не меняется): топ-5 модификаций по каждой паре ЭШЕЛОНА 4 (OP, SUI) и ZEC.
Отличия от t3:
  • базы пар — из реестра `analytics/runs/m2h/t4/frames.json`, список пар — OP, SUI (+ ZEC — приложение, окно эшелона 3);
  • годы — ОКНО ПАРЫ И КЛАССА (бриф §1.1; `win` записи пула `_m2h_t4_summary_pool.py`, иначе `_m2h_t4_win.py`) вместо общих 2022–2026 / IS 2022–2025:
    USDT/год, экв. и сделок/год — по IS-годам окна (делитель = число IS-лет окна, было `/ 4`); PF ср / PF мин — по годам окна с 2026
    (как «PF ср 2022–26» формы эшелона 3); добавлены `pf_avg_is` / `pf_min_is` (только IS — для ориентиров) и подпись окна `wt`;
  • `metrics(r, w)` принимает окно явно — так база без ML считается на ОКНЕ ML пары (OP 2024–2025, SUI 2025) для сравнений «ML ↔ без ML» (бриф §1.1);
  • таблица `table(pair, ml)` — отдельно без ML и с ML (в t3 — одна общая, классы ранжировались вместе; у OP / SUI окна классов разные — общий ранг был бы
    сравнением ML с базой на разных окнах); в таблице с ML — две строки базы: на окне ML и на своём окне; ZEC — одна общая таблица, как в t3 (окна классов совпадают);
  • колонки лет — окно пары без ML (оно шире окна ML: OP 2023–2026, SUI 2024–2026); годы вне окна строки — «—»; колонка «окно IS»; у ML-строк SUI — «IS = 1 год (2025)».
Экв. при стейке 100 = 100·Σ USDT IS / Σ стейков IS × сделок/год IS (формула брифа §1; не среднее годовых).
Исходная шапка: Топ-5 модификаций по каждой паре ЭШЕЛОНА 3 и ZEC (копия _m2h_t2_summary_render.py 13.10.2026: базы пар — из реестра
`analytics/runs/m2h/t3/frames.json`, список пар — эшелон 3; логика не меняется): фильтр 2026 > 0, ранг = место по USDT/год 2022–2025 + место по PF ср 2022–2026.

Вход — пул `_m2h_t4_summary_pool.py` (JSON). Выход — markdown в stdout. ЗАПУСК (VPS-2): python3 analytics/runs/_m2h_t4_summary_render.py pool.json [--noml] [--short]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import OOS, WIN, is_years, years  # noqa: E402

POOL = json.load(open(sys.argv[1]))
# --noml — только модификации без ML (указание пользователя 09.10 07:30: до конца ML-фаз в таблицах только без ML); --short — без колонки сидов и
# с паспортом до первых трёх слоёв (восстановлено директором 09.10 08:25 после случайной перезаписи версии сессии, журнал §9)
NOML, SHORT = "--noml" in sys.argv, "--short" in sys.argv
for _r in POOL:
    _r["years"] = {int(k): v for k, v in _r["years"].items()}
T3_YEARS = (2022, 2023, 2024, 2025, 2026)                 # окно ZEC (приложение) — как в эшелоне 3
T3_IS = (2022, 2023, 2024, 2025)
PF_CAP = 10.0
BASES = {p: v["ch_cfg"] for p, v in json.load(open("/root/freqtrade-ai/analytics/runs/m2h/t4/frames.json")).items()}   # каркас «чемпион» эшелона 4
BASES["ZEC"] = "z1_zec_e520_s3_h36_zvt"
PAIRS = ("OP", "SUI")
SEED_RE = re.compile(r"(_s4[46]$|^pp3d_|^zs4[246]_|^zcs_|^zk\d+s(45|47|48|52)_)")
HEAD = {"mae": "просадка (MAE)", "sl": "вероятность стопа", "r": "исход в R", "tp": "тейк раньше стопа",
        "to": "тайм-аут", "mfe": "макс. ход (MFE)", "pct": "доход %"}

by = {r["cfg"]: r for r in POOL}

Win = tuple[tuple[int, ...], tuple[int, ...]]           # (годы окна с 2026, IS-годы)


def win(pair: str | None, ml: bool) -> Win:
    """Окно пары и класса (бриф §1.1); пары вне эшелона 4 (ZEC) — окно эшелона 3."""
    if pair in WIN:
        return years(pair, ml), is_years(pair, ml)
    return T3_YEARS, T3_IS


def win_of(r: dict) -> Win:
    """Окно записи пула: поле `win` (пишет `_m2h_t4_summary_pool.py`), иначе — по паре и классу конфига."""
    w = r.get("win")
    if w:
        return tuple(w["Y"]), tuple(w["IS"])
    c = r.get("cfgd") or {}
    return win(c.get("pair"), bool(c.get("ml")))


def ml_win(pair: str) -> Win:
    """Окно ML пары — общее окно сравнений «ML ↔ без ML» (бриф §1.1)."""
    return win(pair, True)


def cols(pair: str) -> tuple[int, ...]:
    """Колонки лет таблиц пары: окно без ML (шире окна ML)."""
    return win(pair, False)[0]


def wtxt(IS: tuple[int, ...]) -> str:
    """Подпись IS-окна: «2023–25»; один год — «2025 · IS = 1 год (2025)» (у ML-строк SUI — пометка брифа §1.1)."""
    if len(IS) == 1:
        return f"{IS[0]} · IS = 1 год ({IS[0]})"
    return f"{IS[0]}–{str(IS[-1])[2:]}"


def metrics(r: dict, w: Win | None = None) -> dict:
    """Метрики по окну `w` (по умолчанию — окно записи). t3: IS 2022–2025, PF по 2022–2026, делитель 4."""
    Y, IS = w or win_of(r)
    y = r["years"]
    isy = [k for k in IS if k in y]
    nis = len(isy) or 1
    s_is = sum(y[k]["S"] for k in isy)
    n_is = sum(y[k]["N"] for k in isy)
    st_is = sum(y[k]["ST"] for k in isy)
    pfs = [min(y[k]["PF"], PF_CAP) for k in Y if k in y]
    pfi = [min(y[k]["PF"], PF_CAP) for k in isy]
    nan = float("nan")
    return {"py": s_is / nis, "avg_st": st_is / n_is if n_is else 0, "eq": (100 * s_is / st_is) * n_is / nis if st_is else 0,
            "pf_avg": sum(pfs) / len(pfs) if pfs else nan, "pf_min": min(pfs) if pfs else nan, "s26": y.get(OOS, {}).get("S", nan),
            "nyr": n_is / nis, "pf_avg_is": sum(pfi) / len(pfi) if pfi else nan, "pf_min_is": min(pfi) if pfi else nan,
            "Y": Y, "IS": IS, "wt": wtxt(IS), "full_is": len(isy) == len(IS)}


def fq(q: float) -> str:
    return f"{round(q * 100):.0f} %"


def describe(c: dict) -> str:
    m = c["macross"]
    kind = str(m.get("kind", "ema")).upper()
    mb = int(m.get("max_bars", 48))
    parts = [f"{kind} {m.get('short')}/{m.get('long')}, стоп {m.get('sl_mult')} ATR, тейк {m.get('tp_mult')} ATR, барьер {mb} бар. ({mb / 12:g} сут)"]
    if not c.get("ml"):
        parts.append("**без ML**")
    else:
        heads = list(c.get("heads") or [])
        lb = int(m.get("label_bars") or mb)
        hb = m.get("head_bars") or {}
        H = {h: int(hb.get(h, lb)) for h in heads}
        g = str(m.get("gate", "and2"))
        q = float(m.get("pred_quantile", 0.5))
        q2 = float(m.get("pred_quantile_2", 0.5))
        nm = lambda h: f"«{HEAD.get(h, h)} за {H[h]} бар.»"  # noqa: E731
        if g == "slveto":
            ml = f"ML: голова {nm(heads[0])}, пропуск {fq(1 - q)} крестов с наибольшей вероятностью стопа"
        elif g == "score":
            lam = float(m.get("score_lam", 1.0))
            if lam == 0:
                ml = f"ML: голова {nm(heads[0])}, пропуск {fq(q)} худших крестов"
            else:
                ml = f"ML: балл {nm(heads[0])} − {lam:g}·{nm(heads[1])}, пропуск {fq(q)} худших крестов"
        elif g == "and_up":
            ml = f"ML (две головы): {nm(heads[0])} пропуск {fq(q)} худших И {nm(heads[1])} пропуск {fq(q2)} худших"
        elif g == "and2":
            ml = f"ML (две головы): {nm(heads[0])} пропуск {fq(q)} худших И {nm(heads[1])} пропуск {fq(1 - q2)} худших"
        elif g == "argmax":
            ml = (f"ML (три головы за {lb} бар.: тейк / стоп / тайм-аут): вход, если «тейк первым» — наибольшая и выше "
                  f"{round(q * 100)}-го перцентиля")
        elif g == "none":
            ml = "ML обучается, но вход не фильтрует (контроль)"
        else:
            ml = f"ML: gate {g}"
        extra = []
        if c.get("train") not in (None, 365):
            extra.append(f"окно обучения {c['train']} дн")
        if c.get("bt") not in (None, 7):
            extra.append(f"переобучение раз в {c['bt']} дн")
        if c.get("wmul") not in (None, 30):
            extra.append(f"вес событий ×{c['wmul']}")
        if c.get("emb"):
            extra.append(f"эмбарго {c['emb']} бар.")
        if c.get("natrw"):
            extra.append("вес по NATR")
        if c.get("ts") == 0:
            extra.append("без тестовой выборки")
        if c.get("k") and int(c["k"]) > 1:
            extra.append(f"ансамбль {c['k']} моделей")
        parts.append(ml + (f" ({', '.join(extra)})" if extra else ""))
    vs = m.get("vol_state") or {}
    if vs.get("gate_long") is not None:
        parts.append(f"фильтр: нет входов при волатильности выше {round(float(vs['gate_long']) * 100)}-го перцентиля года")
    if (m.get("dtrend_gate") or {}).get("max_q") is not None:
        parts.append(f"фильтр: нет входов при растянутом дневном тренде (выше {round(float(m['dtrend_gate']['max_q']) * 100)}-го перц.)")
    rg = m.get("regime") or {}
    if rg.get("enabled") and rg.get("gate_p") is not None:
        parts.append(f"фильтр EmV: нет входов при вероятности «плохого» режима > {rg['gate_p']}")
    sz = m.get("sizing") or {}
    if sz.get("wtrend"):
        parts.append(f"сайзинг по недельному тренду: стейк ×{sz['wtrend']['up']:g} вверх / ×{sz['wtrend']['down']:g} вниз")
    if sz.get("dtrend"):
        parts.append(f"сайзинг по дневному тренду ×{sz['dtrend']['up']:g} / ×{sz['dtrend']['down']:g}")
    if sz.get("vol"):
        v = sz["vol"]
        parts.append(f"сайзинг по волатильности: ×{v.get('lo', 1):g} / ×{v.get('mid', 1):g} / ×{v.get('hi', 1):g} (низкая / средняя / высокая)")
    if sz.get("natr_target") is not None:
        parts.append(f"стейк ∝ {sz['natr_target']} / NATR (выравнивание риска)")
    it = m.get("intra") or {}
    if it.get("enabled"):
        trig = "по касанию цены" if it.get("trigger") == "rate" else "по закрытию бара"
        parts.append(f"докупка второго стейка при откате {it.get('pullback_atr')} ATR ({trig}), закрытие докупки на +{it.get('target_atr')} ATR")
    if float(m.get("tp_trail_atr") or 0) > 0:
        parts.append(f"тейк-трейл: на уровне тейка не выходить, стоп в {m['tp_trail_atr']} ATR от пика")
    rm = m.get("runner_mode") or ""
    if rm == "trailc":
        parts.append(f"трейл по закрытиям: тейка нет, после уровня тейка или барьера выход при откате закрытия на {m.get('runner_trail_atr')} ATR от пика")
    elif rm == "th":
        parts.append("после уровня тейка держать, пока тренд жив")
    if int(m.get("be12_bars") or 0) > 0:
        parts.append(f"безубыток с {m['be12_bars']}-го бара")
    if float(m.get("exit_be_r") or 0) > 0:
        parts.append(f"безубыток: после хода закрытий на {m['exit_be_r']:g} R стоп переносится на цену входа")
    for rg2 in ([m["regime_dcbb"]] if isinstance(m.get("regime_dcbb"), dict) else list(m.get("regime_dcbb") or [])):
        dfn = {"ratio": f"ширина Боллинджера / ширина Дончиана {rg2.get('n')} бар. ≤ {rg2.get('rho')}", "iron": f"«железный флэт» Дончиан + Боллинджер {rg2.get('n')} бар.",
               "inside": f"Боллинджер внутри Дончиана {rg2.get('n')} бар."}.get(rg2.get("def"), f"{rg2.get('def')} {rg2.get('n')}")
        use = rg2.get("use")
        if use == "size_flat":
            parts.append(f"стейк ×{rg2.get('m')} во флэте на баре сигнала (флэт: {dfn})")
        else:
            parts.append(f"режим флэта ({dfn}): {use}")
    mt = m.get("maturn") or {}
    if mt.get("mode") == "solo" and float(mt.get("act", 0)) >= 99:
        parts.append("тейк снят")
    xc = m.get("exit_cross") or {}
    if xc.get("mode"):
        ev, md, k = xc.get("event", "ema_rev"), xc["mode"], int(xc.get("confirm_bars") or 0)
        conf = f", подтверждение {k} бар." if k else ""
        if ev == "ema_rev":
            txt = {"xexit": "выход на обратном кресте средних каркаса", "xexit_ml": "выход на обратном кресте, если модель входа даёт сигнал в обратную сторону",
                   "flip": "переворот на обратном кресте по обратному сигналу модели", "flip_next": "выход на обратном кресте по сигналу модели, обратный вход через бар",
                   "fc_exit": "на обратном кресте: сигнал сильнее входного — переворот, иначе выход", "fc_hold": "на обратном кресте: сигнал сильнее входного — переворот, иначе держать"}.get(md, md)
        elif ev == "px_ema":
            txt = f"выход: цена за EMA {xc.get('n')} против позиции"
        elif ev == "x_ema":
            txt = f"выход: крест EMA {xc.get('a', 5)}/{xc.get('b')} против позиции"
        elif ev == "px_slow":
            txt = "выход: закрытие за длинной средней каркаса"
        elif ev == "px_fast":
            txt = "выход: закрытие за короткой средней каркаса"
        else:
            txt = f"{ev} {md}"
        parts.append(txt + conf)
    return "; ".join(parts)


def seeds_of(cfg: str) -> list[str]:
    cand = [f"{cfg}_s44", f"{cfg}_s46", f"pp3d_{cfg}_s44", f"pp3d_{cfg}_s46", f"zs44_{cfg}", f"zs46_{cfg}"]
    mz = re.match(r"^zcb_(.*)$", cfg)
    if mz:
        cand += [f"zcs_{mz.group(1)}_s44", f"zcs_{mz.group(1)}_s46"]
    mk = re.match(r"^zk(\d+)s42_(.*)$", cfg)
    if mk:
        kk = int(mk.group(1))
        cand += [f"zk{kk}s{42 + kk}_{mk.group(2)}", f"zk{kk}s{42 + 2 * kk}_{mk.group(2)}"]
    return [c for c in cand if c in by]


def cell(y: dict) -> str:
    pf = "∞" if y["PF"] >= 99 else f"{y['PF']:.2f}"
    return f"{y['S']:+.0f} / {pf} / {y['N']}"


def ycells(r: dict, cs: tuple[int, ...], w: Win | None = None) -> str:
    """Ячейки лет по колонкам `cs`; годы вне окна строки — «—» (t4)."""
    Y = (w or win_of(r))[0]
    return " | ".join(cell(r["years"][k]) if k in r["years"] and k in Y else "—" for k in cs)


def row(r: dict, tag: str, cs: tuple[int, ...], w: Win | None = None) -> str:
    mt = metrics(r, w)
    sd = seeds_of(r["cfg"])
    if sd:
        ss = []
        for s in sd:
            ms = metrics(by[s])
            ss.append(f"{ms['py']:+.0f} · {ms['pf_min']:.2f} · {ms['s26']:+.0f}")
        seeds = " / ".join(ss)
    else:
        seeds = "не считались"
    yc = ycells(r, cs, w)
    desc = describe(r["cfgd"])
    if SHORT:
        desc = "; ".join(desc.split("; ")[:3]) + (" …" if desc.count("; ") > 2 else "")
        return (f"| {tag} | {desc} | `{r['cfg']}` | {mt['wt']} | {yc} | {mt['py']:+.0f} ({mt['avg_st']:.0f}; {mt['eq']:+.0f}) | "
                f"{mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | {r['DD']:.0f} |")
    return (f"| {tag} | {desc} | `{r['cfg']}` | {mt['wt']} | {yc} | {mt['py']:+.0f} ({mt['avg_st']:.0f}; {mt['eq']:+.0f}) | "
            f"{mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | {r['DD']:.0f} | {seeds} |")


def hdr(cs: tuple[int, ...]) -> str:
    """Шапка таблицы с колонками лет пары (t3 — фиксированные 2022…2026)."""
    yh = " | ".join(f"{k} (янв–авг)" if k == OOS else str(k) for k in cs)
    h1 = (f"| # | Что входит в модификацию | Конфиг | окно IS | {yh} | USDT/год IS (ср. стейк; при стейке 100) | "
          "PF ср (окно с 2026) | PF мин (окно с 2026) | Макс. просадка, USDT | Сиды 44 / 46: USDT/год · PF мин · 2026 |")
    h2 = "|---" * (9 + len(cs)) + "|"
    if SHORT:
        h1 = h1.rsplit(" Сиды 44 / 46", 1)[0].rstrip(" |") + " |"
        h2 = h2[: -len("---|")]
    return h1 + "\n" + h2


def table(pair: str, ml: bool | None) -> str:
    """Топ-5 пары по классу (`ml` None — оба класса вместе, только для ZEC, у которого окна классов совпадают)."""
    cand = [r for r in POOL if r["cfgd"].get("pair") == pair and not SEED_RE.search(r["cfg"]) and OOS in r["years"]
            and (ml is None or bool(r["cfgd"].get("ml")) == ml) and not (NOML and r["cfgd"].get("ml"))]
    allc = len(cand)
    pos = [r for r in cand if r["years"][OOS]["S"] > 0]
    seen, uniq = set(), []
    for r in sorted(pos, key=lambda r: (len(r["cfg"]), r["cfg"])):
        sig = tuple((r["years"][k]["S"], r["years"][k]["N"]) for k in sorted(r["years"]))
        if sig in seen:
            continue
        seen.add(sig)
        uniq.append(r)
    ms = {r["cfg"]: metrics(r) for r in uniq}
    rp = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["py"]))}
    rf = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["pf_avg"]))}
    top = sorted(ms, key=lambda c: (rp[c] + rf[c], rp[c]))[:5]
    cs = cols(pair)
    kind = {None: "", False: " без ML", True: " с ML"}[ml]
    out = [f"Вариантов{kind} посчитано {allc}{' (только без ML)' if NOML else ''}; с 2026 > 0 — {len(pos)} (без дублей с одинаковыми сделками — {len(uniq)}).", "", hdr(cs)]
    for i, c in enumerate(top, 1):
        out.append(row(by[c], str(i), cs))
    b = by.get(BASES[pair])
    if b:
        if ml:                                                   # t4: база на окне ML пары (сравнение «ML ↔ без ML») и на своём окне
            out.append(row(b, f"база (окно ML {wtxt(ml_win(pair)[1])})", cs, ml_win(pair)))
            out.append(row(b, f"база (своё окно {wtxt(win_of(b)[1])})", cs))
        else:
            out.append(row(b, "база", cs))
    return "\n".join(out)


if __name__ == "__main__":
    for p in PAIRS:
        print(f"\n### {p} — без ML (окно IS {wtxt(win(p, False)[1])})\n")
        print(table(p, False))
        if not NOML:
            print(f"\n### {p} — с ML (окно IS {wtxt(win(p, True)[1])})\n")
            print(table(p, True))
    print("\n### ZEC (приложение, окно эшелона 3: IS 2022–2025)\n")
    print(table("ZEC", None))
