"""
Сводка по таймфреймам 1h / 2h / 4h и комбо (запрос пользователя 23.10.2026, сессия-монитор trade-78): для каждого ряда сделок — по годам N, Σ, PF;
PF ср / мин; USDT/год; просадка закрытых и по эквити с открытыми ногами; пик маржи; K2 / K2′ и доход на них; 2026. Объединения — общий счёт (каждая нога со своей маржой,
плечо 3, без лимита — информация, блок 5 снят). Все функции — из `gp_concur.py` (те же определения, что в части 2 блок C).

    python analytics/runs/grid_range/gp_sum_tf.py --out p_sum --series "метка=stand:<тег>:<узел>" "метка=zip:<путь>[@от@до[+…]]" --unions "A+B+C" …
"""
import argparse
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
sys.path.insert(0, "/home/dev/trade")
import gp_concur as g  # noqa: E402


def pf(x: pd.Series) -> float:
    """Профит-фактор ряда P&L (inf при отсутствии убытков)."""
    gain, loss = x[x > 0].sum(), -x[x < 0].sum()
    return float(gain / loss) if loss > 0 else float("inf")


def row(name: str, t: pd.DataFrame) -> Dict:
    """Метрики ряда: по годам N / Σ / PF, PF ср / мин, USDT/год, DD закр. / эквити, пик маржи, K2 / K2′, 2026."""
    eq = g.equity(t)
    ti = t[t["year"].isin(g.YEARS)]
    r: Dict = {"ряд": name}
    for y in g.YEARS + [2026]:
        x = t.loc[t["year"] == y, "pnl"]
        r[f"N{y}"] = int(len(x))
        r[f"S{y}"] = float(x.sum())
        r[f"PF{y}"] = pf(x)
    pfs = [r[f"PF{y}"] for y in g.YEARS]
    r["PFmin"] = float(min(pfs))
    r["PFavg"] = float(np.mean([p for p in pfs if np.isfinite(p)]))
    r["N_y"] = len(ti) / 4
    r["usd_y"] = float(ti["pnl"].sum()) / 4
    r["DD"] = float(g.max_dd(ti["close"], ti["pnl"]))
    r["DDe"] = float(g.dd_level(eq[: g.H_IS1]))
    r["mrg_pk"] = float(g.margin_peak(t))
    r["K2"] = r["mrg_pk"] + 2 * r["DD"]
    r["K2e"] = r["mrg_pk"] + 2 * r["DDe"]
    r["ret_K2"] = 100 * r["usd_y"] / r["K2"]
    r["ret_K2e"] = 100 * r["usd_y"] / r["K2e"]
    s26 = g.YS[2026]
    r["DDe2026"] = float(g.dd_level(eq[s26], base=float(eq[s26.start - 1])))
    r["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
    r["classA"] = bool(all(p >= 1.2 for p in pfs))
    return r


def f(x: float, nd: int = 0) -> str:
    """Число в таблицу (inf → ∞)."""
    if x is None or (isinstance(x, float) and not np.isfinite(x)):
        return "∞"
    return f"{x:,.{nd}f}".replace(",", " ")


def md_table(rows: List[Dict]) -> str:
    """Таблица markdown: по годам Σ · PF · N, затем сводные колонки."""
    hdr = ("| ряд | гейт | 2022: Σ · PF · N | 2023 | 2024 | 2025 | PF ср / мин | USDT/год | N/год | DD закр. / экв. | пик маржи | K2 / K2′ | доход K2 / K2′ | 2026: Σ · PF · N · DD экв. |\n"
           "|---|---|---|---|---|---|---|---:|---:|---|---:|---|---|---|\n")
    out = [hdr]
    for r in rows:
        ys = " | ".join(f"{f(r[f'S{y}'])} · {f(r[f'PF{y}'], 2)} · {r[f'N{y}']}" for y in g.YEARS)
        gate = "M" if r["gateM"] else ("A" if r["classA"] else "✗")
        out.append(f"| {r['ряд']} | {gate} | {ys} | {f(r['PFavg'], 2)} / {f(r['PFmin'], 2)} | {f(r['usd_y'])} | {f(r['N_y'])} | {f(r['DD'])} / {f(r['DDe'])} | "
                   f"{f(r['mrg_pk'])} | {f(r['K2'])} / {f(r['K2e'])} | {f(r['ret_K2'], 1)} / **{f(r['ret_K2e'], 1)} %** | "
                   f"{f(r['S2026'])} · {f(r['PF2026'], 2)} · {r['N2026']} · {f(r['DDe2026'])} |\n")
    return "".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--series", nargs="+", required=True)
    ap.add_argument("--unions", nargs="*", default=[])
    ap.add_argument("--title", default="Сводка по ТФ")
    a = ap.parse_args()
    od = os.path.join(g.BASE, "out", a.out)
    os.makedirs(od, exist_ok=True)
    S: Dict[str, pd.DataFrame] = {}
    rows: List[Dict] = []
    for sp in a.series:
        k, t = g.load_series(sp)
        S[k] = t
        rows.append(row(k, t))
        print(f"ряд {k}: сделок {len(t)}, USDT/год {rows[-1]['usd_y']:.0f}, K2′ {rows[-1]['ret_K2e']:.1f} %", flush=True)
    urows: List[Dict] = []
    for u in a.unions:
        t = pd.concat([S[x] for x in u.split("+")], ignore_index=True).sort_values(["open", "pair"], kind="mergesort").reset_index(drop=True)
        urows.append(row(u, t))
        print(f"комбо {u}: USDT/год {urows[-1]['usd_y']:.0f}, K2′ {urows[-1]['ret_K2e']:.1f} %", flush=True)
    pd.DataFrame(rows + urows).to_csv(os.path.join(od, "summary.csv"), index=False)
    with open(os.path.join(od, "summary.md"), "w") as fh:
        fh.write(f"# {a.title}\n\n## Ряды\n\n{md_table(rows)}\n")
        if urows:
            fh.write(f"## Комбо (общий счёт, каждая нога со своей маржой, плечо 3, без лимита)\n\n{md_table(urows)}\n")
    print("готово:", os.path.join(od, "summary.md"))


if __name__ == "__main__":
    main()
