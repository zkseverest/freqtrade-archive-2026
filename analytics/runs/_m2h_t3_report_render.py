#!/usr/bin/env python3
"""Эшелон 3 — таблицы отчёта в форме пользователя (копия `_m2h_t2_report_render.py` 13.10.2026): по каждой паре топ-5 БЕЗ ML, затем топ-5 С ML;
таблицы «лучшая точка оси» выходов (`t3bx`, + ось «трейл + сайзинг ×2/×0.5»), обратного креста по всем k, докупки по группам (`t3ix` / `t3ixc`; с ML — `t3ixm`
на носителях A и B из `frames.json`; `--noml` — без ML-части, бриф Tier3 §2).

Описания и метрики — из `_m2h_t3_summary_render.py` (импорт). Отбор как в форме эшелона: 2026 > 0, дубли по сделкам
схлопнуты, ранг = место по USDT/год 2022–2025 + место по PF ср 2022–2026; строка «база» — каркас «чемпион» без ML.
ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_report_render.py <pool.json> {noml|ml|bx|cross|ix} [--short] [--noml]
"""
from __future__ import annotations

import re
import sys

POOL_PATH, MODE = sys.argv[1], sys.argv[2]
SHORT = "--short" in sys.argv
NOML_ONLY = "--noml" in sys.argv                 # ix: без ML-части (до конца ML-фаз)
sys.argv = [sys.argv[0], POOL_PATH]
import _m2h_t3_summary_render as R  # noqa: E402  (читает пул из sys.argv[1])

PAIRS = R.PAIRS
SH = {"mae": "MAE", "sl": "стоп", "r": "R", "tp": "тейк", "mfe": "MFE", "to": "тайм-аут"}


def short(c: dict, pair: str) -> str:
    """Модификация без каркаса пары (каркас — в заголовке): ML кратко + слои кратко."""
    m = c["macross"]
    out = []
    if c.get("ml"):
        heads = list(c.get("heads") or [])
        mb = int(m.get("max_bars", 48))
        lb = int(m.get("label_bars") or mb)
        hb = m.get("head_bars") or {}
        H = {h: int(hb.get(h, lb)) for h in heads}
        g = str(m.get("gate", "and2"))
        q, q2 = float(m.get("pred_quantile", 0.5)), float(m.get("pred_quantile_2", 0.5))
        nm = lambda h: f"{SH.get(h, h)} {H[h]}"  # noqa: E731
        if g == "slveto":
            out.append(f"ML: {nm(heads[0])} −{round((1 - q) * 100)} %")
        elif g == "score":
            lam = float(m.get("score_lam", 1.0))
            out.append(f"ML: {nm(heads[0])} −{round(q * 100)} %" if lam == 0 else f"ML: балл {nm(heads[0])} − {lam:g}·{nm(heads[1])}, −{round(q * 100)} %")
        elif g == "and_up":
            out.append(f"ML: {nm(heads[0])} −{round(q * 100)} % и {nm(heads[1])} −{round(q2 * 100)} %")
        elif g == "and2":
            out.append(f"ML: {nm(heads[0])} −{round(q * 100)} % и {nm(heads[1])} −{round((1 - q2) * 100)} %")
        elif g == "argmax":
            out.append(f"ML: argmax {lb}")
        else:
            out.append(f"ML: {g}")
    full = R.describe(c).split("; ")
    fr = full[0]
    base = R.by.get(R.BASES.get(pair, ""))
    bfr = R.describe(base["cfgd"]).split("; ")[0] if base else fr
    if fr != bfr:
        a, b = fr.split(", "), bfr.split(", ")
        diff = [x for x, y in zip(a, b) if x != y] if len(a) == len(b) else [fr]
        out.append(", ".join(d.split(" (")[0].replace(" бар.", "").replace(".0 ATR", "").replace(" ATR", "") for d in diff))
    for p in full[1:]:
        if p.startswith("ML") or p == "**без ML**":
            continue
        p = (p.replace("сайзинг по недельному тренду: стейк ", "сайзинг ").replace(" вверх / ", "/").replace(" вниз", "")
             .replace("докупка второго стейка при откате ", "докупка ").replace(" ATR (по касанию цены), закрытие докупки на +", "/")
             .replace(" ATR (по закрытию бара), закрытие докупки на +", "/закр. ")
             .replace("трейл по закрытиям: тейка нет, после уровня тейка или барьера выход при откате закрытия на ", "трейл ")
             .replace("тейк-трейл: на уровне тейка не выходить, стоп в ", "тейк-трейл ").replace(" ATR от пика", "")
             .replace("фильтр: нет входов при волатильности выше 67-го перцентиля года", "фильтр vs67")
             .replace("фильтр: нет входов при растянутом дневном тренде (выше 67-го перц.)", "фильтр dq67")
             .replace("фильтр EmV: нет входов при вероятности «плохого» режима > ", "EmV p")
             .replace("после уровня тейка держать, пока тренд жив", "держать, пока тренд жив")
             .replace("выход на обратном кресте средних каркаса", "выход на обратном кресте"))
        p = re.sub(r"безубыток: после хода закрытий на ([\d.]+) R стоп переносится на цену входа", r"безубыток после \1 R", p)
        p = re.sub(r"EmV p0\.(\d)\b", lambda mm: f"EmV p{mm.group(1)}0", p)
        p = re.sub(r"(\d)\.0\b", r"\1", p)
        if p.startswith("флэт по Дончиану") or "во флэте" in p:
            p = "стейк ×0.5 во флэте"
        out.append(p)
    return "; ".join(out) or "база"


def pick(pair: str, ml: bool) -> tuple[list[str], int, int, int]:
    cand = [r for r in R.POOL if r["cfgd"].get("pair") == pair and not R.SEED_RE.search(r["cfg"]) and 2026 in r["years"]
            and bool(r["cfgd"].get("ml")) == ml]
    pos = [r for r in cand if r["years"][2026]["S"] > 0]
    src = pos if pos else cand          # нет вариантов с 2026 > 0 — лучшие без фильтра (указание пользователя 12.10)
    seen, uniq = set(), []
    for r in sorted(src, key=lambda r: (len(r["cfg"]), r["cfg"])):
        sig = tuple((r["years"][k]["S"], r["years"][k]["N"]) for k in R.ALL if k in r["years"])
        if sig in seen:
            continue
        seen.add(sig)
        uniq.append(r)
    ms = {r["cfg"]: R.metrics(r) for r in uniq}
    rp = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["py"]))}
    rf = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["pf_avg"]))}
    return sorted(ms, key=lambda c: (rp[c] + rf[c], rp[c]))[:5], len(cand), len(pos), len(uniq)


def line(r: dict, tag: str, pair: str) -> str:
    mt = R.metrics(r)
    yc = " | ".join(R.cell(r["years"][k]) if k in r["years"] else "—" for k in R.ALL)
    if SHORT:
        return (f"| {tag} | {short(r['cfgd'], pair)} | {yc} | {mt['py']:+.0f} / {mt['eq']:+.0f} | {mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | "
                f"{mt['nyr']:.0f} | {r['DD']:.0f} |")
    return (f"| {tag} | {R.describe(r['cfgd'])} | `{r['cfg']}` | {yc} | {mt['py']:+.0f} ({mt['avg_st']:.0f}; {mt['eq']:+.0f}) | "
            f"{mt['pf_avg']:.2f} | {mt['pf_min']:.2f} | {mt['nyr']:.0f} | {r['DD']:.0f} |")


HDR_S = ("| # | Модификация | 2022 | 2023 | 2024 | 2025 | 2026 | USDT/год факт / при 100 | PF ср | PF мин | Сделок/год | DD |\n"
         "|---|---|---|---|---|---|---|---|---|---|---|---|")
HDR_F = ("| # | Что входит в модификацию | Конфиг | 2022 | 2023 | 2024 | 2025 | 2026 (янв–авг) | USDT/год 2022–25 (ср. стейк; при стейке 100) | "
         "PF ср 2022–26 | PF мин 2022–26 | Сделок/год | Макс. просадка, USDT |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")


def table(pair: str, ml: bool) -> str:
    top, n_all, n_pos, n_u = pick(pair, ml)
    b = R.by.get(R.BASES[pair])
    fr = R.describe(b["cfgd"]).split("; ")[0] if b else ""
    kind = "с ML" if ml else "без ML"
    head = f"**{pair}** · каркас «чемпион»: {fr}. Вариантов {kind}: {n_all}, с 2026 > 0 — {n_pos} (без дублей — {n_u})."
    if not n_pos and top:
        head += f" **Вариантов {kind} с 2026 > 0 нет — показаны лучшие без фильтра 2026.**"
    elif not top:
        head += f" **Вариантов {kind} нет.**"
    rows = [line(R.by[c], f"{i} = база" if c == R.BASES[pair] else str(i), pair) for i, c in enumerate(top, 1)]
    if b and R.BASES[pair] not in top:
        rows.append(line(b, "база", pair))
    return "\n".join([head, "", HDR_S if SHORT else HDR_F] + rows)


AXES = (("трейл", r"_tc[\d.]+$"), ("трейл + сайзинг ×2/×0.25", r"_tc[\d.]+_sz025$"), ("трейл + сайзинг ×2/×0.5", r"_tc[\d.]+_sz05$"),
        ("безубыток", r"_be[\d.]+$"),
        ("обратный крест, с тейком", r"_xr\d+$"), ("обратный крест, без тейка", r"_xr\d+_nt$"))


def bx_table() -> str:
    """Добор `t2bx`: лучшая точка каждой оси на паре (ранг внутри оси: место по USDT/год + место по PF ср), без фильтра 2026."""
    # 14.10 02:20: база — тоже экв. при стейке 100 (было `py` = факт при среднем стейке — колонка «база» не сравнивалась с осями) + подпись ячейки
    out = ["**Без ML** — лучшая точка оси (ранг: место по USDT/год при стейке 100 + место по PF ср); ячейка: **точка: USDT/год при стейке 100 · PF ср 2022–26 · 2026 Σ**", "",
           "| Пара | база | " + " | ".join(a for a, _ in AXES) + " |", "|---|---|" + "---|" * len(AXES)]
    for p in PAIRS:
        b = R.by[R.BASES[p]]
        mb = R.metrics(b)
        cells = [f"{mb['eq']:+.0f} · {mb['pf_avg']:.2f} · {mb['s26']:+.0f}"]
        for _, rx in AXES:
            rs = [r for r in R.POOL if r["cfg"].startswith(f"t3bx_{p.lower()}_") and re.search(rx, r["cfg"])]
            ms = {r["cfg"]: R.metrics(r) for r in rs}
            rp = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["eq"]))}
            rf = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["pf_avg"]))}
            c = sorted(ms, key=lambda c: (rp[c] + rf[c], rp[c]))[0]
            pt = re.search(r"_(tc[\d.]+|be[\d.]+|xr\d+)", c).group(1).replace("tc", "").replace("be", "").replace("xr", "k")
            m = ms[c]
            cells.append(f"{pt}: {m['eq']:+.0f} · {m['pf_avg']:.2f} · {m['s26']:+.0f}")
        out.append(f"| {p} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def c3(c: str | None, fact: bool = True) -> str:
    """Ячейка «факт / при 100 · PF ср · 2026» (fact=False — «при 100 · PF ср · 2026»)."""
    r = R.by.get(c) if c else None
    if not r:
        return "—"
    m = R.metrics(r)
    return (f"{m['py']:+.0f} / {m['eq']:+.0f} · " if fact else f"{m['eq']:+.0f} · ") + f"{m['pf_avg']:.2f} · {m['s26']:+.0f}"


def cross_tables() -> str:
    out = []
    for nt, title in (("", "с тейком"), ("_nt", "без тейка (тейк снят)")):
        out += [f"**Обратный крест {title}** — ячейка: USDT/год при стейке 100 · PF ср 2022–26 · 2026 Σ", "",
                "| Пара | база | k 0 | k 1 | k 2 | k 3 | k 5 |", "|---|---|---|---|---|---|---|"]
        for p in PAIRS:
            out.append(f"| {p} | {c3(R.BASES[p], False)} | " + " | ".join(c3(f"t3bx_{p.lower()}_xr{k}{nt}", False) for k in (0, 1, 2, 3, 5)) + " |")
        out.append("")
    return "\n".join(out)


def best_of(names: list[str], by_fact: bool = True) -> str | None:
    """Лучший из списка: место по USDT/год (факт) + место по PF ср 2022–26."""
    ms = {c: R.metrics(R.by[c]) for c in names if c in R.by}
    if not ms:
        return None
    key = "py" if by_fact else "eq"
    rp = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c][key]))}
    rf = {c: i for i, c in enumerate(sorted(ms, key=lambda c: -ms[c]["pf_avg"]))}
    return sorted(ms, key=lambda c: (rp[c] + rf[c], rp[c]))[0]


def km(c: str | None) -> str:
    mm = re.search(r"_k([\d.]+)_m([\d.]+)", c or "") or re.search(r"_ir([\d.]+)_([\d.]+)$", c or "")
    return f"{mm.group(1)}/{mm.group(2)}" if mm else ""


def ix_tables() -> str:
    out = ["**Без ML** — лучшая точка «откат / цель» в группе (ранг: место по USDT/год факт + место по PF ср); ячейка: **точка: USDT/год факт / при стейке 100 · PF ср 2022–26 · 2026 Σ**", "",
           "| Пара | точек сетки | база | докупка | докупка + сайзинг ×2/×0.25 | докупка + сайзинг ×2/×0.5 | докупка + сайзинг ×2/×0.25 + трейл | докупка + сайзинг ×2/×0.5 + трейл | без докупки: сайзинг ×2/×0.25 + трейл |",
           "|---|---|---|---|---|---|---|---|---|"]
    for p in PAIRS:
        l = p.lower()
        allc = [r["cfg"] for r in R.POOL if r["cfg"].startswith(f"t3ix_{l}_")]
        g0 = [c for c in allc if not c.endswith(("_sz025", "_sz05"))]
        g25 = [c for c in allc if c.endswith("_sz025")]
        g5 = [c for c in allc if c.endswith("_sz05")]
        cc = [r["cfg"] for r in R.POOL if r["cfg"].startswith(f"t3ixc_{l}_")]
        c25 = [c for c in cc if "_sz025_" in c]
        c5 = [c for c in cc if "_sz05_" in c]
        bx = [r["cfg"] for r in R.POOL if re.match(rf"t3bx_{l}_tc[\d.]+_sz025$", r["cfg"])]
        cells = []
        for grp in (g0, g25, g5, c25, c5):
            b = best_of(grp)
            cells.append(f"{km(b)}: {c3(b)}" if b else "—")
        bb = best_of(bx)
        tc = re.search(r"_tc([\d.]+)_", bb or "")
        out.append(f"| {p} | {len(g0)} | {c3(R.BASES[p])} | " + " | ".join(cells) + f" | {('трейл ' + tc.group(1) + ': ') if tc else ''}{c3(bb)} |")
    if NOML_ONLY:                                  # промежуточные таблицы до конца ML-фаз — только без ML (бриф Tier3 §2)
        return "\n".join(out)
    out += ["", "**С ML** — сетка докупки на ML-носителях A и B пары; ячейка как выше", "",
            "| Пара | носитель | точек сетки | носитель без докупки | докупка по закрытию бара 0.25/2 (фаза 4) | лучшая точка сетки | точек выше носителя по USDT/год и PF ср |",
            "|---|---|---|---|---|---|---|"]
    import json as _json
    fr = _json.load(open("/root/freqtrade-ai/analytics/runs/m2h/t3/frames.json"))
    for p in PAIRS:
        for ab, src in sorted((fr.get(p, {}).get("carriers") or {}).items()):
            suf = src.split("_", 1)[1]
            old = [f"t3p4_{suf}_ic0.25_2"]
            new = [r["cfg"] for r in R.POOL if r["cfg"].startswith(f"t3ixm_{p.lower()}_{ab}_")]
            m0 = R.metrics(R.by[src]) if src in R.by else None
            above = sum(1 for c in new if m0 and R.metrics(R.by[c])["py"] > m0["py"] and R.metrics(R.by[c])["pf_avg"] >= m0["pf_avg"])
            bo, bn = best_of(old), best_of(new)
            out.append(f"| {p} | {ab} | {len(new)} | {c3(src)} | {c3(bo)} | {km(bn)}: {c3(bn)} | {above} из {len(new)} |")
    return "\n".join(out)


if __name__ == "__main__":
    if MODE == "bx":
        print(bx_table())
    elif MODE == "cross":
        print(cross_tables())
    elif MODE == "ix":
        print(ix_tables())
    else:
        for p in PAIRS:
            print()
            print(table(p, MODE == "ml"))
