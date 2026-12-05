"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, бриф §2.1 В3): 2026 (входы 01.01–13.10) по узлу — таблица «пара × месяц» (Σ по месяцу выхода),
вклад 10 пар части 0 и 26 новых по месяцам; дни стоп-кластеров (день выхода, ≥ 3 разных пар закрыты стопом) — Σ сделок, закрытых в эти дни,
и Σ без них; то же по IS 2022–2025 (прогон IS того же узла) для сравнения частоты и веса кластеров.
    python analytics/runs/grid_range/gh_2026.py --specs "F1а=h_1y1:0:h_0r1:0" "F4б=h_1y4:1:h_0r4:1" --out out/h_1/y2026
  spec = метка=<тег 2026>:<узел>:<тег IS>:<узел IS>.
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
END_2026 = pd.Timestamp("2026-10-14", tz="UTC")
MON = ["янв", "фев", "мар", "апр", "май", "июн", "июл", "авг", "сен", "окт"]


def load(tag: str, node: int) -> pd.DataFrame:
    t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    t = t[t["node"] == node].copy()
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    t["day"] = t["close"].dt.floor("D")
    return t


def clusters(t: pd.DataFrame) -> pd.DataFrame:
    """Дни выхода, в которые стопом закрыты ≥ 3 разных пар: число пар, Σ всех сделок, закрытых в этот день."""
    st = t[t["reason"] == "stop"]
    g = st.groupby("day")["pair"].nunique()
    days = g[g >= 3]
    rows = []
    for d, n in days.items():
        td = t[t["day"] == d]
        rows.append({"day": d, "pairs_stop": int(n), "sum_day": float(td["pnl"].sum()), "n_day": int(len(td)),
                     "pairs": " ".join(sorted(st[st["day"] == d]["pair"].unique()))})
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    L: List[str] = ["# 2026 по парам и месяцам; стоп-кластеры (Grid 1h / 4h, часть 1)", "",
                    "2026 — прогон `--years 2026`, входы 01.01–13.10.2026, Σ по месяцу выхода; стенд slip 0.02 %, стейк 100 × 3. "
                    "Стоп-кластер — день выхода, в который стопом закрыты ≥ 3 разных пар (36 пар).", ""]
    for spec in a.specs:
        lab, rest = spec.split("=", 1)
        t26tag, k26, istag, kis = rest.split(":")
        t = load(t26tag, int(k26))
        t = t[(t["year"] == 2026) & (t["open"] < END_2026)]
        t["m"] = t["close"].dt.month
        piv = t.pivot_table(index="pair", columns="m", values="pnl", aggfunc="sum", fill_value=0.0)
        months = [m for m in range(1, 11)]
        piv = piv.reindex(columns=months, fill_value=0.0)
        piv["Σ"] = piv.sum(axis=1)
        piv = piv.sort_values("Σ")
        L += [f"## {lab} — 2026: Σ {t['pnl'].sum():+.0f}, N {len(t)}, стопов {int((t['reason'] == 'stop').sum())}", "",
              "| пара | под. | " + " | ".join(MON) + " | Σ |", "|---|---|" + "---:|" * 11]
        for p, r in piv.iterrows():
            L.append(f"| {p} | {'10' if p in P10 else '26'} | " + " | ".join(f"{r[m]:+.0f}" if r[m] != 0 else "·" for m in months) + f" | {r['Σ']:+.0f} |")
        for sname, sel in (("10", t["pair"].isin(P10)), ("26", ~t["pair"].isin(P10)), ("36", t["pair"].notna())):
            ts = t[sel]
            bym = ts.groupby("m")["pnl"].sum().reindex(months, fill_value=0.0)
            L.append(f"| **Σ {sname}** | | " + " | ".join(f"{v:+.0f}" for v in bym.values) + f" | **{ts['pnl'].sum():+.0f}** |")
        # стоп-кластеры 2026 и IS
        c26 = clusters(t)
        tis = load(istag, int(kis))
        tis = tis[tis["year"].isin([2022, 2023, 2024, 2025])]
        cis = clusters(tis)
        s_cl = float(c26["sum_day"].sum()) if len(c26) else 0.0
        L += ["", f"**Стоп-кластеры 2026:** дней {len(c26)}; Σ сделок, закрытых в эти дни, {s_cl:+.0f} из {t['pnl'].sum():+.0f}; "
                  f"Σ без этих дней {t['pnl'].sum() - s_cl:+.0f}.", ""]
        if len(c26):
            L += ["| день | пар со стопом | сделок в день | Σ дня | пары |", "|---|---:|---:|---:|---|"]
            for _, r in c26.iterrows():
                L.append(f"| {r['day']:%Y-%m-%d} | {r['pairs_stop']} | {r['n_day']} | {r['sum_day']:+.0f} | {r['pairs']} |")
        L += ["", "**Стоп-кластеры IS 2022–2025 (тот же узел):**", "", "| год | дней-кластеров | Σ в эти дни | Σ года | Σ года без них |", "|---|---:|---:|---:|---:|"]
        for y in (2022, 2023, 2024, 2025):
            ty = tis[tis["year"] == y]
            cy = cis[cis["day"].dt.year == y] if len(cis) else cis
            sy = float(cy["sum_day"].sum()) if len(cy) else 0.0
            L.append(f"| {y} | {len(cy)} | {sy:+.0f} | {ty['pnl'].sum():+.0f} | {ty['pnl'].sum() - sy:+.0f} |")
        L.append("")
        piv.to_csv(out + f"_{lab}_pair_month.csv")
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print(f"→ {out}.md")


if __name__ == "__main__":
    main()
