"""
Grid 1h / 4h, часть 2, блок L, L2 (бриф `agent/factory/briefs/Grid_1h4h_P2_2026-10.md` §2.2): множитель стейка по состоянию уровня сигнального бара (ось A m10L) —
post hoc по сделкам цепочек стенда (множитель масштабирует нотионал всех ног → P&L, комиссии, фандинг и ноги линейно; = `size level` стенда).

Сделки и состояния — `out/<p_2>/lv_<опора>.feather` (gp_levels_study: d_e20 / d_e50 / d_both, ноги legs_h). Варианты: «прокол,у уровня,недоход,далеко» —
M1 1.5,1.25,0.5,1 · M3 1.5,1,0.25,1 · «далеко» × 0.5 / × 0.75 (компенсация пика маржи); уровень e50 | both; граница «у уровня» 0.25 ATR.
Метрики (IS 2022–2025): PF по годам, USDT/год, DD закрытых (дневной), DD эквити (часовой, ноги по закрытию 1h, как gp_concur), пик маржи, K2 / K2′, доход на них; 2026 Σ;
подмножества 10 / 26 (K2′). Плацебо (200): множители переставлены между сделками опоры (все сделки цепочки) — p95 и перцентиль дохода на K2′ и Σ / DD; PF по годам выше p95 — информация.
    python analytics/runs/grid_range/gp_size.py --lv p_2 --opora F1а F1аП F4в --out p_4 --draws 200
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range.gp_concur import H_IS1, H_NS, LEV, NH, T0, TE, YS, closes, dd_level, fnum  # noqa: E402
from analytics.signals import grid_levels_tf as glt  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26: List[str] = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL "
                  "ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
YEARS = [2022, 2023, 2024, 2025]
MULTS: Dict[str, Tuple[float, ...]] = {"M1": (1.5, 1.25, 0.5, 1.0), "M3": (1.5, 1.0, 0.25, 1.0), "D50": (1.0, 1.0, 1.0, 0.5), "D75": (1.0, 1.0, 1.0, 0.75)}
DAY0 = T0.floor("D")
N_DAYS = int((pd.Timestamp("2026-01-01", tz="UTC") - DAY0).days)


class Book:
    """Плоские массивы сделок для быстрого пересчёта метрик при любом векторе множителей."""

    def __init__(self, t: pd.DataFrame) -> None:
        self.t = t.reset_index(drop=True)
        n = len(self.t)
        self.pnl = self.t["pnl"].values.astype(float)
        self.year = self.t["year"].values.astype(int)
        op = pd.to_datetime(self.t["open"], utc=True)
        cl = op + pd.to_timedelta(self.t["dur_h"].astype(float), unit="h")
        self.a = ((op - T0).dt.total_seconds() // 3600).astype(int).values
        self.b = np.clip(((cl - T0).dt.total_seconds() // 3600).astype(int).values, 0, NH - 1)
        self.day = ((cl.dt.floor("D") - DAY0).dt.days).values.astype(int)
        hi, hv, ho, et, ev, eo = [], [], [], [], [], []
        for k in range(n):
            lh = self.t["legs_h"].iat[k]
            if not isinstance(lh, str) or not lh:
                continue
            pair, a0, sd = self.t["pair"].iat[k], int(self.a[k]), int(self.t["side"].iat[k])
            o1, c1 = closes(pair)
            t0 = int(op.iat[k].value)
            for leg in lh.split(";"):
                x, y, s = leg.split(":")
                s = float(s)
                et += [t0 + int(x) * H_NS, t0 + int(y) * H_NS]
                ev += [s, -s]
                eo += [k, k]
                s0, s1 = a0 + int(x), min(a0 + int(y), NH)
                if s1 <= s0 or s0 >= NH:
                    continue
                px = o1[s0]
                if not np.isfinite(px) or px <= 0:
                    continue
                amt = s * LEV / px
                hh = np.arange(s0, s1)
                hi.append(hh)
                hv.append(np.nan_to_num(amt * (c1[s0:s1] - px) * sd))
                ho.append(np.full(len(hh), k))
        self.hi = np.concatenate(hi) if hi else np.zeros(0, dtype=int)
        self.hv = np.concatenate(hv) if hv else np.zeros(0)
        self.ho = np.concatenate(ho) if ho else np.zeros(0, dtype=int)
        et, ev, eo = np.asarray(et, dtype=np.int64), np.asarray(ev), np.asarray(eo, dtype=int)
        order = np.lexsort((np.sign(ev), et))                       # в один момент сначала закрытия (−), потом открытия (+), как gt_report.margin_peak
        self.et, self.ev, self.eo = et[order], ev[order], eo[order]
        self.esel = (self.et >= T0.value) & (self.et < pd.Timestamp("2026-01-01", tz="UTC").value)

    def metrics(self, m: np.ndarray, sel: np.ndarray | None = None) -> Dict:
        """Метрики при множителях m (по сделке); sel — маска сделок подмножества."""
        if sel is None:
            sel = np.ones(len(self.pnl), dtype=bool)
        mm = np.where(sel, m, 0.0)
        p = self.pnl * mm
        isy = np.isin(self.year, YEARS) & sel
        r: Dict = {}
        for y in YEARS:
            x = p[(self.year == y) & sel]
            g, l_ = x[x > 0].sum(), -x[x < 0].sum()
            r[f"PF{y}"] = g / l_ if l_ > 0 else float("inf")
        pfs = [r[f"PF{y}"] for y in YEARS]
        r["PFmin"] = float(min(pfs))
        r["usd_y"] = float(p[isy].sum()) / 4
        dd = np.bincount(np.clip(self.day[isy], 0, N_DAYS - 1), weights=p[isy], minlength=N_DAYS)
        c = np.cumsum(dd)
        r["DD"] = float((np.maximum.accumulate(np.maximum(c, 0)) - c).max())
        realized = np.bincount(self.b, weights=p, minlength=NH)
        unreal = np.bincount(self.hi, weights=self.hv * mm[self.ho], minlength=NH) if len(self.hi) else np.zeros(NH)
        eq = np.cumsum(realized) + unreal[:NH]
        r["DDe"] = dd_level(eq[:H_IS1])
        mg = np.cumsum(self.ev * mm[self.eo])
        r["mrg"] = float(mg[self.esel].max()) if self.esel.any() else 0.0
        r["K2"] = r["mrg"] + 2 * r["DD"]
        r["K2e"] = r["mrg"] + 2 * r["DDe"]
        r["ret_K2"] = 100 * r["usd_y"] / r["K2"] if r["K2"] > 0 else float("nan")
        r["ret_K2e"] = 100 * r["usd_y"] / r["K2e"] if r["K2e"] > 0 else float("nan")
        r["S_DD"] = 4 * r["usd_y"] / r["DD"] if r["DD"] > 0 else float("inf")
        r["S2026"] = float(p[(self.year == 2026) & sel].sum())
        return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lv", required=True)
    ap.add_argument("--opora", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--draws", type=int, default=200)
    ap.add_argument("--kinds", nargs="+", default=["e50", "both"])
    a = ap.parse_args()
    od = os.path.join(BASE, "out", a.out)
    os.makedirs(od, exist_ok=True)
    rng = np.random.default_rng(42)
    rows = []
    for op in a.opora:
        t = pd.read_feather(os.path.join(BASE, "out", a.lv, f"lv_{op}.feather"))
        t["open"] = pd.to_datetime(t["open"], utc=True)
        t = t[(t["open"] >= T0) & (t["open"] < TE)].reset_index(drop=True)
        B = Book(t)
        s10, s26 = t["pair"].isin(P10).values, t["pair"].isin(P26).values
        one = np.ones(len(t))
        base = B.metrics(one)
        b10, b26 = B.metrics(one, s10), B.metrics(one, s26)
        rows.append({"опора": op, "вариант": "опора", "уровень": "—", **base, "K2e10": b10["ret_K2e"], "K2e26": b26["ret_K2e"]})
        print(f"{op}: сделок {len(t)}, опора +{base['usd_y']:.0f}/год, K2′ {base['ret_K2e']:.1f} %")
        for kind in a.kinds:
            st = glt.states_vec(t[f"d_{kind}"].values, 0.25)
            for vn, mv in MULTS.items():
                m = np.asarray(mv)[st]
                r = B.metrics(m)
                r10, r26 = B.metrics(m, s10), B.metrics(m, s26)
                pk2, psd, ppf = [], [], {y: [] for y in YEARS}
                for _ in range(a.draws):
                    mp = rng.permutation(m)
                    q = B.metrics(mp)
                    pk2.append(q["ret_K2e"])
                    psd.append(q["S_DD"])
                    for y in YEARS:
                        ppf[y].append(q[f"PF{y}"])
                pk2, psd = np.asarray(pk2), np.asarray(psd)
                rows.append({"опора": op, "вариант": vn, "уровень": kind, **r, "K2e10": r10["ret_K2e"], "K2e26": r26["ret_K2e"],
                             "pl_K2e_p95": float(np.percentile(pk2, 95)), "pl_K2e_pct": float(100 * (pk2 < r["ret_K2e"]).mean()),
                             "pl_SDD_p95": float(np.percentile(psd, 95)), "pl_SDD_pct": float(100 * (psd < r["S_DD"]).mean()),
                             "pl_years": int(sum(r[f"PF{y}"] > np.percentile(ppf[y], 95) for y in YEARS)),
                             "share_pierce": float((st == 0).mean())})
                print(f"  {kind} {vn}: K2′ {r['ret_K2e']:.1f} % (плацебо p95 {np.percentile(pk2, 95):.1f})")
    R = pd.DataFrame(rows)
    R.to_csv(os.path.join(od, "size_L2.csv"), index=False)
    L = ["# Блок L, L2 — множитель стейка по состоянию уровня (post hoc = size level стенда)", "",
         "Множители «прокол,у уровня,недоход,далеко»: M1 1.5,1.25,0.5,1 · M3 1.5,1,0.25,1 · D50 1,1,1,0.5 · D75 1,1,1,0.75. Плацебо — 200 перестановок множителей между сделками опоры. "
         "K2′ = пик маржи + 2 × DD эквити.", "",
         "| опора | вариант | уровень | PF 22 / 23 / 24 / 25 | мин | USDT/год | DD | DD экв. | пик маржи | на K2 | **на K2′** | плацебо K2′ p95 (перц.) | Σ/DD (перц.) | лет PF > p95 | K2′ 10 / 26 | 2026 Σ |",
         "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---|---:|"]
    for _, r in R.iterrows():
        pl = (f"{r['pl_K2e_p95']:.1f} % ({r['pl_K2e_pct']:.0f})" if "pl_K2e_p95" in r and np.isfinite(r.get("pl_K2e_p95", np.nan)) else "—")
        sdd = (f"{r['S_DD']:.1f} ({r['pl_SDD_pct']:.0f})" if np.isfinite(r.get("pl_SDD_pct", np.nan)) else f"{r['S_DD']:.1f}")
        py = int(r["pl_years"]) if np.isfinite(r.get("pl_years", np.nan)) else "—"
        L.append(f"| {r['опора']} | {r['вариант']} | {r['уровень']} | {fnum(r['PF2022'])} / {fnum(r['PF2023'])} / {fnum(r['PF2024'])} / {fnum(r['PF2025'])} | {fnum(r['PFmin'])} | "
                 f"{r['usd_y']:+.0f} | {r['DD']:.0f} | {r['DDe']:.0f} | {r['mrg']:.0f} | {r['ret_K2']:.1f} % | {r['ret_K2e']:.1f} % | {pl} | {sdd} | {py} | "
                 f"{r['K2e10']:.1f} / {r['K2e26']:.1f} % | {r['S2026']:+.0f} |")
    with open(os.path.join(od, "size_L2.md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {od}/size_L2.md")


if __name__ == "__main__":
    main()
