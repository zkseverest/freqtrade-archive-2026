#!/usr/bin/env python3
"""
Extrema_Swing цикл 5 — стенд выходов и слоёв на семействе Z1 (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §2–§3; журнал
`user-data-ai/strategies/Extrema_Swing_Research.md` §6). Узлы, исполнение, выходы E1–E6 (ключи `tp=`, составной `a+b`), эквити K2′ —
`z_stand` / `extrema_stand` (одна точка истины); формулы правил выхода — `extrema_core.z_exit_cond / z_exit_level`, супертренд —
`mr_core.supertrend` (#43).

Команды:
  path   e1 — факты пути сделки на опорных узлах (по сделкам, знаковое пространство, R = |вход − начальный стоп|): время до выхода
         (бары / часы) по причинам и для прибыльных / убыточных; MFE / MAE в R за жизнь сделки (бар выхода по стопу — только open);
         после тейка — максимальный ход дальше за 24 / 48 / 96 / 240 ч (в R и ATR входа), дошла ли цена до 3R / 4R / 6R раньше
         возврата к уровню тейка и раньше исходного стопа (горизонт 240 ч), выход гипотетического трейлинга 1R / 2 ATR от пика
         после тейка (горизонт 240 ч); после стопа — дошла ли цена до 1R / исходного тейка за 240 ч. → path_<tag>.parquet + .md.

Запуск (ВПС2, контейнер, --memory 2000m --cpus 2):
    python3 analytics/runs/extrema/e_stand.py path --data <dir> --out runs/extrema/z/e1 --tag e1 --nodes "<R1>;<R2>;<R3>"
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import extrema_stand as es  # noqa: E402
from analytics.runs.extrema import z_stand as zs  # noqa: E402
from analytics.runs.ici.ici_events import PAIRS36  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402

YEARS = es.YEARS
IS_YEARS = es.IS_YEARS
POST_H = (24, 48, 96, 240)                 # горизонты хода после тейка, часы (бриф v5 §3 e1 (2))
POST_R = (3.0, 4.0, 6.0)                   # уровни R после тейка 2R
HORIZON_H = 240                            # горизонт «до 3R / 4R / 6R», трейлинга после тейка и «после стопа»
TRAIL_R, TRAIL_ATR = 1.0, 2.0              # гипотетический трейлинг после тейка: 1R / 2 ATR входа от пика


# ----------------------------------------------------------------------------------------------
# path — факты пути сделки (e1)
# ----------------------------------------------------------------------------------------------
def path_stats(P: Dict, nd: Dict, c: Dict, k: np.ndarray) -> pd.DataFrame:
    """Путь принятых сделок пары (одна позиция на пару) в знаковом пространстве: R = e_s − S0 > 0; take — тейк узла (2R / 3R)."""
    A = es.signed(P, nd["sgn"])
    op, hi, lo, cl = A["op"], A["hi"], A["lo"], A["cl"]
    n = P["n"]
    hb = {h: zs.hbars(h, nd["tf"]) for h in POST_H}
    Hh = zs.hbars(HORIZON_H, nd["tf"])
    rows: List[Dict] = []
    for t, fb, why, e_s, S0, TP, ac in zip(c["t"][k], c["fbar"][k], c["why"][k], c["e_s"][k], c["S0"][k], c["TP"][k], c["atr"][k]):
        e = t + 1
        R = e_s - S0
        last = int(fb) if why in (1, 4) else int(fb) - 1                   # бар выхода по стопу / open — только open
        seg_hi = hi[e:last + 1] if last >= e else np.zeros(0)
        seg_lo = lo[e:last + 1] if last >= e else np.zeros(0)
        mfe = max(seg_hi.max() if len(seg_hi) else -np.inf, op[fb]) - e_s
        mae = min(seg_lo.min() if len(seg_lo) else np.inf, op[fb]) - e_s
        if why == 0:
            mae = min(mae, S0 - e_s)
        r: Dict = {"pair": P["pair"], "t": int(t), "year": int(P["years"][e]), "why": int(why), "bars": int(fb - e),
                   "R_atr": float(R / ac), "mfe_r": float(mfe / R), "mae_r": float(mae / R)}
        if why == 1 and np.isfinite(TP):                                   # после тейка
            kT = int(fb)
            for h, b in hb.items():
                j1 = min(n - 1, kT + b)
                r[f"post{h}_r"] = float((hi[kT:j1 + 1].max() - TP) / R)
                r[f"post{h}_atr"] = float((hi[kT:j1 + 1].max() - TP) / ac)
            j1 = min(n - 1, kT + Hh)
            back = np.flatnonzero(lo[kT + 1:j1 + 1] <= TP)
            stp = np.flatnonzero(lo[kT + 1:j1 + 1] <= S0)
            k_back = kT + 1 + back[0] if len(back) else BIGI
            k_stop = kT + 1 + stp[0] if len(stp) else BIGI
            for x in POST_R:
                hit = np.flatnonzero(hi[kT:j1 + 1] >= e_s + x * R)
                k_hit = kT + hit[0] if len(hit) else BIGI
                r[f"to{int(x)}r_before_back"] = bool(k_hit < BIGI and (k_hit < k_back))
                r[f"to{int(x)}r_before_stop"] = bool(k_hit < BIGI and (k_hit < k_stop))
            for lab, dist in (("trail1r", TRAIL_R * R), ("trail2atr", TRAIL_ATR * ac)):
                px, peak = cl[j1], hi[kT]
                for j in range(kT + 1, j1 + 1):
                    s = peak - dist
                    if lo[j] <= s:
                        px = min(op[j], s)
                        break
                    peak = max(peak, hi[j])
                r[f"{lab}_exit_r"] = float((px - e_s) / R)
        if why == 0:                                                       # после стопа
            kS = int(fb)
            j1 = min(n - 1, kS + Hh)
            seg = hi[kS + 1:j1 + 1]
            r["after_stop_to1r"] = bool(len(seg) and seg.max() >= e_s + R)
            r["after_stop_to_tp"] = bool(len(seg) and np.isfinite(TP) and seg.max() >= TP)
        rows.append(r)
    out = pd.DataFrame(rows)
    out["pnl"] = zs.cand_pnl(c, k)
    out["hours"] = out["bars"] * mc.bars_per_day("1h") / mc.bars_per_day(nd["tf"])
    return out


BIGI = 1 << 60


def _q(x: pd.Series) -> str:
    """Медиана, p25 / p75, среднее (часы)."""
    if len(x) == 0:
        return "—"
    return f"{x.median():.0f} ({x.quantile(0.25):.0f}–{x.quantile(0.75):.0f}) · {x.mean():.0f}"


def path_report(df: pd.DataFrame, nodes: List[str], names: Dict[str, str]) -> str:
    """Таблицы e1 «узел × год» (журнал §6)."""
    md: List[str] = ["# e1 — факты пути сделки опорных узлов (36 пар, стейк 100 × 3, лимит 0; R = |вход − начальный стоп|)\n"]
    keys = [str(y) for y in IS_YEARS] + ["IS", "2026"]

    def sel(g: pd.DataFrame, ky: str) -> pd.DataFrame:
        return g[g["year"].isin(IS_YEARS)] if ky == "IS" else g[g["year"] == int(ky)]

    md.append("## 1. Время до выхода, часы: медиана (p25–p75) · среднее\n")
    md.append("| узел | год | N | тейк | стоп | барьер | прибыльные | убыточные | доля тейк / стоп / барьер |")
    md.append("|---|---|---|---|---|---|---|---|---|")
    for nid in nodes:
        g = df[df["node"] == nid]
        for ky in keys:
            x = sel(g, ky)
            if x.empty:
                continue
            w = x["why"].value_counts(normalize=True)
            md.append(f"| {names[nid]} | {ky} | {len(x)} | {_q(x.loc[x['why'] == 1, 'hours'])} | {_q(x.loc[x['why'] == 0, 'hours'])} | "
                      f"{_q(x.loc[x['why'] == 3, 'hours'])} | {_q(x.loc[x['pnl'] > 0, 'hours'])} | {_q(x.loc[x['pnl'] <= 0, 'hours'])} | "
                      f"{w.get(1, 0):.2f} / {w.get(0, 0):.2f} / {w.get(3, 0):.2f} |")
    md.append("\n## 2. После тейка 2R: максимальный ход дальше (медиана · среднее, R) и доли сделок, дошедших до 3R / 4R / 6R "
              "(раньше возврата к уровню тейка · раньше исходного стопа; горизонт 240 ч)\n")
    md.append("| узел | год | N тейков | +24 ч | +48 ч | +96 ч | +240 ч (R) | +240 ч (ATR) | 3R | 4R | 6R | трейлинг 1R → R выхода | трейлинг 2 ATR → R |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for nid in nodes:
        g = df[(df["node"] == nid) & (df["why"] == 1)]
        for ky in keys:
            x = sel(g, ky)
            if x.empty:
                continue
            cells = [f"{x[f'post{h}_r'].median():.2f} · {x[f'post{h}_r'].mean():.2f}" for h in POST_H]
            cells.append(f"{x['post240_atr'].median():.2f} · {x['post240_atr'].mean():.2f}")
            for r in POST_R:
                cells.append(f"{x[f'to{int(r)}r_before_back'].mean():.2f} · {x[f'to{int(r)}r_before_stop'].mean():.2f}")
            cells.append(f"{x['trail1r_exit_r'].median():.2f} · {x['trail1r_exit_r'].mean():.2f}")
            cells.append(f"{x['trail2atr_exit_r'].median():.2f} · {x['trail2atr_exit_r'].mean():.2f}")
            md.append(f"| {names[nid]} | {ky} | {len(x)} | " + " | ".join(cells) + " |")
    md.append("\n## 3. После стопа (240 ч) и MFE / MAE всех сделок (R)\n")
    md.append("| узел | год | N стопов | после стопа до 1R | до исходного тейка | MFE медиана · среднее | MAE медиана | "
              "убыточные: доля MFE ≥ 0.5R / ≥ 1R / ≥ 1.5R | прибыльные: MAE медиана |")
    md.append("|---|---|---|---|---|---|---|---|---|")
    for nid in nodes:
        g = df[df["node"] == nid]
        for ky in keys:
            x = sel(g, ky)
            if x.empty:
                continue
            s = x[x["why"] == 0]
            lose = x[x["pnl"] <= 0]
            win = x[x["pnl"] > 0]
            md.append(f"| {names[nid]} | {ky} | {len(s)} | {s['after_stop_to1r'].mean():.2f} | {s['after_stop_to_tp'].mean():.2f} | "
                      f"{x['mfe_r'].median():.2f} · {x['mfe_r'].mean():.2f} | {x['mae_r'].median():.2f} | "
                      f"{(lose['mfe_r'] >= 0.5).mean():.2f} / {(lose['mfe_r'] >= 1.0).mean():.2f} / {(lose['mfe_r'] >= 1.5).mean():.2f} | "
                      f"{win['mae_r'].median():.2f} |")
    return "\n".join(md) + "\n"


def path_cmd(a: argparse.Namespace) -> None:
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [zs.parse_node(x) for x in es.read_nodes(a.nodes)]
    names = dict(zip([nd["id"] for nd in nodes], a.names.split(";"))) if a.names else {nd["id"]: nd["id"] for nd in nodes}
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    t0 = time.time()
    parts: List[pd.DataFrame] = []
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        for pi, p in enumerate(pairs):
            P = zs.build_pair_z(data_dir, p, tf)
            for nd in nds:
                assert nd["lim"] == 0 and len(nd["tp_comps"]) == 1 and nd["tp"] in ("r2", "r3"), "e1 — опорные узлы 2R / 3R без лимита"
                c = zs.node_candidates(P, nd)
                if not c:
                    continue
                k = es.accept([P], [c], 0)[0]
                if k.any():
                    parts.append(path_stats(P, nd, c, k).assign(node=nd["id"]))
            del P
            print(f"{tf}: пар {pi + 1}/{len(pairs)}, {time.time() - t0:.0f} с", flush=True)
    df = pd.concat(parts, ignore_index=True)
    df.to_parquet(out / f"path_{a.tag}.parquet", index=False)
    (out / f"path_{a.tag}.md").write_text(path_report(df, [nd["id"] for nd in nodes], names), encoding="utf-8")
    print(f"готово: {len(df)} сделок, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# xctl — контроль (а) e2 «случайный выход того же возраста сделки»
# ----------------------------------------------------------------------------------------------
def _year_mean(packs: List[Dict], cands: List[Dict]) -> Dict[str, Tuple[float, int]]:
    """Одна позиция на пару → Σ PnL и N принятых сделок по годам входа и по IS."""
    keep = es.accept(packs, cands, 0)
    ys, ps = [], []
    for P, c, k in zip(packs, cands, keep):
        if c and k.any():
            ys.append(P["years"][c["t"][k] + 1])
            ps.append(zs.cand_pnl(c, k))
    y = np.concatenate(ys) if ys else np.zeros(0, int)
    p = np.concatenate(ps) if ps else np.zeros(0)
    out = {str(yy): (float(p[y == yy].sum()), int((y == yy).sum())) for yy in YEARS}
    mi = np.isin(y, IS_YEARS)
    out["IS"] = (float(p[mi].sum()), int(mi.sum()))
    return out


def xctl_cmd(a: argparse.Namespace) -> None:
    """Для каждого узла: бар первого срабатывания проверяемого выхода `ev` → возраст в барах от входа; возраст переставляется между
    кандидатами одного года входа (все пары; у E2 — только среди сделок, где цель действует), выход принудительно на закрытии бара
    вход + возраст (`rb_over`); 200 розыгрышей; средний PnL принятой сделки по годам против p50 / p95."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [zs.parse_node(x) for x in es.read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rng = np.random.default_rng(a.seed)
    ykeys = [str(y) for y in YEARS] + ["IS"]
    t0 = time.time()
    res: Dict = {}
    for tf in sorted({nd["tf"] for nd in nodes}):
        packs = [zs.build_pair_z(data_dir, p, tf) for p in pairs]
        print(f"{tf}: пакеты {time.time() - t0:.0f} с", flush=True)
        for nd in [x for x in nodes if x["tf"] == tf]:
            cands = [zs.node_candidates(P, nd) for P in packs]
            if not any(c and "ev" in c for c in cands):
                print(f"{nd['id']}: нет проверяемого выхода цикла 5 — пропуск", flush=True)
                continue
            real = _year_mean(packs, cands)
            ev_l, e_l, y_l, el_l = [], [], [], []
            for P, c in zip(packs, cands):
                if not c:
                    ev_l.append(np.zeros(0, int)), e_l.append(np.zeros(0, int)), y_l.append(np.zeros(0, int)), el_l.append(np.zeros(0, bool))
                    continue
                e = c["t"] + 1
                ev_l.append(c["ev"])
                e_l.append(e)
                y_l.append(P["years"][e])
                el_l.append(c["e2v"].astype(bool) if "e2v" in c else np.ones(len(e), bool))
            ev, ee, yy, el = (np.concatenate(x) for x in (ev_l, e_l, y_l, el_l))
            age = np.where(ev >= 0, ev - ee, -1)
            cuts = np.cumsum([0] + [len(x) for x in e_l])
            r: Dict = {"real": {k: {"sum": v[0], "n": v[1], "mean": v[0] / v[1] if v[1] else float("nan")} for k, v in real.items()},
                       "fired_share": float((ev[el] >= 0).mean()) if el.any() else 0.0}
            if a.selfcheck:                                                 # без перестановки — узел обязан воспроизвестись
                cp = [zs.node_candidates(P, nd, rb_over=np.where(age[cuts[i]:cuts[i + 1]] >= 0, ee[cuts[i]:cuts[i + 1]]
                                                                 + age[cuts[i]:cuts[i + 1]], -1)) if c else {}
                      for i, (P, c) in enumerate(zip(packs, cands))]
                r["selfcheck"] = _year_mean(packs, cp) == real
            draws = {k: np.zeros(a.draws) for k in ykeys}
            for d in range(a.draws):
                ap_ = age.copy()
                for y in np.unique(yy):
                    ix = np.flatnonzero((yy == y) & el)
                    ap_[ix] = age[rng.permutation(ix)]
                rb = np.where(ap_ >= 0, ee + ap_, -1)
                cp = [zs.node_candidates(P, nd, rb_over=rb[cuts[i]:cuts[i + 1]]) if c else {} for i, (P, c) in enumerate(zip(packs, cands))]
                ym = _year_mean(packs, cp)
                for k in ykeys:
                    s, n_ = ym[k]
                    draws[k][d] = s / n_ if n_ else np.nan
            for k in ykeys:
                x = draws[k][np.isfinite(draws[k])]
                mean = r["real"][k]["mean"]
                r[k] = {"p50": float(np.quantile(x, 0.5)) if len(x) else float("nan"), "p95": float(np.quantile(x, 0.95)) if len(x) else float("nan")}
                r[k]["gt95"] = bool(len(x) and np.isfinite(mean) and mean > r[k]["p95"])
            r["years_gt95"] = int(sum(r[str(y)]["gt95"] for y in IS_YEARS))
            res[nd["id"]] = r
            print(f"{nd['id']}: (а) ≥ p95 {r['years_gt95']} / 4, {time.time() - t0:.0f} с", flush=True)
            (out / f"xctl_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        del packs
    md = [f"# e2 — контроль (а) «случайный выход того же возраста сделки» ({a.draws} розыгрышей): средний PnL сделки (USDT) по годам — узел против p50 / p95\n",
          "| узел | доля сработавших | " + " | ".join(ykeys) + " | ≥ p95 лет IS |", "|---|---|" + "---|" * len(ykeys) + "---|"]
    for nid, r in res.items():
        cells = [f"{r['real'][k]['mean']:+.2f} ({r[k]['p50']:+.2f} / {r[k]['p95']:+.2f}){' ✅' if r[k]['gt95'] else ''}" for k in ykeys]
        md.append(f"| `{nid}` | {r['fired_share']:.2f} | " + " | ".join(cells) + f" | {r['years_gt95']} / 4 |")
    (out / f"xctl_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"готово: {len(res)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# xdiag — разбор «хуже случайного» контроля (а) e2 (бриф v5 §4; правило проекта `feedback_worse_than_random_is_defect`)
# ----------------------------------------------------------------------------------------------
def xdiag_cmd(a: argparse.Namespace) -> None:
    """Для узла X с правилом-закрытием: база B — тот же узел без правил (составной без правила / tp=none: стоп + барьер). По общим
    входам X и B: сделки, которые правило закрыло раньше B (причина «правило»), возраст отсечки a (бар срабатывания − вход); «потеря
    отсечки» Δ = PnL_B − PnL_X. Плацебо (200 розыгрышей): для каждой отсечки — случайная сделка B того же года, живая на возрасте a,
    закрытая по open[вход + a + 1]; Δ_пл = PnL_B − PnL отсечки. Δ > p95 Δ_пл — правило режет сделки, которым дальше лучше, чем случайной
    живой сделке того же возраста. Плюс: доля отсечённых, у которых B кончилась стопом, против той же доли у случайных живых."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [zs.parse_node(x) for x in es.read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    res: Dict = {}
    for tf in sorted({nd["tf"] for nd in nodes}):
        packs = [zs.build_pair_z(data_dir, p, tf) for p in pairs]
        for nd in [x for x in nodes if x["tf"] == tf]:
            rest = [x for x in nd["tp_comps"] if x not in zs.TP_RULE]
            base = zs.parse_node(zs.node_id(nd["z"], nd["v"], tf=nd["tf"], sd=nd["sd"], st=nd["st"], tp="+".join(rest) if rest else "none",
                                            bh=nd["bh"], lim=nd["lim"]))
            cx = [zs.node_candidates(P, nd) for P in packs]
            cb = [zs.node_candidates(P, base) for P in packs]
            kx, kb = es.accept(packs, cx, 0), es.accept(packs, cb, 0)
            cut_rows, pool = [], []
            for pi, (P, x, b, mx, mb) in enumerate(zip(packs, cx, cb, kx, kb)):
                if not x or not b:
                    continue
                A = es.signed(P, nd["sgn"])
                pb = zs.cand_pnl(b, np.ones(len(b["t"]), bool))
                for j in np.flatnonzero(mb):                               # живые сделки B для плацебо
                    pool.append((int(P["years"][b["t"][j] + 1]), pi, int(b["t"][j] + 1), int(b["fbar"][j]), float(b["e_s"][j]), float(pb[j]),
                                 int(b["why"][j])))
                ib = {int(t): j for j, t in enumerate(b["t"]) if mb[j]}
                px = zs.cand_pnl(x, np.ones(len(x["t"]), bool))
                for i in np.flatnonzero(mx):
                    j = ib.get(int(x["t"][i]))
                    if j is None or x["why"][i] != 2 or x["fbar"][i] >= b["fbar"][j]:
                        continue
                    e = int(x["t"][i]) + 1
                    cut_rows.append((int(P["years"][e]), int(x["fbar"][i]) - 1 - e, float(pb[j] - px[i]), int(b["why"][j])))
            pool_a = np.array([(y, pi, e, fb, es_, pnl, w) for y, pi, e, fb, es_, pnl, w in pool], dtype=float)
            cuts = np.array(cut_rows, dtype=float) if cut_rows else np.zeros((0, 4))
            r: Dict = {"base": base["id"]}
            for ky in [str(y) for y in IS_YEARS] + ["IS"]:
                cm = cuts[np.isin(cuts[:, 0], IS_YEARS)] if ky == "IS" else cuts[cuts[:, 0] == int(ky)]
                if len(cm) == 0:
                    continue
                draws, stop_sh = np.zeros(a.draws), np.zeros(a.draws)
                for d in range(a.draws):
                    dl, st_ = [], []
                    for y, age, _, _ in cm:
                        alive = pool_a[(pool_a[:, 0] == y) & (pool_a[:, 3] - pool_a[:, 2] > age)]
                        if len(alive) == 0:
                            continue
                        y_, pi, e, fb, e_s, pnl, w = alive[rng.integers(len(alive))]
                        A = es.signed(packs[int(pi)], nd["sgn"])
                        k = int(e + age + 1)
                        pc = float(es.pnl_ft(np.array([e_s]), np.array([A["op"][k]]))[0])
                        dl.append(pnl - pc)
                        st_.append(w in (0, 5))
                    draws[d] = np.mean(dl) if dl else np.nan
                    stop_sh[d] = np.mean(st_) if st_ else np.nan
                r[ky] = {"n_cut": int(len(cm)), "age_med": float(np.median(cm[:, 1])), "d_real": float(cm[:, 2].mean()),
                         "d_pl_p50": float(np.nanquantile(draws, 0.5)), "d_pl_p5": float(np.nanquantile(draws, 0.05)),
                         "d_pl_p95": float(np.nanquantile(draws, 0.95)), "stop_share_real": float(np.isin(cm[:, 3], (0, 5)).mean()),
                         "stop_share_pl": float(np.nanmean(stop_sh))}
            res[nd["id"]] = r
            print(f"{nd['id']}: {time.time() - t0:.0f} с", flush=True)
            (out / f"xdiag_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        del packs
    md = ["# e2 — разбор «хуже случайного»: потеря отсечки Δ = PnL базы (без правила) − PnL узла на сделках, закрытых правилом раньше базы "
          f"(USDT на сделку), против случайной живой сделки базы того же года и возраста ({a.draws} розыгрышей)\n",
          "| узел | база | год | отсечек | возраст, бары (медиана) | Δ факт | Δ плацебо p5 / p50 / p95 | доля стопов базы: отсечённые / случайные |",
          "|---|---|---|---|---|---|---|---|"]
    for nid, r in res.items():
        for ky in [str(y) for y in IS_YEARS] + ["IS"]:
            if ky not in r:
                continue
            c = r[ky]
            flag = " ⚠️ > p95" if c["d_real"] > c["d_pl_p95"] else (" ✅ < p5" if c["d_real"] < c["d_pl_p5"] else "")
            md.append(f"| `{nid.split('|')[1]} {nid.split('|')[2]} {nid.split('|')[5]}` | `{r['base'].split('|')[5]}` | {ky} | {c['n_cut']} | "
                      f"{c['age_med']:.0f} | {c['d_real']:+.2f}{flag} | {c['d_pl_p5']:+.2f} / {c['d_pl_p50']:+.2f} / {c['d_pl_p95']:+.2f} | "
                      f"{c['stop_share_real']:.2f} / {c['stop_share_pl']:.2f} |")
    (out / f"xdiag_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"готово: {len(res)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# intra — слой «интра» e4 (бриф v5 §2, §3 e4): ключ узла ix=
#   1h / 15m      — (а) выход узла исполняется на барах младшего ТФ (стоп / тейк по их high / low, правила — по их закрытиям, решение
#                   на закрытом младшем баре → open следующего младшего; барьер — те же часы); входы — те же, что на ТФ входа;
#   corK_M        — (б) интра-коридор (метод XLM, `MACross_XLM_IntraCorridor.md` §1): пока живёт основная сделка, при откате на K/100 R
#                   против входа — вспомогательная сделка лимитом по уровню (тот же объём), цель M/10 R от её входа — выход open
#                   следующего бара (на баре входа цель не засчитывается), стоп — исходный стоп основной; одна за раз, без повторного
#                   входа на баре закрытия, на баре выхода основной не открывается, открытая закрывается по цене выхода основной;
#   ib1h          — (в) интра-вход: триггер (б) «пробой лоу» по закрытиям 1h внутри баров ТФ входа (`extrema_core.z1_intra_b`),
#                   выход исполняется на 1h (сравнение — тот же узел с ix=1h).
# ----------------------------------------------------------------------------------------------
def intra_candidates(P: Dict, L: Dict, nd: Dict) -> Dict:
    """Кандидаты узла с исполнением на младшем пакете L (ix = 1h / 15m / ib1h); индексы — бары L."""
    ix = nd["ix"]
    ltf = ix[2:] if ix.startswith("ib") else ix
    nd_l = dict(nd, tf=ltf)
    A_l = es.signed(L, nd["sgn"])
    if ix.startswith("ib"):
        p = xc.z_params("Z1", nd["v"])
        r = xc.z1_intra_b(P["zc"], L["df"], p, nd["sgn"])
        b = r["b"]
        y = L["years"][np.minimum(b + 1, L["n"] - 1)]
        ok = (y >= P["fy"]) & (y <= YEARS[-1]) & (b + 1 <= L["n"] - 1)
        e_s = A_l["op"][np.minimum(b + 1, L["n"] - 1)]
        ok &= np.isfinite(r["stop_s"]) & (e_s - r["stop_s"] > 0) & np.isfinite(r["atr"])
        if not ok.any():
            return {}
        return zs.node_exec(L, nd_l, b[ok], e_s[ok], r["stop_s"][ok], r["atr"][ok], None, int((~ok).sum()))
    ent = zs.node_entries(P, nd)
    if not ent:
        return {}
    T = P["index"][ent["c"] + 1].values
    e_l = np.searchsorted(L["index"].values, T)
    ok = (e_l >= 1) & (e_l < L["n"])
    ok[ok] = L["index"].values[e_l[ok]] == T[ok]
    e_s = A_l["op"][np.minimum(e_l, L["n"] - 1)]
    ok &= e_s - ent["S0"] > 0
    if not ok.any():
        return {}
    out = zs.node_exec(L, nd_l, e_l[ok] - 1, e_s[ok], ent["S0"][ok], ent["atr"][ok], None, int((~ok).sum()))
    out["n_src"] = len(ent["c"])
    return out


def corridor_aux(P: Dict, nd: Dict, c: Dict, k: np.ndarray, kR: float, mR: float, stop_bar: bool = False) -> Dict[str, np.ndarray]:
    """Вспомогательные сделки интра-коридора (знаковое пространство) по принятым основным сделкам k: вход лимитом L = вход − kR · R при
    касании (open за уровнем → open), цель T = вход_всп + mR · R (касание со следующего бара → open следующего бара), закрытие по цене
    выхода основной на её баре выхода; одна за раз; новый вход — не раньше бара после закрытия; на баре выхода основной — нет (метод
    XLM дословно). stop_bar (консервативно, ключ crs): если основная закрыта стопом внутри бара, а вспомогательной нет, — цена по пути
    к стопу проходит уровень L, лимитный ордер исполнился бы: вспомогательная открывается на этом баре и закрывается по цене стопа."""
    A = es.signed(P, nd["sgn"])
    op, hi, lo = A["op"], A["hi"], A["lo"]
    rows: Dict[str, List] = {"main": [], "t": [], "fbar": [], "e_s": [], "xpx": []}
    for i in np.flatnonzero(k):
        e, fb = int(c["t"][i]) + 1, int(c["fbar"][i])
        e_s, R, mx = c["e_s"][i], c["e_s"][i] - c["S0"][i], c["xpx"][i]
        Lv = e_s - kR * R
        j = e
        while j < fb:
            if lo[j] <= Lv:
                fill = min(op[j], Lv)
                T = fill + mR * R
                x_bar, x_px = fb, mx
                for jj in range(j + 1, fb):
                    if hi[jj] >= T:
                        x_bar, x_px = jj + 1, (op[jj + 1] if jj + 1 < fb else (op[fb] if jj + 1 == fb else mx))
                        break
                rows["main"].append(i)
                rows["t"].append(j - 1)
                rows["fbar"].append(x_bar)
                rows["e_s"].append(fill)
                rows["xpx"].append(x_px)
                j = x_bar + 1
                continue
            j += 1
        if stop_bar and j == fb and int(c["why"][i]) == 0 and lo[fb] <= Lv:      # исходный стоп дальше L: цена прошла L
            rows["main"].append(i)
            rows["t"].append(fb - 1)
            rows["fbar"].append(fb)
            rows["e_s"].append(min(op[fb], Lv))
            rows["xpx"].append(mx)
    out = {kk: np.asarray(v) for kk, v in rows.items()}
    out["pnl"] = es.pnl_ft(out["e_s"], out["xpx"]) if len(out["t"]) else np.zeros(0)
    return out


def intra_cmd(a: argparse.Namespace) -> None:
    """Узлы слоя «интра» (ключ ix): потоково пара за парой (лимит 0); эквити — на сетке ТФ исполнения (1h / 15m — сетка младшего ТФ)."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    nodes = [zs.parse_node(x) for x in es.read_nodes(a.nodes)]
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    t0 = time.time()
    res: Dict = {}
    trades: List[pd.DataFrame] = []
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        assert all(nd["lim"] == 0 for nd in nds), "интра — лимит 0"
        def xtf(nd: Dict) -> str:
            ix = nd["ix"]
            return ix[2:] if ix.startswith("ib") else (ix if ix in ("1h", "15m") else tf)
        eqs = {nd["id"]: zs._new_eq(xtf(nd)) for nd in nds}
        parts: Dict[str, List[pd.DataFrame]] = {nd["id"]: [] for nd in nds}
        aux_n = {nd["id"]: 0 for nd in nds}
        src_n = {nd["id"]: 0 for nd in nds}
        for pi, p in enumerate(pairs):
            P = zs.build_pair_z(data_dir, p, tf)
            Ls: Dict[str, Dict] = {}
            for nd in nds:
                ix = nd["ix"]
                if ix == "off" or ix.startswith("cor") or ix.startswith("crs"):
                    c = zs.node_candidates(P, dict(nd, ix="off"))
                    if not c:
                        continue
                    k = es.accept([P], [c], 0)[0]
                    if not k.any():
                        continue
                    part = zs._trade_part(P, nd, c, k, eqs[nd["id"]])
                    if ix.startswith("cor") or ix.startswith("crs"):
                        kR, mR = int(ix[3:6]) / 100.0, int(ix[7:]) / 10.0
                        ax = corridor_aux(P, nd, c, k, kR, mR, stop_bar=ix.startswith("crs"))
                        if len(ax["t"]):
                            es.add_equity(eqs[nd["id"]], P, nd["sgn"], ax["t"], ax["fbar"], ax["e_s"], ax["pnl"])
                            pos = {i: r for r, i in enumerate(np.flatnonzero(k))}
                            add = np.zeros(int(k.sum()))
                            cnt = np.zeros(int(k.sum()))
                            for i, pn in zip(ax["main"], ax["pnl"]):
                                add[pos[int(i)]] += pn
                                cnt[pos[int(i)]] += 1
                            part["pnl_main"] = part["pnl"].to_numpy()
                            part["pnl"] = part["pnl"].to_numpy() + add
                            part["n_aux"] = cnt
                            aux_n[nd["id"]] += len(ax["t"])
                    parts[nd["id"]].append(part)
                    continue
                ltf = xtf(nd)
                if ltf not in Ls:
                    Ls[ltf] = zs.build_pair_z(data_dir, p, ltf)
                L = Ls[ltf]
                c = intra_candidates(P, L, nd)
                if not c:
                    continue
                src_n[nd["id"]] += int(c.get("n_src", 0))
                k = es.accept([L], [c], 0)[0]
                if k.any():
                    parts[nd["id"]].append(zs._trade_part(L, dict(nd, tf=ltf), c, k, eqs[nd["id"]]))
            del P, Ls
            print(f"{tf}: пар {pi + 1}/{len(pairs)}, {time.time() - t0:.0f} с", flush=True)
        for nd in nds:
            m, tr = zs._finalize(parts[nd["id"]], eqs[nd["id"]], 0, dict(nd, tf=xtf(nd)), keep_trades=True)
            m["aux_n"] = aux_n[nd["id"]]
            m["src_entries"] = src_n[nd["id"]]
            if tr is not None and "pnl_main" in tr:
                m["aux_sum_is"] = float((tr["pnl"] - tr["pnl_main"])[tr["year"].isin(IS_YEARS)].sum())
            res[nd["id"]] = m
            if tr is not None:
                trades.append(tr)
        (out / f"nodes_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    if trades:
        pd.concat(trades, ignore_index=True).to_parquet(out / f"trades_{a.tag}.parquet", index=False)
    print(f"готово: {len(res)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


# ----------------------------------------------------------------------------------------------
# size — слой «сайзинг» e5 (бриф v5 §2, §3 e5; критерии К1–К3 — бриф `Night1_sizing_intra_2026-08.md` §1)
# ----------------------------------------------------------------------------------------------
# вид: (состояние, нижняя / верхняя граница множителя, направление: +1 — как в брифе, −1 — контроль «наоборот»)
SZ_KINDS: Dict[str, Tuple[str, float, float, int]] = {
    "s1a": ("risk", 0.5, 2.0, 1), "s1b": ("risk", 0.25, 4.0, 1), "s2a": ("vol", 0.5, 2.0, 1), "s2b": ("vol", 0.25, 4.0, 1),
    "s3w": ("wtrend", 0.5, 2.0, 1), "s3wr": ("wtrend", 0.5, 2.0, -1), "s3d": ("dtrend", 0.5, 2.0, 1), "s3dr": ("dtrend", 0.5, 2.0, -1),
    "s4": ("depth", 0.5, 2.0, 1), "s4r": ("depth", 0.5, 2.0, -1)}


def size_score(P: Dict, nd: Dict, c: Dict, kind: str, sdir: int, cuts: Tuple[float, float] | None) -> np.ndarray:
    """Сырой множитель стейка кандидатов по состоянию на баре сигнала t (известно до входа open[t + 1]):
    risk — 1 / (расстояние до стопа, доля цены) (риск-паритет S1); vol — 1 / ATR14 % (S2); wtrend / dtrend — недельный тренд
    `extrema_core.weekly_trend` / дневной `mr_core.daily_trend` (EMA20 / EMA50 дня): по сделке (шорт — тренд вниз) × 1.5, против × 0.5,
    нет данных × 1 (S3); depth — глубина под средней сетапа (M − close) / ATR_d: верхняя терциль × 1.5, нижняя × 0.5 (S4);
    sdir = −1 — те же множители наоборот (контроль)."""
    t = c["t"]
    zc = P["zc"]
    if kind == "risk":
        return np.abs(c["e_s"]) / (c["e_s"] - c["S0"])
    if kind == "vol":
        return zc["c"][t] / P["atr"][t]
    if kind in ("wtrend", "dtrend"):
        key = ("_sz", kind)
        if key not in P:
            P[key] = xc.weekly_trend(P["df"]) if kind == "wtrend" else mc.daily_trend(P["df"], nd["tf"])["htf_state"].to_numpy(float)
        tr = nd["sgn"] * P[key][t]                                        # > 0 — тренд по сделке
        hi_, lo_ = (1.5, 0.5) if sdir > 0 else (0.5, 1.5)
        return np.where(tr > 0, hi_, np.where(tr < 0, lo_, 1.0))
    if kind == "depth":
        x = depth_atr(P, nd, t)
        q1, q2 = cuts
        hi_, lo_ = (1.5, 0.5) if sdir > 0 else (0.5, 1.5)
        return np.where(x >= q2, hi_, np.where(x <= q1, lo_, 1.0))
    raise ValueError(kind)


def depth_atr(P: Dict, nd: Dict, t: np.ndarray) -> np.ndarray:
    """Глубина входа под средней сетапа в дневных ATR на баре сигнала (знаковое пространство: > 0 — глубже по сделке)."""
    zc = P["zc"]
    p = xc.z_params("Z1", nd["v"])
    mtf, mper = xc.Z1_M[str(p["M"])]
    M = xc._htf(zc, mtf, f"e{mper}")
    return nd["sgn"] * (zc["c"][t] - M[t]) / zc["atr_d"][t]


def _year_dd(eq: Dict[str, np.ndarray], tl: pd.DatetimeIndex) -> Dict[int, float]:
    """Просадка K2′ (эквити с открытыми позициями) внутри каждого года IS."""
    out = {}
    for y in IS_YEARS:
        msk = (tl >= pd.Timestamp(f"{y}-01-01", tz="UTC")) & (tl < pd.Timestamp(f"{y + 1}-01-01", tz="UTC"))
        mtm = np.cumsum(eq["real"][msk]) + eq["unrl"][msk]
        out[y] = float((np.maximum.accumulate(mtm) - mtm).max()) if msk.any() else 0.0
    return out


def size_cmd(a: argparse.Namespace) -> None:
    """Для каждого базового узла: контроль (стейк 100) и варианты SZ_KINDS. Принятые сделки не зависят от стейка (N = контроль);
    множитель = clip(κ · сырой, граница), κ — бисекцией так, чтобы средний множитель принятых сделок IS = 1 (средний стейк 100);
    терцили глубины S4 — по принятым сделкам IS базового узла. К1 Σ IS > контроля; К2 знак ΔPnL ≥ 0 в ≥ 3 годах IS; К3
    Σ IS / худшая годовая просадка K2′ > контроля."""
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    bases = [zs.parse_node(x) for x in es.read_nodes(a.nodes)]
    kinds = a.kinds.split(",")
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    t0 = time.time()
    res: Dict = {}
    saved: List[pd.DataFrame] = []
    for tf in sorted({nd["tf"] for nd in bases}):
        packs = [zs.build_pair_z(data_dir, p, tf) for p in pairs]
        tl = zs.z_timeline(tf)
        for nd in [x for x in bases if x["tf"] == tf]:
            cands = [zs.node_candidates(P, nd) for P in packs]
            keep = es.accept(packs, cands, nd["lim"])
            isy = [np.isin(P["years"][c["t"] + 1], IS_YEARS) & k if c else np.zeros(0, bool) for P, c, k in zip(packs, cands, keep)]
            dep = np.concatenate([depth_atr(P, nd, c["t"][m]) for P, c, m in zip(packs, cands, isy) if c])
            cuts = (float(np.nanquantile(dep, 1 / 3)), float(np.nanquantile(dep, 2 / 3)))
            rows: Dict = {}
            for kind in ["ctl"] + kinds:
                cw = []
                if kind == "ctl":
                    cw = [dict(c) for c in cands]
                else:
                    st, lo, hi, sdir = SZ_KINDS[kind]
                    raws = [size_score(P, nd, c, st, sdir, cuts) if c else np.zeros(0) for P, c in zip(packs, cands)]
                    pool = np.concatenate([r[m] for r, m in zip(raws, isy)])
                    pool = pool[np.isfinite(pool)]
                    k_lo, k_hi = 1e-9, 1e9
                    for _ in range(200):
                        km = np.sqrt(k_lo * k_hi)
                        if np.clip(km * pool, lo, hi).mean() < 1.0:
                            k_lo = km
                        else:
                            k_hi = km
                    kap = np.sqrt(k_lo * k_hi)
                    for c, r in zip(cands, raws):
                        cc = dict(c)
                        if c:
                            cc["w"] = np.clip(kap * np.where(np.isfinite(r), r, 1.0 / kap), lo, hi)
                        cw.append(cc)
                eq = zs._new_eq(tf)
                parts = [zs._trade_part(P, nd, c, k, eq) for P, c, k in zip(packs, cw, keep) if c and k.any()]
                nid_k = nd["id"] if kind == "ctl" else zs.node_id(nd["z"], nd["v"], tf=nd["tf"], sd=nd["sd"], st=nd["st"], tp=nd["tp"],
                                                                  bh=nd["bh"], lim=nd["lim"], sz=kind)
                m, trk = zs._finalize(parts, eq, 0, dict(nd, id=nid_k), a.save)
                if trk is not None:
                    saved.append(trk)
                ydd = _year_dd(eq, tl)
                trs = pd.concat(parts, ignore_index=True)
                isx = trs[trs["year"].isin(IS_YEARS)]
                rows[kind] = {"years": m["years"], "is_sum": m["is_sum"], "usdt": m["usdt_per_year"], "pf_mean": m["pf_mean"],
                              "pf_min": m["pf_min"], "dd": m["dd_k2_is"], "cap3": m["ret_cap3"], "year_dd": ydd,
                              "worst_ydd": max(ydd.values()), "ratio": m["is_sum"] / max(ydd.values()) if max(ydd.values()) > 0 else np.nan,
                              "w_mean_is": float(isx["w"].mean()) if "w" in isx else 1.0,
                              "w_min": float(trs["w"].min()) if "w" in trs else 1.0, "w_max": float(trs["w"].max()) if "w" in trs else 1.0,
                              "n_is": int(len(isx)), "kappa": float(kap) if kind != "ctl" else 1.0,
                              "lo": SZ_KINDS[kind][1] if kind != "ctl" else 1.0, "hi": SZ_KINDS[kind][2] if kind != "ctl" else 1.0}
            ctl = rows["ctl"]
            for kind in kinds:
                r = rows[kind]
                dy = {y: r["years"][str(y)]["sum"] - ctl["years"][str(y)]["sum"] for y in IS_YEARS}
                r["k1"] = bool(r["is_sum"] > ctl["is_sum"])
                r["k2"] = bool(sum(v >= 0 for v in dy.values()) >= 3)
                r["k3"] = bool(r["ratio"] > ctl["ratio"])
                r["n_eq"] = bool(abs(r["n_is"] - ctl["n_is"]) <= 2)
                r["interesting"] = bool(r["k1"] and r["k2"] and r["k3"] and r["n_eq"])
                r["d_year"] = dy
            res[nd["id"]] = {"cuts_depth": cuts, "rows": rows}
            print(f"{nd['id']}: {time.time() - t0:.0f} с", flush=True)
            (out / f"size_{a.tag}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        del packs
    md = ["# e5 — сайзинг S1–S4 (36 пар, плечо 3, средний стейк 100 на принятых сделках IS; N = контроль)\n"]
    for nid, rr in res.items():
        md.append(f"## `{nid}` (терцили глубины, ATR_d: {rr['cuts_depth'][0]:.2f} / {rr['cuts_depth'][1]:.2f})\n")
        md.append("| вариант | 2022 | 2023 | 2024 | 2025 | 2026 | Σ IS | USDT/год | PF ср | PF мин | DD K2′ | худш. год DD | Σ / худш. DD | множ. мин–макс | "
                  "ΔΣ 22/23/24/25 | К1 | К2 | К3 | интересен |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for kind, r in rr["rows"].items():
            Y = r["years"]
            cells = [f"{Y[str(y)]['sum']:+.0f} / {Y[str(y)]['pf']:.2f} / {Y[str(y)]['n']}" for y in YEARS]
            if kind == "ctl":
                tail = "— | — | — | — | — |"
            else:
                tail = (" / ".join(f"{r['d_year'][y]:+.0f}" for y in IS_YEARS) + f" | {'✅' if r['k1'] else '✗'} | {'✅' if r['k2'] else '✗'} | "
                        f"{'✅' if r['k3'] else '✗'} | {'✅' if r['interesting'] else '✗'} |")
            md.append(f"| {kind} | " + " | ".join(cells) + f" | {r['is_sum']:+.0f} | {r['usdt']:+.0f} | {r['pf_mean']:.2f} | {r['pf_min']:.2f} | "
                      f"{r['dd']:.0f} | {r['worst_ydd']:.0f} | {r['ratio']:.2f} | {r['w_min']:.2f}–{r['w_max']:.2f} | " + tail)
        md.append("")
    (out / f"size_{a.tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    if saved:
        pd.concat(saved, ignore_index=True).to_parquet(out / f"trades_{a.tag}.parquet", index=False)
    print(f"готово: {len(res)} узлов, {time.time() - t0:.0f} с", flush=True)
    (out / f"{a.tag}.done").write_text("ok", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 5 — стенд выходов и слоёв")
    sp = ap.add_subparsers(dest="cmd", required=True)
    xd_ = sp.add_parser("xdiag")
    xd_.add_argument("--data", required=True)
    xd_.add_argument("--out", required=True)
    xd_.add_argument("--tag", required=True)
    xd_.add_argument("--nodes", required=True)
    xd_.add_argument("--pairs", default="")
    xd_.add_argument("--draws", type=int, default=200)
    xd_.add_argument("--seed", type=int, default=42)
    ix_ = sp.add_parser("intra")
    ix_.add_argument("--data", required=True)
    ix_.add_argument("--out", required=True)
    ix_.add_argument("--tag", required=True)
    ix_.add_argument("--nodes", required=True)
    ix_.add_argument("--pairs", default="")
    sz_ = sp.add_parser("size")
    sz_.add_argument("--data", required=True)
    sz_.add_argument("--out", required=True)
    sz_.add_argument("--tag", required=True)
    sz_.add_argument("--nodes", required=True)
    sz_.add_argument("--kinds", default=",".join(SZ_KINDS))
    sz_.add_argument("--pairs", default="")
    sz_.add_argument("--save", action="store_true", help="сделки контроля и вариантов → trades_<tag>.parquet (узел с |sz=…)")
    xc_ = sp.add_parser("xctl")
    xc_.add_argument("--data", required=True)
    xc_.add_argument("--out", required=True)
    xc_.add_argument("--tag", required=True)
    xc_.add_argument("--nodes", required=True)
    xc_.add_argument("--pairs", default="")
    xc_.add_argument("--draws", type=int, default=200)
    xc_.add_argument("--seed", type=int, default=42)
    xc_.add_argument("--selfcheck", action="store_true", help="без перестановки — узел обязан воспроизвестись (только правила-закрытия)")
    pa = sp.add_parser("path")
    pa.add_argument("--data", required=True)
    pa.add_argument("--out", required=True)
    pa.add_argument("--tag", required=True)
    pa.add_argument("--nodes", required=True)
    pa.add_argument("--names", default="", help="имена узлов для таблиц через ;")
    pa.add_argument("--pairs", default="")
    a = ap.parse_args()
    {"path": path_cmd, "xctl": xctl_cmd, "size": size_cmd, "intra": intra_cmd, "xdiag": xdiag_cmd}[a.cmd](a)


if __name__ == "__main__":
    main()
