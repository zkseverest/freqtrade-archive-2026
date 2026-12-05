#!/usr/bin/env python3
"""
Extrema_Swing цикл 4 — таблицы ступени w2 (бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3 w2) по JSON узлов стенда
`z_stand.py sweep` (цикл 3 и цикл 4 вместе; узлы 2h цикла 3 с теми же осями берутся из его JSON — регрессия w0 84 / 84).

Таблицы (markdown, в --out):
  nodes_<tag>.md — «узел × год»: N / PF по годам 2022–2025 · 2026, Σ 2026, USDT / год IS, PF ср / мин, DD K2′, доход на капитал × 3 / × 5,
                   доля 10 лучших дней, пар Σ IS > 0, класс; узел — словами;
  core_<tag>.md  — «ТФ × режим × средняя» (ядро: ложный пробой, свеча отбоя, стоп структурный, 2R, 480 ч);
  tf_<tag>.md    — 4h против 2h на одинаковых средних / выходах / барьерах (в часах): пары узлов, отличающихся только ТФ;
  pairs_<tag>.md — пара × год (N · Σ) для узлов класса B (--pairs_cls B).

    python3 analytics/runs/extrema/w_tables.py --json a.json,b.json --nodes @список.txt --out runs/extrema/z/w2 --tag w2
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Dict, List

IS_YEARS = (2022, 2023, 2024, 2025)
YEARS = IS_YEARS + (2026,)
M_WORD = {"e200_4h": "EMA200 4h", "e50_4h": "EMA50 4h", "e100_4h": "EMA100 4h", "e50d": "EMA50 дн", "e200d": "EMA200 дн"}
TR_WORD = {"a": "свеча отбоя", "b": "пробой лоу", "c": "закрытие под M"}
TP_WORD = {"r2": "2R", "r3": "3R", "trail": "трейлинг", "sup": "до опоры", "none": "без тейка"}


def parse(nid: str) -> Dict:
    d = dict(x.split("=", 1) for x in nid.split("|"))
    v = {} if d["v"] == "ref" else dict(x.split(":", 1) for x in d["v"].split(","))
    d["vv"] = v
    return d


def words(nid: str) -> str:
    """Узел словами: средняя · режим · ретест · триггер · окно · стоп · выход · барьер · лимит."""
    d = parse(nid)
    v = d["vv"]
    parts = [M_WORD.get(v.get("M", "e50d"), v.get("M", "e50d")),
             "без креста" if v.get("rg") == "off" else "крест",
             {"fake": "ложный пробой", "any": "любой ретест", "first": "первый ретест"}[v.get("rt", "first")],
             TR_WORD[v.get("tr", "a")]]
    if v.get("fw", "3") != "3":
        parts.append(f"окно {v['fw']} бар.")
    parts.append("стоп структ." if d["st"] == "struct" else f"стоп {d['st']} ATR")
    parts.append(TP_WORD.get(d["tp"], d["tp"]))
    parts.append(f"{d['bh']} ч")
    if d["lim"] != "0":
        parts.append(f"лимит {d['lim']}")
    return " · ".join(parts)


def f2(x: float) -> str:
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else f"{x:.2f}"


def load(jsons: str) -> Dict[str, Dict]:
    res: Dict[str, Dict] = {}
    for fp in jsons.split(","):
        res.update(json.loads(Path(fp).read_text(encoding="utf-8")))
    return res


def row(nid: str, m: Dict) -> str:
    if not m or m.get("cls") == "empty":
        return f"| {words(nid)} | {parse(nid)['tf']} | 0 | — | — | — | — | — | — | — | — | — | empty |"
    Y = m["years"]
    ns = "/".join(str(Y[str(y)]["n"]) for y in IS_YEARS) + f" · {Y['2026']['n']}"
    ps = "/".join(f2(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {f2(Y['2026']['pf'])}"
    pp = m.get("pairs_pos_is", [0, 0])
    top = m.get("top10_days_share", float("nan"))
    return (f"| {words(nid)} | {parse(nid)['tf']} | {ns} | {ps} | {Y['2026']['sum']:+.0f} | {m['usdt_per_year']:+.0f} | "
            f"{f2(m['pf_mean'])} | {f2(m['pf_min'])} | {m['dd_k2_is']:.0f} | {100 * m['ret_cap3']:+.1f} % · {100 * m['ret_cap5']:+.1f} % | "
            f"{100 * top:.0f} % | {pp[0]}/{pp[1]} | {m['cls']} |")


HEAD = ["| узел (словами) | ТФ | N 22/23/24/25 · 26 | PF 22/23/24/25 · 26 | Σ 2026 | USDT/год IS | PF ср | PF мин | DD K2′ | капитал ×3 · ×5 | "
        "топ-10 дней | пар Σ>0 | класс |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 4 — таблицы w2")
    ap.add_argument("--json", required=True, help="JSON узлов через запятую (позже — перекрывают раньше)")
    ap.add_argument("--nodes", required=True, help="@файл или список через ; — узлы и порядок таблицы")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", required=True)
    ap.add_argument("--pairs_cls", default="B")
    a = ap.parse_args()
    res = load(a.json)
    ids = ([x.strip() for x in Path(a.nodes[1:]).read_text().splitlines() if x.strip()] if a.nodes.startswith("@")
           else [x for x in a.nodes.split(";") if x])
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    miss = [x for x in ids if x not in res]
    md = [f"# Extrema цикл 4 — узлы `{a.tag}` (стенд, шорт, 36 пар, стейк 100 × 3; N / PF по годам входа; IS 2022–2025, 2026 — один взгляд)\n",
          f"Узлов в списке {len(ids)}, без результата {len(miss)}" + (f": {miss[:5]}" if miss else "") + "\n"] + HEAD
    md += [row(x, res.get(x, {})) for x in ids]
    (out / f"nodes_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    # ядро ТФ × режим × средняя
    core = ["# Ядро: ТФ × режим × средняя (ложный пробой, свеча отбоя, стоп структурный, 2R, 480 ч)\n",
            "| ТФ | режим | средняя | PF 22/23/24/25 · 26 | PF мин | PF ср | USDT/год | DD K2′ | капитал ×3 | N мин | класс |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for tf in ("2h", "4h"):
        for rg in ("", ",rg:off"):
            for M in ("e200_4h", "e100_4h", "e50_4h"):
                nid = f"z=Z1|v=M:{M}{rg},rt:fake|tf={tf}|sd=S|st=struct|tp=r2|bh=480|lim=0"
                m = res.get(nid)
                if not m or m.get("cls") == "empty":
                    core.append(f"| {tf} | {'без креста' if rg else 'крест'} | {M_WORD[M]} | нет | | | | | | | |")
                    continue
                Y = m["years"]
                ps = "/".join(f2(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {f2(Y['2026']['pf'])}"
                core.append(f"| {tf} | {'без креста' if rg else 'крест'} | {M_WORD[M]} | {ps} | {f2(m['pf_min'])} | {f2(m['pf_mean'])} | "
                            f"{m['usdt_per_year']:+.0f} | {m['dd_k2_is']:.0f} | {100 * m['ret_cap3']:+.1f} % | {m['n_min']} | {m['cls']} |")
    (out / f"core_{a.tag}.md").write_text("\n".join(core) + "\n", encoding="utf-8")
    # 4h против 2h: пары узлов, отличающихся только ТФ
    tfm = ["# 4h против 2h — одинаковые средняя / режим / ретест / триггер / стоп / выход / барьер (часы)\n",
           "| узел (без ТФ) | 2h: PF 22/23/24/25 · 26; USDT/год; DD; ×3; N мин; класс | 4h: PF …; USDT/год; DD; ×3; N мин; класс |", "|---|---|---|"]

    def cell(m: Dict) -> str:
        if not m or m.get("cls") == "empty":
            return "нет"
        Y = m["years"]
        ps = "/".join(f2(Y[str(y)]["pf"]) for y in IS_YEARS) + f" · {f2(Y['2026']['pf'])}"
        return f"{ps}; {m['usdt_per_year']:+.0f}; {m['dd_k2_is']:.0f}; {100 * m['ret_cap3']:+.1f} %; {m['n_min']}; {m['cls']}"
    for nid in ids:
        if "|tf=4h|" not in nid:
            continue
        n2 = nid.replace("|tf=4h|", "|tf=2h|")
        if n2 in res:
            tfm.append(f"| {words(nid)} | {cell(res[n2])} | {cell(res.get(nid, {}))} |")
    (out / f"tf_{a.tag}.md").write_text("\n".join(tfm) + "\n", encoding="utf-8")
    # пара × год для класса B
    pm: List[str] = []
    for nid in ids:
        m = res.get(nid, {})
        if m.get("cls") not in a.pairs_cls.split(","):
            continue
        py = m["pair_year"]
        pm.append(f"## {words(nid)} · {parse(nid)['tf']} (N · Σ USDT)\n")
        pm.append("| пара | " + " | ".join(str(y) for y in YEARS) + " | Σ IS |")
        pm.append("|---|" + "---|" * (len(YEARS) + 1))
        for p in sorted({k.split("|")[0] for k in py}):
            cells, s_is = [], 0.0
            for y in YEARS:
                v = py.get(f"{p}|{y}")
                cells.append(f"{v[0]} · {v[1]:+.0f}" if v else "—")
                if v and y in IS_YEARS:
                    s_is += v[1]
            pm.append(f"| {p} | " + " | ".join(cells) + f" | {s_is:+.0f} |")
        pm.append("")
    (out / f"pairs_{a.tag}.md").write_text("\n".join(pm) + "\n", encoding="utf-8")
    print(f"таблицы {a.tag}: узлов {len(ids)}, без результата {len(miss)}; B: "
          f"{sum(1 for x in ids if res.get(x, {}).get('cls') == 'B')}, A: {sum(1 for x in ids if res.get(x, {}).get('cls') == 'A')}")


if __name__ == "__main__":
    main()
