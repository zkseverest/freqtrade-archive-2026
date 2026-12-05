#!/usr/bin/env python3
"""
ICI — компактная сводка контролей (controls_<tag>.json) и джиттера старта (nodes_<tag>.json против опорного свипа).
Только json / стандартная библиотека — можно запускать на хосте ВПС2 без контейнера.

    python3 analytics/runs/ici/ici_creport.py controls --out runs/ici/stand --tag c2
    python3 analytics/runs/ici/ici_creport.py jitter --out runs/ici/stand --base it1 --tags it2j1,it2j2
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Dict, List

YEARS = ["2022", "2023", "2024", "2025", "2026", "IS"]


def _f(x: float, d: int = 2) -> str:
    return "—" if x is None or (isinstance(x, float) and not math.isfinite(x)) else f"{x:+.{d}f}"


def controls(out: Path, tag: str) -> str:
    """Таблица: узел × год — N, средний PnL сделки, p50 / p95 плацебо режима / триггера / случайного входа, отметка ▲ (> p95)."""
    res: Dict = json.loads((out / f"controls_{tag}.json").read_text(encoding="utf-8"))
    md: List[str] = [f"# ICI контроли `{tag}` — средний PnL сделки, USDT (стейк 100 × 3); ячейка плацебо = p50 / p95, ▲ — узел выше p95\n"]
    for nid, r in res.items():
        md.append(f"## `{nid}`  (доля 10 лучших дней в Σ IS: {_f(r.get('top10_days_share', float('nan')))})\n")
        md.append("| год | N | средний PnL | плацебо режима | плацебо триггера | случайный вход |")
        md.append("|---|---|---|---|---|---|")
        for y in YEARS:
            c = r.get(y)
            if not c:
                continue
            cells = []
            for k in ("reg", "trg", "rnd"):
                if k in c:
                    cells.append(f"{_f(c[k]['p50'])} / {_f(c[k]['p95'])}{' ▲' if c[k]['gt95'] else ''}")
                else:
                    cells.append("—")
            md.append(f"| {y} | {c['n']} | {_f(c['mean'])} | " + " | ".join(cells) + " |")
        is_years = ["2022", "2023", "2024", "2025"]
        for k, lab in (("reg", "режима"), ("trg", "триггера"), ("rnd", "случайного входа")):
            yrs = sum(1 for y in is_years if r.get(y, {}).get(k, {}).get("gt95"))
            pool = r.get("IS", {}).get(k, {}).get("gt95")
            if any(k in r.get(y, {}) for y in is_years):
                md.append(f"\n- выше p95 плацебо {lab}: {yrs} из 4 лет IS; по IS — {'да' if pool else 'нет'}")
        md.append("")
    return "\n".join(md)


def jitter(out: Path, base: str, tags: List[str]) -> str:
    """PF / N по годам узлов при джиттере старта данных против опорного свипа."""
    b = json.loads((out / f"nodes_{base}.json").read_text(encoding="utf-8"))
    js = {t: json.loads((out / f"nodes_{t}.json").read_text(encoding="utf-8")) for t in tags}
    md = [f"# ICI джиттер старта данных: `{base}` против {', '.join(tags)} (PF · N по годам; Σ IS)\n",
          "| узел | прогон | 2022 | 2023 | 2024 | 2025 | 2026 | Σ IS | класс |", "|---|---|---|---|---|---|---|---|---|"]
    for nid in js[tags[0]]:
        for lab, src in [(base, b)] + [(t, js[t]) for t in tags]:
            m = src.get(nid)
            if not m or m.get("cls") == "empty":
                continue
            Y = m["years"]
            cells = [f"{Y[y]['pf']:.2f} · {Y[y]['n']}" for y in ["2022", "2023", "2024", "2025", "2026"]]
            md.append(f"| `{nid}` | {lab} | " + " | ".join(cells) + f" | {m['is_sum']:+.0f} | {m['cls']} |")
    return "\n".join(md)


def main() -> None:
    cmd = sys.argv[1]
    kv = dict(zip(sys.argv[2::2], sys.argv[3::2]))
    out = Path(kv["--out"])
    if cmd == "controls":
        txt = controls(out, kv["--tag"])
        (out / f"creport_{kv['--tag']}.md").write_text(txt, encoding="utf-8")
    else:
        txt = jitter(out, kv["--base"], kv["--tags"].split(","))
        (out / f"jitter_{kv['--tags'].replace(',', '_')}.md").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
