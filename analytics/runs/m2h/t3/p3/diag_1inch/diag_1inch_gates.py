#!/usr/bin/env python3
"""
Диагностика ML-гейтов входа 1INCH (MACross-2h, эшелон 3, фаза p3) — 14.10.2026.

Только ЧТЕНИЕ готовых zip бэктестов и OHLCV-feather; бэктесты не запускаются.
Шаги: (1) по годам IS для каждого гейта — вето/(оставлены+вето) против номинала cN и «отбор %» года;
(2) концентрация денег — топ-5 сделок контроля и кем они оставлены; (3) ранговое плацебо;
(4) плацебо в R (профит / риск входа = sl_mult × ATR бара сигнала);
(5) оставленные против отвергнутых: лонг/шорт, доля stop_loss, средний профит, NATR, длительность.
Запуск (хост VPS-2): nice -n 10 /root/analytics_venv/bin/python <этот файл> [--pairs 1INCH,BNB]
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import statistics as st
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZDIR = Path("/root/freqtrade-ai/backtest_results/m2h/m2h")
DATA = Path("/root/freqtrade-ai/data/binance/futures")
CFGD = Path("/root/freqtrade-ai/configs/pairs/m2h")
IS = (2022, 2023, 2024, 2025)
DRAWS = 2000


def trades(cfg: str, y: int) -> list:
    """Сделки прогона cfg_год.zip. Нет файла — возвращает None."""
    z = ZDIR / f"{cfg}_{y}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    out = []
    for s in d["strategy"].values():
        for t in s["trades"]:
            out.append(dict(o=int(t["open_timestamp"]), c=int(t["close_timestamp"]),
                            s=bool(t["is_short"]), p=float(t["profit_abs"]),
                            pr=float(t["profit_ratio"]), lev=float(t["leverage"]),
                            rate=float(t["open_rate"]), dur=int(t["trade_duration"]),
                            x=t.get("exit_reason", "")))
    return out


def atr_map(pair: str) -> dict:
    """ATR(14) = rolling mean True Range по 2h-свечам; ключ — timestamp бара в мс."""
    df = pd.read_feather(DATA / f"{pair}_USDT_USDT-2h-futures.feather")
    h, lo, c = df["high"], df["low"], df["close"]
    tr = pd.concat([h - lo, (h - c.shift(1)).abs(), (lo - c.shift(1)).abs()], axis=1).max(axis=1)
    a = tr.rolling(14).mean()
    ts = df["date"].astype("datetime64[ms, UTC]").astype("int64").to_numpy()   # dtype уже в мс
    return dict(zip(ts.tolist(), a.to_numpy().tolist()))


def enrich(rows: list, amap: dict, sl_mult: float) -> None:
    """Дописывает к сделке NATR бара сигнала и исход в R (профит / риск входа)."""
    for t in rows:
        a = amap.get(t["o"] - 2 * 3600 * 1000)
        if a is None or not np.isfinite(a) or a <= 0:
            t["natr"] = float("nan")
            t["R"] = float("nan")
            continue
        t["natr"] = a / t["rate"]
        t["R"] = (t["pr"] / t["lev"]) / (sl_mult * a / t["rate"])


def classify(C: list, G: list) -> tuple:
    """Оставлены / отвергнуты / слот / новые — правила _m2h_t3_gate_decomp.py."""
    gk = dict(((t["o"], t["s"]), t) for t in G)
    ck = set((t["o"], t["s"]) for t in C)
    kept, veto, slot = [], [], []
    for t in C:
        if (t["o"], t["s"]) in gk:
            kept.append(t)
        elif any(u["o"] < t["o"] < u["c"] for u in G):
            slot.append(t)
        else:
            veto.append(t)
    return kept, veto, slot, [t for t in G if (t["o"], t["s"]) not in ck]


def pct_below(draws: list, fact: float) -> float:
    """Доля розыгрышей ниже факта, %."""
    return 100.0 * sum(1 for v in draws if v < fact) / len(draws)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", default="1INCH,BNB,ATOM,XLM")
    ap.add_argument("--controls",
                    default="/root/freqtrade-ai/analytics/runs/m2h/t3/p3/controls_t3p3.csv")
    a = ap.parse_args()
    want = set(a.pairs.split(","))
    pairs = dict()
    for r in csv.DictReader(open(a.controls)):
        if r["pair"] in want:
            pairs.setdefault(r["pair"], []).append(r)

    for pair, rs in pairs.items():
        ctrl = rs[0]["control"]
        sl_mult = float(json.load(open(CFGD / (rs[0]["cfg"] + ".json")))["macross"]["sl_mult"])
        amap = atr_map(pair)
        print(f"\n########## {pair}   контроль {ctrl}   sl_mult {sl_mult}")
        C = dict()
        for y in IS:
            C[y] = trades(ctrl, y)
            enrich(C[y], amap, sl_mult)

        print("\n| год | сделок | Σ USDT | топ-5 Σ (доля) | Σ R | медиана NATR % | медиана длит. ч | stop_loss |")
        print("|---|---|---|---|---|---|---|---|")
        for y in IS:
            c = C[y]
            srt = sorted((t["p"] for t in c), reverse=True)
            s = sum(t["p"] for t in c)
            t5 = sum(srt[:5])
            nat = [t["natr"] for t in c if np.isfinite(t["natr"])]
            print(f"| {y} | {len(c)} | {s:+.0f} | {t5:+.0f} ({100 * t5 / s if s else 0:.0f}%) | "
                  f"{sum(t['R'] for t in c if np.isfinite(t['R'])):+.1f} | "
                  f"{100 * st.median(nat):.2f} | {st.median([t['dur'] for t in c]) / 60:.0f} | "
                  f"{sum(t['x'] == 'stop_loss' for t in c) / len(c):.2f} |")

        allc = []
        for y in IS:
            for t in C[y]:
                allc.append((y, t))
        top = sorted(allc, key=lambda e: -e[1]["p"])[:5]
        keep_flags = dict(((y, t["o"], t["s"]), []) for y, t in top)

        per_gate = []
        for r in rs:
            cfg = r["cfg"]
            j = json.load(open(CFGD / (cfg + ".json")))
            gate = j["macross"]["gate"]
            q = float(j["macross"]["pred_quantile"])
            nominal = q if gate == "score" else 1.0 - q
            per_year, keep_all, veto_all = [], [], []
            ok = True
            for y in IS:
                G = trades(cfg, y)
                if G is None or C[y] is None:
                    ok = False
                    break
                enrich(G, amap, sl_mult)
                kept, veto, slot, new = classify(C[y], G)
                for key in keep_flags:
                    if key[0] == y and any((t["o"], t["s"]) == (key[1], key[2]) for t in kept):
                        keep_flags[key].append(cfg)
                pool = kept + veto
                rng = random.Random(42)
                pr = [t["p"] for t in pool]
                rr = [t["R"] if np.isfinite(t["R"]) else 0.0 for t in pool]
                rk = pd.Series(pr).rank(pct=True).tolist()
                idx = list(range(len(pool)))
                dr_m, dr_r, dr_k = [], [], []
                for _ in range(DRAWS):
                    sm = rng.sample(idx, len(kept))
                    dr_m.append(sum(pr[i] for i in sm))
                    dr_r.append(sum(rr[i] for i in sm))
                    dr_k.append(sum(rk[i] for i in sm))
                kset = set((t["o"], t["s"]) for t in kept)
                f_m = sum(t["p"] for t in kept)
                f_r = sum(t["R"] for t in kept if np.isfinite(t["R"]))
                f_k = sum(rk[i] for i, t in enumerate(pool) if (t["o"], t["s"]) in kset)
                per_year.append(dict(y=y, kept=len(kept), veto=len(veto), slot=len(slot),
                                     new=len(new), share=len(veto) / max(1, len(kept) + len(veto)),
                                     sel=pct_below(dr_m, f_m), selR=pct_below(dr_r, f_r),
                                     selK=pct_below(dr_k, f_k)))
                keep_all += kept
                veto_all += veto
            if not ok:
                print(f"нет zip: {cfg}")
                continue
            per_gate.append(dict(cfg=cfg, gate=gate, nominal=nominal, years=per_year,
                                 kept=keep_all, veto=veto_all))

        head = " | ".join(f"{y}: вето% · отбор%" for y in IS)
        print(f"\n| гейт | номинал % | {head} | отбор% IS деньги | R | ранг |")
        print("|---|---|" + "---|" * (len(IS) + 3))
        for g in per_gate:
            cells = " | ".join(f"{100 * p['share']:.0f} · {p['sel']:.0f}" for p in g["years"])
            print(f"| {g['cfg']} | {100 * g['nominal']:.0f} | {cells} | "
                  f"{st.median([p['sel'] for p in g['years']]):.0f} | "
                  f"{st.median([p['selR'] for p in g['years']]):.0f} | "
                  f"{st.median([p['selK'] for p in g['years']]):.0f} |")

        print("\n| гейт | ост. n · Σ · ср | отв. n · Σ · ср | ср.R ост/отв | NATR% ост/отв | шорт% ост/отв | stop% ост/отв | длит.ч ост/отв |")
        print("|---|---|---|---|---|---|---|---|")
        for g in per_gate:
            k, v = g["kept"], g["veto"]

            def mean_of(xs: list, key: str) -> float:
                vals = [t[key] for t in xs if np.isfinite(t[key])]
                return st.mean(vals) if vals else float("nan")

            print(f"| {g['cfg']} | {len(k)} · {sum(t['p'] for t in k):+.0f} · "
                  f"{sum(t['p'] for t in k) / max(1, len(k)):+.2f} | "
                  f"{len(v)} · {sum(t['p'] for t in v):+.0f} · "
                  f"{sum(t['p'] for t in v) / max(1, len(v)):+.2f} | "
                  f"{mean_of(k, 'R'):+.2f}/{mean_of(v, 'R'):+.2f} | "
                  f"{100 * mean_of(k, 'natr'):.2f}/{100 * mean_of(v, 'natr'):.2f} | "
                  f"{100 * sum(t['s'] for t in k) / max(1, len(k)):.0f}/"
                  f"{100 * sum(t['s'] for t in v) / max(1, len(v)):.0f} | "
                  f"{100 * sum(t['x'] == 'stop_loss' for t in k) / max(1, len(k)):.0f}/"
                  f"{100 * sum(t['x'] == 'stop_loss' for t in v) / max(1, len(v)):.0f} | "
                  f"{mean_of(k, 'dur') / 60:.0f}/{mean_of(v, 'dur') / 60:.0f} |")

        print("\n| топ-5 сделок IS | напр | USDT | R | NATR% | длит.ч | выход | оставлена гейтами |")
        print("|---|---|---|---|---|---|---|---|")
        for key in sorted(keep_flags, key=lambda e: e[1]):
            y, o, s = key
            t = [t for t in C[y] if (t["o"], t["s"]) == (o, s)][0]
            dt = pd.Timestamp(o, unit="ms")
            print(f"| {dt:%Y-%m-%d %H:%M} | {'short' if s else 'long'} | {t['p']:+.0f} | "
                  f"{t['R']:+.2f} | {100 * t['natr']:.2f} | {t['dur'] / 60:.0f} | {t['x']} | "
                  f"{len(keep_flags[key])}/{len(per_gate)} |")

        cc = [t for y in IS for t in C[y] if np.isfinite(t["natr"])]
        nq = pd.qcut(pd.Series([t["natr"] for t in cc]), 4, labels=False, duplicates="drop").tolist()
        print("\n| квартиль NATR контроля | n | Σ USDT | ср USDT | ср R | ср NATR% | stop% |")
        print("|---|---|---|---|---|---|---|")
        for qi in sorted(set(nq)):
            sub = [t for t, g in zip(cc, nq) if g == qi]
            print(f"| Q{qi + 1} | {len(sub)} | {sum(t['p'] for t in sub):+.0f} | "
                  f"{sum(t['p'] for t in sub) / len(sub):+.2f} | "
                  f"{st.mean([t['R'] for t in sub]):+.2f} | "
                  f"{100 * st.mean([t['natr'] for t in sub]):.2f} | "
                  f"{100 * sum(t['x'] == 'stop_loss' for t in sub) / len(sub):.0f} |")


if __name__ == "__main__":
    main()
