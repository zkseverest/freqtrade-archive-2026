#!/usr/bin/env python3
"""Топ-5 модификаций по каждой паре ЭШЕЛОНА 2 и ZEC (копия _m2h_pairs_summary_render.py, 09.10.2026): фильтр 2026 > 0, ранг = место по USDT/год 2022–2025 + место по PF ср 2022–2026.

Вход — `_pool_stats.json` (VPS-2 `runs/_pool_stats.py`). Выход — markdown в stdout.
"""
from __future__ import annotations

import json
import re
import sys

POOL = json.load(open(sys.argv[1]))
# --noml — только модификации без ML (указание пользователя 09.10 07:30: до конца ML-фаз в таблицах только без ML); --short — без колонки сидов и
# с паспортом до первых трёх слоёв (восстановлено директором 09.10 08:25 после случайной перезаписи версии сессии, журнал §9)
NOML, SHORT = "--noml" in sys.argv, "--short" in sys.argv
for _r in POOL:
    _r["years"] = {int(k): v for k, v in _r["years"].items()}
IS = (2022, 2023, 2024, 2025)
ALL = (2022, 2023, 2024, 2025, 2026)
PF_CAP = 10.0
BASES = {"ENJ": "t2p1_enj_s10_50_s2.5t5_h48", "AAVE": "t2p1_aave_w10_50_s3t5_h72", "AVAX": "t2p1_avax_e10_40_s2t6_h72", "DASH": "t2p1_dash_e8_34_s3t4_h96", "EGLD": "t2p1_egld_w10_50_s2.5t6_h96", "FIL": "t2p1_fil_w10_50_s3t4_h72", "ARPA": "t2p1_arpa_e5_20_s1t6_h96", "DOGE": "t2p1_doge_w10_50_s2t8_h48", "ADA": "t2p1_ada_e12_48_s2.5t6_h96", "LTC": "t2p1_ltc_w10_50_s3t4_h96", "SOL": "t2p1_sol_e12_48_s3t6_h96", "QTUM": "t2p1_qtum_s5_20_s1.5t3_h48", "ZEC": "z1_zec_e520_s3_h36_zvt"}
SEED_RE = re.compile(r"(_s4[46]$|^pp3d_|^zs4[246]_|^zcs_|^zk\d+s(45|47|48|52)_)")
HEAD = {"mae": "просадка (MAE)", "sl": "вероятность стопа", "r": "исход в R", "tp": "тейк раньше стопа",
        "to": "тайм-аут", "mfe": "макс. ход (MFE)", "pct": "доход %"}

by = {r["cfg"]: r for r in POOL}


def metrics(r: dict) -> dict:
    y = r["years"]
    s_is = sum(y[k]["S"] for k in IS)
    n_is = sum(y[k]["N"] for k in IS)
    st_is = sum(y[k]["ST"] for k in IS)
    pfs = [min(y[k]["PF"], PF_CAP) for k in ALL if k in y]
    return {"py": s_is / 4, "avg_st": st_is / n_is if n_is else 0, "eq": (100 * s_is / st_is) * n_is / 4 if st_is else 0,
            "pf_avg": sum(pfs) / len(pfs), "pf_min": min(pfs), "s26": y.get(2026, {}).get("S", float("nan")),
            "nyr": n_is / 4}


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


def row(r: dict, tag: str) -> str:
    mt = metrics(r)
    y = r["years"]
    sd = seeds_of(r["cfg"])
    if sd:
        ss = []
        for s in sd:
            ms = metrics(by[s])
            ss.append(f"{ms['py']:+.0f} · {ms['pf_min']:.2f} · {ms['s26']:+.0f}")
        seeds = " / ".join(ss)
    else:
        seeds = "не считались"
    yc = " | ".join(cell(y[k]) if k in y else "—" for k in ALL)
    desc = describe(r["cfgd"])
    if SHORT:
        desc = "; ".join(desc.split("; ")[:3]) + (" …" if desc.count("; ") > 2 else "")
        return (f"| {tag} | {desc} | `{r['cfg']}` | {yc} | {mt['py']:+.0f} ({mt['avg_st']:.0f}; {mt['eq']:+.0f}) | "
                f"{mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | {r['DD']:.0f} |")
    return (f"| {tag} | {desc} | `{r['cfg']}` | {yc} | {mt['py']:+.0f} ({mt['avg_st']:.0f}; {mt['eq']:+.0f}) | "
            f"{mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | {r['DD']:.0f} | {seeds} |")


HDR = ("| # | Что входит в модификацию | Конфиг | 2022 | 2023 | 2024 | 2025 | 2026 (янв–авг) | USDT/год 2022–25 (ср. стейк; при стейке 100) | "
       "PF ср 2022–26 | PF мин 2022–26 | Макс. просадка, USDT | Сиды 44 / 46: USDT/год · PF мин · 2026 |\n"
       "|---|---|---|---|---|---|---|---|---|---|---|---|---|")


def table(pair: str) -> str:
    cand = [r for r in POOL if r["cfgd"].get("pair") == pair and not SEED_RE.search(r["cfg"]) and 2026 in r["years"]
            and not (NOML and r["cfgd"].get("ml"))]
    allc = len(cand)
    pos = [r for r in cand if r["years"][2026]["S"] > 0]
    seen, uniq = set(), []
    for r in sorted(pos, key=lambda r: (len(r["cfg"]), r["cfg"])):
        sig = tuple((r["years"][k]["S"], r["years"][k]["N"]) for k in ALL if k in r["years"])
        if sig in seen:
            continue
        seen.add(sig)
        uniq.append(r)
    ms = {r["cfg"]: metrics(r) for r in uniq}
    rp = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["py"]))}
    rf = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["pf_avg"]))}
    top = sorted(ms, key=lambda c: (rp[c] + rf[c], rp[c]))[:5]
    hdr = HDR
    if SHORT:
        h1, h2 = HDR.split("\n")
        hdr = h1.rsplit(" Сиды 44 / 46", 1)[0].rstrip(" |") + " |\n" + h2[: -len("---|")]
    out = [f"Вариантов посчитано {allc}{' (только без ML)' if NOML else ''}; с 2026 > 0 — {len(pos)} (без дублей с одинаковыми сделками — {len(uniq)}).", "", hdr]
    for i, c in enumerate(top, 1):
        out.append(row(by[c], str(i)))
    b = by.get(BASES[pair])
    if b:
        out.append(row(b, "база"))
    return "\n".join(out)


if __name__ == "__main__":
    for p in ('ENJ', 'AAVE', 'AVAX', 'DASH', 'EGLD', 'FIL', 'ARPA', 'DOGE', 'ADA', 'LTC', 'SOL', 'QTUM', 'ZEC'):
        print(f"\n### {p}\n")
        print(table(p))
