"""
Grid-Range M, итерация 7 (решение пользователя 14.10): экстремум порядков 3 / 9 против 6 / 12 — одна таблица «порядок × носитель × гейт».

Источники: `out/m1_E7_<носитель>/digest.csv` (сид 42: none, base_dp, seek:ext_O:q, seek:ref_ext_O:q, seek:nref_ext_O:q; O 3 / 6 / 9 / 12, q 0.3 / 0.4 / 0.5);
правило ранга той же доли — `out/m1_A1_<носитель>/digest.csv` (veto:ref_volrank:q); регрессия — строки ext_6 / ext_12 / ref_ext_6 против блока А (`m1_A1`);
плацебо — `out/m1_E7_P/placebo_ml.csv` + `nodes_m1_E7_P_tags.json`; сиды — `out/m1_E7_S44`, `out/m1_E7_S46` (digest.csv).
Правила (бриф §6): гейт M; «против носителя»; правило вместо модели — модель выше правила (ref_ext_O лучшего знака и ref_volrank) по Σ IS и мин. PF;
плацебо — > p95 в ≥ 3 годах из 4 и по IS; плато — соседи по q (и по O) проходят гейт M; сиды — гейт M по медиане PF сидов 42 / 44 / 46.

    bash runs/run_py.sh analytics/runs/grid_range/gl_E7_table.py
Выход: out/m1_E7_table.md
"""
from __future__ import annotations

import json
import os
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

OUT_DIR = os.environ.get("GL_OUT", "/home/dev/trade/analytics/runs/grid_range/out")      # GL_OUT / GL_TAGS — проверка на копиях выжимок
TAGS_DIR = os.environ.get("GL_TAGS", "/home/dev/trade/analytics/runs/grid_range")
CARS = ["g", "k1", "k3", "k6", "gw", "gn"]
ORDERS = [3, 6, 9, 12]
QS = [0.3, 0.4, 0.5]
YRS = [2022, 2023, 2024, 2025]
NAME = {"g": "G", "k1": "К1", "k3": "К3", "k6": "К6", "gw": "GW", "gn": "GN"}


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def load(tag: str) -> pd.DataFrame:
    p = os.path.join(OUT_DIR, tag, "digest.csv")
    return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()


def tf(x) -> bool:
    return str(x) == "True"


def row_of(d: pd.DataFrame, ml: str) -> Optional[pd.Series]:
    s = d[d["ml"] == ml]
    return s.iloc[0] if len(s) else None


def pf_years(r: pd.Series) -> str:
    return " / ".join(f"{r[f'PF{y}']:.2f}" for y in YRS)


def placebo_map() -> Dict[str, str]:
    """«носитель|ml» → «✓ 4/4» / «✗ 2/4» (перцентиль Σ > 0.95 по годам; IS обязателен); p50 ниже — пометка дефекта."""
    p = os.path.join(OUT_DIR, "m1_E7_P", "placebo_ml.csv")
    tg = os.path.join(TAGS_DIR, "nodes_m1_E7_P_tags.json")
    if not (os.path.exists(p) and os.path.exists(tg)):
        return {}
    pl = pd.read_csv(p)
    tags = json.load(open(tg))
    out = {}
    for k in sorted(pl["node"].unique()):
        q = pl[pl["node"] == k]
        per = {str(r["period"]): float(r["sum_rank"]) for _, r in q.iterrows()}
        yrs_ok = sum(1 for y in YRS if per.get(str(y), 0.0) > 0.95)
        is_ok = per.get("IS", 0.0) > 0.95
        below = sum(1 for y in YRS if per.get(str(y), 1.0) < 0.5)
        out[tags[int(k)]] = (("✓" if yrs_ok >= 3 and is_ok else "✗") + f" {yrs_ok}/4, IS {per.get('IS', float('nan')):.3f}"
                             + (f", ниже p50 в {below} г." if below else ""))
    return out


def seeds_map(d42: Dict[str, pd.DataFrame]) -> Dict[str, str]:
    """«носитель|ml» → медиана PF сидов 42 / 44 / 46 по годам, гейт M по медиане, размах Σ IS."""
    s44, s46 = load("m1_E7_S44"), load("m1_E7_S46")
    if s44.empty or s46.empty:
        return {}
    out = {}
    for _, r in s44.iterrows():
        car, ml = r["carrier"], r["ml"]
        if ml in ("none", "base_dp") or car not in d42:
            continue
        r42 = row_of(d42[car], ml)
        r46 = s46[(s46["carrier"] == car) & (s46["ml"] == ml)]
        if r42 is None or r46.empty:
            continue
        r46 = r46.iloc[0]
        med = [float(np.median([r42[f"PF{y}"], r[f"PF{y}"], r46[f"PF{y}"]])) for y in YRS]
        ok = all(x >= 1.2 for x in med) and sum(x >= 1.5 for x in med) >= 3
        ss = [r42["S_IS"], r["S_IS"], r46["S_IS"]]
        out[f"{car}|{ml}"] = (("✓" if ok else "✗") + " " + " / ".join(f"{x:.2f}" for x in med) + f"; Σ {min(ss):+.0f}…{max(ss):+.0f}")
    return out


def main() -> None:
    out: List[str] = []
    d42 = {c: load(f"m1_E7_{c}") for c in CARS}
    d42 = {c: d for c, d in d42.items() if not d.empty}
    a1 = {c: load(f"m1_A1_{c}") for c in CARS}
    plc = placebo_map()
    sds = seeds_map(d42)

    # 0) регрессия: ext_6 / ext_12 / ref_ext_6 против блока А (те же дампы и пороги → те же сделки)
    reg = []
    for c, d in d42.items():
        a = a1.get(c, pd.DataFrame())
        if a.empty:
            continue
        for ml in [f"seek:ext_{o}:{q}" for o in (6, 12) for q in QS] + [f"seek:ref_ext_6:{q}" for q in QS] + ["none"]:
            r, b = row_of(d, ml), row_of(a, ml)
            if r is None or b is None:
                continue
            same = all(abs(float(r[k]) - float(b[k])) < 1e-6 for k in ["N_IS", "S_IS"] + [f"PF{y}" for y in YRS] + ["S2026"])
            reg.append(same)
    out.append(f"## 0. Регрессия: строки ext_6 / ext_12 / ref_ext_6 / none против блока А — совпали {sum(reg)} из {len(reg)}\n")

    # 1) главная таблица
    rows = []
    summ = []
    for c, d in d42.items():
        b = row_of(d, "none")
        rows.append({"носитель": NAME[c], "O": "—", "гейт": "база (без ML)", "PF 2022 / 23 / 24 / 25": pf_years(b), "мин": b["PFmin"],
                     "Σ IS": f"{b['S_IS']:+.0f}", "USDT/год": f"{b['usd_yr']:+.0f}", "DD": int(b["DD"]), "доля": 1.0,
                     "M": "✓" if tf(b["gateM"]) else "✗", "против носителя": "—", "правило той же доли (ref_ext лучш. знак · ранг)": "",
                     "2026": f"{b['S2026']:+.0f}", "плацебо": "", "сиды (медиана)": "", "вердикт": ""})
        av = a1.get(c, pd.DataFrame())
        for o in ORDERS:
            n_m, n_both, n_cand = 0, 0, 0
            for q in QS:
                ml = f"seek:ext_{o}:{q}"
                r = row_of(d, ml)
                if r is None:
                    continue
                rules = [x for x in (row_of(d, f"seek:ref_ext_{o}:{q}"), row_of(d, f"seek:nref_ext_{o}:{q}")) if x is not None]
                rb = max(rules, key=lambda x: (x["PFmin"], x["S_IS"])) if rules else None
                rv = row_of(av, f"veto:ref_volrank:{q}") if not av.empty else None
                ra = row_of(av, f"veto:ref_mae:{q}") if not av.empty else None      # справка: правило ATR % (лучший гейт строгих, блок А)
                beats = []
                txt = []
                for nm, x in (("ext", rb), ("ранг", rv)):
                    if x is None:
                        continue
                    beats.append(bool(r["PFmin"] > x["PFmin"] and r["S_IS"] > x["S_IS"]))
                    lab = ("n" if x["ml"].startswith("seek:nref") else "") + nm
                    txt.append(f"{lab} {x['PFmin']:.2f} · {x['S_IS']:+.0f}" + (" M" if tf(x["gateM"]) else ""))
                if ra is not None:
                    txt.append(f"(ATR % {ra['PFmin']:.2f} · {ra['S_IS']:+.0f})")
                m_ok, v_ok = tf(r["gateM"]), tf(r["vs_pass"])
                n_m += m_ok
                n_both += m_ok and v_ok
                rule_ok = all(beats) if beats else False
                key = f"{c}|{ml}"
                if not m_ok:
                    verd = "✗ гейт M"
                elif not v_ok:
                    verd = "M; ✗ против носителя"
                elif not rule_ok:
                    verd = "M + носитель; ✗ правило"
                else:
                    verd = "кандидат"
                    n_cand += 1
                    if key in plc and not plc[key].startswith("✓"):
                        verd = "✗ плацебо"
                    elif key in sds and not sds[key].startswith("✓"):
                        verd = "✗ сиды"
                    elif key in plc and key in sds:
                        verd = "проходит M / носитель / правило / плацебо / сиды"
                rows.append({"носитель": NAME[c], "O": o, "гейт": f"seek q {q}", "PF 2022 / 23 / 24 / 25": pf_years(r), "мин": r["PFmin"],
                             "Σ IS": f"{r['S_IS']:+.0f}", "USDT/год": f"{r['usd_yr']:+.0f}", "DD": int(r["DD"]), "доля": r["N_share"],
                             "M": "✓" if m_ok else "✗", "против носителя": "✓" if v_ok else f"✗ ({int(r['vs_ok'])}/4, {r['vs_worst']:+.0%})",
                             "правило той же доли (ref_ext лучш. знак · ранг)": "; ".join(txt) + (" → модель выше" if rule_ok else " → не выше"),
                             "2026": f"{r['S2026']:+.0f}", "плацебо": plc.get(key, ""), "сиды (медиана)": sds.get(key, ""), "вердикт": verd})
            summ.append({"носитель": NAME[c], "O": o, "гейт M (из 3 q)": n_m, "M + против носителя": n_both, "+ модель выше правил": n_cand})
    out.append("\n## 1. Порядок × носитель × гейт (сид 42; PF по годам IS, Σ IS 2022–2025, DD — maxDD IS, доля — сделок от базы; правило: мин. PF · Σ IS)\n")
    out.append(md(pd.DataFrame(rows)))
    # 2) плато по q и по O
    sm = pd.DataFrame(summ)
    out.append("\n## 2. Плато: число q (0.3 / 0.4 / 0.5) с гейтом M и обоими правилами по порядку и носителю\n")
    if not sm.empty:
        piv = sm.pivot_table(index="носитель", columns="O", values=["гейт M (из 3 q)", "M + против носителя", "+ модель выше правил"], aggfunc="sum")
        piv.columns = [f"{a} · O {b}" for a, b in piv.columns]
        out.append(md(piv.reset_index()))
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_E7_table.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
