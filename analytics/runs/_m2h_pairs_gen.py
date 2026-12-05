#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs (24.09.2026) — генератор конфигов ветки «пары 2h по конвейеру ZEC».

Журнал `user-data-ai/strategies/MACross_2h_Pairs_Research.md` §4 (фазы и сетки). ZEC-генераторы (`_m2h_z*_gen.py`) не
меняются; здесь те же шаблоны, параметризованные парой и каркасом. Реестр каркасов пар — `analytics/runs/m2h/pairs/frames.json`
(ключ `<PAIR>` → {"ch": каркас-чемпион, "fa": быстрый каркас}; каркас = {kind, short, long, sl, tp, mb}).

Режимы (docker на VPS-2, пути /freqtrade/...):
  --mode p1   — фаза 1: база без ML (MACrossBaseline_2h) — окрестность чемпиона v2b ±1 шаг по каждой оси, выходы без ML на якоре,
                справочная ZEC-ячейка e5/20 3/6 hb36, поиск быстрого каркаса (кресты 5/20 и 8/34 × ema/sma/wma × 5 точек стоп/тейк/барьер).
                Конфиги `configs/pairs/m2h/pp1_<pair>_<тег>.json`, очередь `analytics/runs/m2h/pairs/p1/run_queue_pp1.tsv`.
  --mode fl   — наборы Feature Lab под метки `--labels` (mae6, slf24, r24, tp24, mfe12, pct24, mrg24, rp24, fe24 …) на каркасе
                `--frame` (ch|fa) пар `--pairs`; окно `--window` (2022-2025 | 2022-2024), ёмкость `--cap`.
                YAML `analytics/feature_lab/configs/pp_<pair>_<frame>_<метка>[_w24][_c<cap>].yaml`, список `.../pairs/fl/<list>.tsv`.
  --mode auc  — фаза 0: конфиги ML с gate none для AUC голов вне обучения (предсказания сохраняются): `pp0a_<pair>_<frame>_m6s24`
                (mae H6 + sl H24, head_bars) и `pp0a_<pair>_<frame>_m12` (mae H12).
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import yaml

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
FL_DIR = ROOT / "analytics/feature_lab/configs"
OUT = ROOT / "analytics/runs/m2h/pairs"
FRAMES = OUT / "frames.json"
ML_TEMPLATE = "r2_z9_cmp_sl14_n_q50"          # ZEC-шаблон ML (масштаб 1, прогрев порога, thr_mask_do_predict)
FL_TEMPLATE = "zec3_e520_slf"                 # ZEC-шаблон Feature Lab (ёмкость 14, группы трёх блоков)

CHAMPIONS = {"IOTA": "v2b_iota_r1", "HBAR": "v2b_hbar_r2", "BCH": "v2b_bch_r1",
             "DOT": "v2b_dot_r1", "NEAR": "v2b_near_prev", "BAND": "v2b_band_r2"}
CROSSES = ((5, 20), (8, 34), (10, 40), (10, 50), (12, 48), (20, 100))
KINDS = ("ema", "sma", "wma")
SLS = (1.0, 1.5, 2.0, 2.5, 3.0, 4.0)
TPS = (3.0, 4.0, 5.0, 6.0, 8.0)
MBS = (12, 24, 36, 48, 72, 96)
TRAILC = (1.5, 2.0, 2.5, 3.0, 4.0, 5.0)
FAST_PTS = ((2.0, 5.0, 36), (2.0, 5.0, 72), (3.0, 6.0, 36), (3.0, 6.0, 72), (1.5, 4.0, 48))


def ftag(f: dict) -> str:
    """Тег каркаса: w20_100_s3t4_h48 (стоп/тейк без «.0»)."""
    num = lambda x: (f"{x:g}")
    return f"{f['kind'][0]}{f['short']}_{f['long']}_s{num(f['sl'])}t{num(f['tp'])}_h{f['mb']}"


def frame_of(cfg: dict) -> dict:
    m = cfg["macross"]
    return {"kind": m["kind"], "short": int(m["short"]), "long": int(m["long"]),
            "sl": float(m["sl_mult"]), "tp": float(m["tp_mult"]), "mb": int(m["max_bars"])}


def load_frames() -> dict:
    return json.loads(FRAMES.read_text()) if FRAMES.exists() else {}


def neighbours(seq: tuple, v) -> list:
    i = list(seq).index(v)
    return [seq[j] for j in (i - 1, i + 1) if 0 <= j < len(seq)]


def mode_p1(pairs: list[str], write: bool) -> None:
    """Фаза 1: база без ML по всем парам — одна очередь, одна группа."""
    (OUT / "p1").mkdir(parents=True, exist_ok=True)
    frames = load_frames()
    q, n_by = [], {}
    for p in pairs:
        champ = json.loads((CDIR / f"{CHAMPIONS[p]}.json").read_text())
        a = frame_of(champ)
        frames.setdefault(p, {})["ch"] = a
        plan: dict[str, tuple[dict, dict]] = {}

        def put(f: dict, extra: dict | None = None, suf: str = "") -> None:
            plan[f"pp1_{p.lower()}_{ftag(f)}{suf}"] = (f, extra or {})

        put(a)                                                   # якорь (= чемпион v2b, пересчёт на 2022–2026 с прогревом)
        for k in KINDS:
            if k != a["kind"]:
                put({**a, "kind": k})
        i = CROSSES.index((a["short"], a["long"]))
        for j in (i - 1, i + 1):
            if 0 <= j < len(CROSSES):
                put({**a, "short": CROSSES[j][0], "long": CROSSES[j][1]})
        for v in neighbours(SLS, a["sl"]):
            put({**a, "sl": v})
        for v in neighbours(TPS, a["tp"]):
            put({**a, "tp": v})
        for v in neighbours(MBS, a["mb"]):
            put({**a, "mb": v})
        for tc in TRAILC:                                        # трейл по закрытиям (после взвода на уровне тейка)
            put(a, {"runner_mode": "trailc", "runner_trail_atr": tc}, f"_tc{tc:g}")
        put(a, {"runner_mode": "th"}, "_th")                     # «пока тренд жив»
        put({"kind": "ema", "short": 5, "long": 20, "sl": 3.0, "tp": 6.0, "mb": 36})   # справочная ZEC-ячейка
        for k in KINDS:                                          # поиск быстрого каркаса
            for s, l in ((5, 20), (8, 34)):
                for sl, tp, mb in FAST_PTS:
                    put({"kind": k, "short": s, "long": l, "sl": sl, "tp": tp, "mb": mb})
        n_by[p] = len(plan)
        for name, (f, extra) in plan.items():
            if write:
                c = copy.deepcopy(champ)
                c["bot_name"] = f"MACross-2H-{name}"
                c["macross"] = {"kind": f["kind"], "short": f["short"], "long": f["long"],
                                "sl_mult": f["sl"], "tp_mult": f["tp"], "max_bars": f["mb"], **extra}
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            q.append(f"P1\tm2h/{name}\t-\tbase\n")
    if write:
        (OUT / "p1" / "run_queue_pp1.tsv").write_text("".join(q))
        FRAMES.write_text(json.dumps(frames, indent=2, ensure_ascii=False) + "\n")
    print(f"pp1: {len(q)} конфигов × 5 лет = {len(q) * 5} прогонов; по парам {n_by}")


def target_of(label: str, f: dict) -> dict:
    """Метка лаборатории по коду: mae6, slf24, r24, tp24, mfe12, pct24, mrg24, rp24, fe24."""
    import re
    kind, h = re.fullmatch(r"([a-z]+)(\d+)", label).groups()
    h = int(h)
    cr = {"short": f["short"], "long": f["long"], "kind": f["kind"]}
    if kind in ("mae", "mfe"):
        return {"module": "ma_cross_quality", "params": {"horizon": h, "mode": kind, "cost_frac": 0.0012, "clip": 8.0, **cr}}
    if kind in ("slf", "mrg"):
        return {"module": "ma_cross_stop_survival",
                "params": {"horizon": h, "sl_mult": f["sl"], "mode": "sl_first" if kind == "slf" else "margin",
                           "tp_mult": f["tp"], **cr}}
    if kind in ("r", "tp", "pct", "to"):
        return {"module": "ma_cross_outcome",
                "params": {"horizon": h, "sl_mult": f["sl"], "tp_mult": f["tp"], "cost_frac": 0.0012,
                           "mode": {"r": "r", "tp": "tp_first", "pct": "pct", "to": "timeout"}[kind], **cr}}
    if kind in ("rp", "fe"):
        return {"module": "ma_cross_path", "params": {"horizon": h, "mode": "regime_persist" if kind == "rp" else "fwd_eff", **cr}}
    raise ValueError(label)


def set_name(p: str, frame: str, label: str, window: str = "2022-2025", cap: int = 14) -> str:
    return f"pp_{p.lower()}_{frame}_{label}" + ("_w24" if window == "2022-2024" else "") + ("" if cap == 14 else f"_c{cap}")


def mode_fl(pairs: list[str], frame_arg: str, labels: list[str], window: str, cap: int, lst: str, write: bool) -> None:
    """`frame_arg` = ch | fa | p3 (каркас, выбранный для фазы 3 у каждой пары: frames[p]['p3'])."""
    (OUT / "fl").mkdir(parents=True, exist_ok=True)
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    frames = load_frames()
    rows = []
    for p in pairs:
        frame = frame_key(frames.get(p, {}), frame_arg)
        if frame not in frames.get(p, {}):
            print(f"{p}: каркаса {frame} нет — пропуск")
            continue
        f = frames[p][frame]
        for lab in labels:
            name = set_name(p, frame, lab, window, cap)
            c = copy.deepcopy(tpl)
            c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
            c["timerange"] = "20220101-20260101" if window == "2022-2025" else "20220101-20250101"
            c["selection"]["final_top_n"] = cap
            if write:
                (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
            rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl" / f"{lst}.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL {lst}: {len(rows)} наборов")


def latest_set(name: str) -> list[str] | None:
    """Последний завершённый отбор лаборатории для конфига `name` → список `%-…`."""
    runs = sorted((ROOT / "analytics/runs/feature_lab").glob(f"*_{name}"))
    for r in reversed(runs):
        pth = r / "selected_features.yaml"
        if pth.exists():
            feats = yaml.safe_load(pth.read_text()).get("features") or []
            if feats:
                return [f"%-{x}" for x in feats]
    return None


def ml_base(p: str, f: dict, name: str) -> dict:
    """ML-конфиг из ZEC-шаблона с каркасом пары (gate/heads заполняет вызывающий)."""
    c = json.loads((CDIR / f"{ML_TEMPLATE}.json").read_text())
    c["bot_name"] = f"MACross-2H-{name}"
    c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT"]
    m = c["macross"]
    m.update({"kind": f["kind"], "short": f["short"], "long": f["long"], "sl_mult": f["sl"], "tp_mult": f["tp"], "max_bars": f["mb"]})
    c["freqai"]["identifier"] = name
    c["freqai"]["model_training_parameters"]["seed"] = 42
    c["freqai"].pop("macross_head_missing_ok", None)
    return c


def set_heads(c: dict, heads: list[str], cols: dict, label_bars: int, head_bars: dict | None = None) -> None:
    m, fq = c["macross"], c["freqai"]
    m["label_bars"] = label_bars
    if head_bars:
        m["head_bars"] = head_bars
    fq["macross_heads"], fq["macross_head_cols"] = heads, cols
    fq["label_period_candles"] = label_bars
    fq.setdefault("feature_parameters", {})["label_period_candles"] = label_bars


def mode_auc(pairs: list[str], frame: str, write: bool) -> None:
    frames = load_frames()
    q, miss = [], []
    for p in pairs:
        if frame not in frames.get(p, {}):
            print(f"{p}: каркаса {frame} нет — пропуск")
            continue
        f = frames[p][frame]
        s6, s12, s24 = (latest_set(set_name(p, frame, x)) for x in ("mae6", "mae12", "slf24"))
        for name, heads, cols, lb, hb in (
                (f"pp0a_{p.lower()}_{frame}_m6s24", ["mae", "sl"], {"&-mae": s6, "&-sl": s24}, 24, {"mae": 6}),
                (f"pp0a_{p.lower()}_{frame}_m12", ["mae"], {"&-mae": s12}, 12, None)):
            if any(v is None for v in cols.values()):
                miss.append(name)
                continue
            c = ml_base(p, f, name)
            c["macross"]["gate"] = "none"
            set_heads(c, heads, cols, lb, hb)
            if write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            q.append(name)
    if write:
        (OUT / "p0").mkdir(parents=True, exist_ok=True)
        (OUT / "p0" / f"auc_{frame}.list").write_text("\n".join(q) + "\n")
    print(f"AUC {frame}: {len(q)} конфигов; без набора: {miss or 'нет'}")


P2_LABELS = ("mae4,mae6,mae8,mae12,mae18,mae24,mae36,slf6,slf12,slf24,slf36,slf48,r12,r24,r36,r48,tp12,tp24,tp36,"
             "pct24,pct36,mfe12,mfe24,mrg24,rp24,fe24")
P3_A = ((4, 6, 8, 12, 18, 24), (10, 20, 30, 40, 50, 60, 70))
P3_B = ((6, 12, 24, 36, 48), (10, 20, 30, 40, 50))
P3_C = ({"r": (12, 24, 36), "tp": (12, 24, 36), "mfe": (12, 24), "pct": (24, 36)}, (25, 50))


def mode_choose(pairs: list[str], write: bool) -> None:
    """Каркас фазы 3 = больший средний AUC (IS, против «стоп раньше тейка» на горизонте сделки) голов mae6/mae12/sl24;
    разница < 0.01 или нет второго каркаса → «чемпион» (правило журнала §9, 24.09 15:20)."""
    import pandas as pd
    A = pd.read_csv(OUT / "p0" / "auc.csv")
    A = A[(A["cfg"] != "cfg") & (A["year"].astype(str) == "IS")].copy()
    A["AUC_stop"] = A["AUC_stop"].astype(float)
    frames = load_frames()
    for p in pairs:
        g = A[A["pair"] == p]
        m = g.groupby("frame")["AUC_stop"].mean()
        pick = "ch"
        if "fa" in m.index and "ch" in m.index and m["fa"] - m["ch"] >= 0.01:
            pick = "fa"
        print(f"{p}: средний AUC IS {m.round(3).to_dict()} → каркас фазы 3 = {pick} {ftag(frames[p][pick])}")
        frames[p]["p3"] = pick
    if write:
        FRAMES.write_text(json.dumps(frames, indent=2, ensure_ascii=False) + "\n")


def base_name(p: str, f: dict) -> str:
    """Контроль без ML той же ячейки — конфиг фазы 1."""
    return f"pp1_{p.lower()}_{ftag(f)}"


def frame_key(fr: dict, which: str) -> str:
    """Ключ каркаса пары: ch | fa | p3 (выбранный по AUC, первый в фазе 3) | other (второй каркас, поправка брифа v2 §10)."""
    if which == "p3":
        return fr.get("p3", "ch")
    if which == "other":
        first = fr.get("p3", "ch")
        return "fa" if first == "ch" else "ch"
    return which


def mode_p3solo(pairs: list[str], write: bool, which: str = "p3", tag: str = "pp3") -> None:
    """Фаза 3, соло-головы A (mae × H × cut), B (sl), C (r / tp / mfe / pct) на каркасе `which` (p3 — первый, other — второй,
    поправка брифа v2 §10), сид 42; у каждого каркаса свои наборы фазы 2 (маска крестов своего каркаса)."""
    (OUT / "p3").mkdir(parents=True, exist_ok=True)
    frames = load_frames()
    q, ctl, miss, par = [], ["cfg,pair,control,block"], [], []
    for p in pairs:
        fr = frame_key(frames[p], which)
        f = frames[p][fr]
        pl = f"{tag}_{p.lower()}"
        # паритет метки и признаков по паре (бриф §4, фаза 2): крест/стоп/тейк/барьер + конфиг для check_lab_engine_parity
        par.append(f"{p}\t{f['short']}/{f['long']}/{f['kind']}\t{f['sl']}\t{f['tp']}\t{f['mb']}\t{pl}_mae12_c40")
        plan = []
        hs, cuts = P3_A
        for h in hs:
            s = latest_set(set_name(p, fr, f"mae{h}"))
            for cut in cuts:
                plan.append(("A", f"{pl}_mae{h}_c{cut}", "score", cut / 100, ["mae", "sl"], {"&-mae": s, "&-sl": s}, h))
        hs, cuts = P3_B
        for h in hs:
            s = latest_set(set_name(p, fr, f"slf{h}"))
            for cut in cuts:
                plan.append(("B", f"{pl}_sl{h}_c{cut}", "slveto", 1 - cut / 100, ["sl"], {"&-sl": s}, h))
        heads, cuts = P3_C
        for hd, hs in heads.items():
            for h in hs:
                s = latest_set(set_name(p, fr, f"{hd}{h}"))
                for cut in cuts:
                    if hd == "pct":
                        plan.append(("C", f"{pl}_pct{h}_c{cut}", "pct", cut / 100, [], {"&-outcome": s}, h))
                    else:
                        plan.append(("C", f"{pl}_{hd}{h}_c{cut}", "score", cut / 100, [hd, "sl"],
                                     {f"&-{hd}": s, "&-sl": s}, h))
        for blk, name, gate, qq, heads_, cols, lb in plan:
            if any(v is None for v in cols.values()):
                miss.append(name)
                continue
            c = ml_base(p, f, name)
            if gate == "pct":                                    # одноголовый режим: метка outcome_pct (как ZEC zs_p)
                c["freqai"].pop("macross_heads", None)
                c["freqai"]["macross_head_cols"] = cols
                c["macross"].pop("gate", None)
                c["macross"]["target"] = "outcome_pct"
                c["macross"]["label_bars"] = lb
                c["freqai"]["label_period_candles"] = lb
                c["freqai"].setdefault("feature_parameters", {})["label_period_candles"] = lb
            else:
                c["macross"]["gate"] = gate
                if gate == "score":
                    c["macross"]["score_lam"] = 0.0
                set_heads(c, heads_, cols, lb)
            c["macross"]["pred_quantile"] = round(qq, 4)
            if write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            q.append(f"{tag.upper()}\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            ctl.append(f"{name},{p},{base_name(p, f)},{blk}-{fr}")
    if write:
        (OUT / "p3" / f"run_queue_{tag}.tsv").write_text("".join(q))
        (OUT / "p3" / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
        (OUT / "p3" / ("parity.tsv" if tag == "pp3" else f"parity_{tag}.tsv")).write_text("\n".join(par) + "\n")
    print(f"{tag} соло ({which}): {len(q)} конфигов × 5 лет = {len(q) * 5} прогонов; без набора: {len(miss)} {miss[:8]}")


import re as _re

SOLO_RE = _re.compile(r"pp3x?_[a-z]+_(mae|sl|r|tp|mfe|pct)(\d+)_c(\d+)$")
# оценки соло-сетки по каркасам: первый (выбранный по AUC, батч pp3) и второй (поправка брифа v2 §10, батч pp3x)
SOLO_EVALS = {"p3": "p3/pp3_eval.csv", "other": "p3/pp3x_eval.csv"}


def ranked(evals: list[str], pair: str) -> "pd.DataFrame":
    """Строки оценки пары (status ok), по убыванию ранга; ранг пересчитан по объединению батчей (формула ZEC)."""
    import pandas as pd
    E = pd.concat([pd.read_csv(OUT / e) for e in evals if (OUT / e).exists()], ignore_index=True)
    E = E[(E["status"] == "ok") & (E["pair"] == pair)].drop_duplicates("cfg").copy()
    E["plc"] = E["placebo_pct"].fillna(0.0)

    def norm(s):
        lo, hi = s.min(), s.max()
        return (s - lo) / (hi - lo) if hi > lo else s * 0 + 0.5
    E["rank_u"] = (norm(E["S_IS"]) + norm(E["PF_min"]) + norm(E["PF_avg"]) + norm(E["plc"])) / 4
    return E.sort_values("rank_u", ascending=False)


def write_batch(tag: str, items: list[tuple], write: bool) -> None:
    """items: (pair, name, cfg_dict, control, block) → конфиги, очередь `run_queue_<tag>.tsv`, контроли `controls_<tag>.csv`."""
    d = OUT / "p3"
    d.mkdir(parents=True, exist_ok=True)
    q, ctl = [], ["cfg,pair,control,block"]
    for p, name, c, control, blk in items:
        c["bot_name"] = f"MACross-2H-{name}"
        c["freqai"]["identifier"] = name
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        q.append(f"{tag.upper()}\tm2h/{name}\t-\tXGBoostMultiMACross\n")
        ctl.append(f"{name},{p},{control},{blk}")
    if write:
        (d / f"run_queue_{tag}.tsv").write_text("".join(q))
        (d / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
    print(f"{tag}: {len(q)} конфигов × 5 лет = {len(q) * 5} прогонов")


def mode_p3b(pairs: list[str], write: bool) -> None:
    """Фаза 3b: D (and_up r|tp × mae, разные горизонты) и E (and2 / score λ / argmax на одном горизонте) — предрегистрация §9 25.09."""
    frames = load_frames()
    items = []
    for p, which in [(p, w) for p in pairs for w in ("p3", "other")]:
        fr = frame_key(frames[p], which)
        f, base = frames[p][fr], base_name(p, frames[p][fr])
        pl = f"{p.lower()}_{fr}"                                   # каркас в имени: pp3b_<пара>_<ch|fa>_…
        if not (OUT / SOLO_EVALS[which]).exists():
            print(f"{p} {fr}: нет {SOLO_EVALS[which]} — пропуск")
            continue
        R = ranked([SOLO_EVALS[which]], p)
        solo = [(r.cfg, *SOLO_RE.search(r.cfg).groups()) for r in R.itertuples() if SOLO_RE.search(r.cfg)]
        st = lambda lab: latest_set(set_name(p, fr, lab))
        rt = [(h, int(H)) for _, h, H, _ in solo if h in ("r", "tp") and int(H) in (24, 36)]
        mh = []
        for _, h, H, _ in solo:
            if h == "mae" and int(H) in (6, 8, 12) and int(H) not in mh:
                mh.append(int(H))
        h1, H1 = rt[0]
        grid = [(mh[0], c1, c2) for c1 in (15, 25, 40, 50) for c2 in (25, 40, 50)]
        if len(mh) > 1:
            grid += [(mh[1], c1, c2) for c1 in (25, 40) for c2 in (25, 40, 50)]
        for hm, c1, c2 in grid:
            name = f"pp3b_{pl}_D_{h1}{H1}c{c1}_m{hm}c{c2}"
            c = ml_base(p, f, name)
            c["macross"].update({"gate": "and_up", "pred_quantile": c1 / 100, "pred_quantile_2": c2 / 100})
            set_heads(c, [h1, "mae"], {f"&-{h1}": st(f"{h1}{H1}"), "&-mae": st(f"mae{hm}")}, H1, {"mae": hm})
            items.append((p, name, c, base, "D"))
        best_mae = next((H, int(cut)) for _, h, H, cut in solo if h == "mae")
        hstar = min((6, 12, 24, 36), key=lambda x: abs(x - int(best_mae[0])))
        for cm in (25, 40):
            for cs in (25, 50):
                name = f"pp3b_{pl}_E_and{hstar}_m{cm}s{cs}"
                c = ml_base(p, f, name)
                c["macross"].update({"gate": "and2", "pred_quantile": cm / 100, "pred_quantile_2": 1 - cs / 100})
                set_heads(c, ["mae", "sl"], {"&-mae": st(f"mae{hstar}"), "&-sl": st(f"slf{hstar}")}, hstar)
                items.append((p, name, c, base, "E"))
        for lam in (0.25, 0.5, 1.0, 2.0, 4.0):
            name = f"pp3b_{pl}_E_sc{hstar}_l{lam:g}_c{best_mae[1]}"
            c = ml_base(p, f, name)
            c["macross"].update({"gate": "score", "pred_quantile": best_mae[1] / 100, "score_lam": lam})
            set_heads(c, ["mae", "sl"], {"&-mae": st(f"mae{hstar}"), "&-sl": st(f"slf{hstar}")}, hstar)
            items.append((p, name, c, base, "E"))
        for qq in (25, 50):
            name = f"pp3b_{pl}_E_argmax24_c{qq}"
            c = ml_base(p, f, name)
            c["macross"].update({"gate": "argmax", "pred_quantile": qq / 100})
            set_heads(c, ["tp", "sl", "to"], {"&-tp": st("tp24"), "&-sl": st("slf24"), "&-to": st("to24")}, 24)
            items.append((p, name, c, base, "E"))
    miss = [n for _, n, c, _, _ in items if any(v is None for v in c["freqai"]["macross_head_cols"].values())]
    if miss:
        print(f"⚠️ без набора {len(miss)}: {miss[:6]} — пропуск")
        items = [it for it in items if it[1] not in miss]
    write_batch("pp3b", items, write)


def mode_p3c(pairs: list[str], write: bool) -> None:
    """Фаза 3c: F (обучение) и G (детекторы) на топ-2 по рангу из соло + D/E (предрегистрация §9 25.09)."""
    items = []
    for p in pairs:
        R = ranked(["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv"], p)   # ранг по обоим каркасам (§10)
        for src in list(R["cfg"].head(2)):
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            base = base_name(p, frame_of(c0))                    # контроль — база каркаса исходного конфига
            short = src
            var = {"w10": ("freqai", {"macross_sample_weight_multiplier": 10}),
                   "w100": ("freqai", {"macross_sample_weight_multiplier": 100}),
                   "tr180": ("freqai", {"train_period_days": 180}), "tr540": ("freqai", {"train_period_days": 540}),
                   "rt14": ("freqai", {"backtest_period_days": 14, "live_retrain_hours": 336}),
                   "ts0": ("split", {"test_size": 0.0}), "emb24": ("split+emb", {"test_size": 0.0}),
                   "natr": ("freqai", {"macross_natr_weight": True}),
                   "k3": ("mtp", {"seed_ensemble_k": 3}), "k5": ("mtp", {"seed_ensemble_k": 5}),
                   "em40": ("emv", 0.4), "em50": ("emv", 0.5), "em60": ("emv", 0.6),
                   "dq67": ("macross", {"dtrend_gate": {"max_q": 0.67}}),
                   "vs67": ("macross", {"vol_state": {"enabled": True, "log_entries": False, "gate_long": 0.67, "gate_short": 0.67}})}
            for tag, (kind, v) in var.items():
                name = f"pp3c_{short}_{tag}"
                c = copy.deepcopy(c0)
                if kind == "freqai":
                    c["freqai"].update(v)
                elif kind in ("split", "split+emb"):
                    c["freqai"].setdefault("data_split_parameters", {}).update(v)
                    if kind == "split+emb":
                        c["freqai"]["macross_embargo_bars"] = 24
                elif kind == "mtp":
                    c["freqai"]["model_training_parameters"].update(v)
                elif kind == "emv":
                    c["macross"]["vol_state"] = {"enabled": True, "log_entries": False}
                    c["macross"]["regime"] = {"enabled": True, "gate_p": v,
                                              "file": f"/freqtrade/user_data/configs/regime2h/{p}_2h_A_d30_Em_volrank.csv"}
                else:
                    c["macross"].update(v)
                items.append((p, name, c, base, "F" if tag in ("w10", "w100", "tr180", "tr540", "rt14", "ts0", "emb24", "natr", "k3", "k5") else "G"))
    write_batch("pp3c", items, write)


def mode_p3d(pairs: list[str], write: bool) -> None:
    """Фаза 3d: сиды 44 / 46 на топ-10 по рангу из соло + D/E + F/G (при ансамбле K сид базы с шагом ≥ K)."""
    items = []
    for p in pairs:
        R = ranked(["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv"], p)
        top = list(R["cfg"].head(10))
        # 28.09: носитель «одноголовый» выбирается по медиане/худшему сиду — нужны ≥ 3 одноголовых кандидата с сидами;
        # одноголовые = соло-сетка pp3 / pp3x; добираем лучшие по тому же рангу, если в топ-10 их меньше трёх
        solo = [c for c in R["cfg"] if c.startswith(("pp3_", "pp3x_"))]
        top += [c for c in solo if c not in top][:max(0, 3 - sum(c in solo for c in top))]
        for src in top:
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            base = base_name(p, frame_of(c0))
            k = int(c0["freqai"]["model_training_parameters"].get("seed_ensemble_k", 1) or 1)
            for s in ((44, 46) if k == 1 else (42 + k, 42 + 2 * k)):
                name = f"pp3d_{src}_s{s}"
                c = copy.deepcopy(c0)
                c["freqai"]["model_training_parameters"]["seed"] = s
                items.append((p, name, c, base, src))
    write_batch("pp3d", items, write)


# ── Фаза 4 (журнал §4): исполнительные слои над носителями. План — `p4/plan.json` (пишет директор после `pp3d`):
#   {"<PAIR>": {"A": {"src": <конфиг-носитель сид 42>, "axes": ["K","S","I","X"]}, "B": {...}}, ...,
#    "combos": {"<PAIR>": {"A": {"S": {...sizing}, "I": {...intra}, "I2": {...intra}, "mb": [длинный, короткий], "X": {...выход}}, "B": {...}}},
#    "seeds": ["pp4b_…", …]}
# A — одноголовый носитель, B — двухголовый. Ось, не давшая эффекта на паре раньше (например K в pp3c), в "axes" не включается
# (бриф §4: ось без эффекта на паре не повторяется в цикле).
P4_WT = [(u, d) for u in (1.25, 1.5, 2.0, 3.0) for d in (0.25, 0.5, 1.0)] + [(0.5, 2.0)]   # сетка 12 + обратная
P4_VOL = [(0.5, 1.0, 2.0), (0.5, 1.0, 1.5), (2.0, 1.0, 0.5), (1.5, 1.0, 0.5), (0.75, 1.0, 1.5), (1.0, 1.0, 2.0)]
P4_NATR = ["median365", "median90", 0.01, 0.02, 0.03, 0.05]
P4_INTRA = ([(k, m, "rate") for k in (0.15, 0.25, 0.35, 0.5, 0.75, 1.0) for m in (0.75, 1.5, 3.0)]
            + [(k, m, "closed_bar") for k in (0.25, 0.5, 1.0) for m in (1.0, 2.0)])
P4_MB = (12, 24, 36, 48, 72, 96, 120)
P4_TT = (0.25, 0.5, 1.0, 1.5, 2.0)
P4_TRC = (1.5, 2.0, 2.5, 3.0, 4.0, 5.0)
P4_BE = [(n, pk) for n in (4, 6, 12, 24) for pk in (0.5, 1.0)]


def p4_plan() -> dict:
    return json.loads((OUT / "p4" / "plan.json").read_text())


def p4_variant(c0: dict, patch: dict) -> dict:
    """Копия носителя с наложенными слоями: sizing / intra / macross-ключи выхода / ансамбль K."""
    c = copy.deepcopy(c0)
    m = c["macross"]
    if "sizing" in patch:
        m["sizing"] = copy.deepcopy(patch["sizing"])
        if "vol" in patch["sizing"]:
            m.setdefault("vol_state", {})["enabled"] = True
            m["vol_state"].setdefault("log_entries", False)
    if "intra" in patch:
        m["intra"] = copy.deepcopy(patch["intra"])
        c["position_adjustment_enable"] = True
    for k, v in patch.get("macross", {}).items():
        m[k] = v
    if "k" in patch:
        c["freqai"]["model_training_parameters"]["seed_ensemble_k"] = patch["k"]
    return c


def mode_p4a(pairs: list[str], write: bool, tag: str = "pp4a") -> None:
    """Фаза 4a: каждая ось слоёв ОТДЕЛЬНО поверх носителя (сид 42): K ансамбль, S сайзинг (N = N носителя),
    I интра, X выходы (тайм-барьер / тейк-трейл / трейл по закрытиям / «пока тренд жив» / брейк-ивен)."""
    plan, items = p4_plan(), []
    for p in pairs:
        for role in ("A", "B"):
            spec = plan.get(p, {}).get(role)
            if not spec:
                continue
            c0 = json.loads((CDIR / f"{spec['src']}.json").read_text())
            base, axes, pl = base_name(p, frame_of(c0)), spec.get("axes", ["K", "S", "I", "X"]), f"pp4a_{p.lower()}_{role}"
            var: list[tuple[str, str, dict]] = []
            if "K" in axes and int(c0["freqai"]["model_training_parameters"].get("seed_ensemble_k", 1) or 1) == 1:
                var += [("K", f"k{k}", {"k": k}) for k in (3, 5)]
            if "S" in axes:
                var += [("S", f"w{u:g}_{d:g}", {"sizing": {"wtrend": {"up": u, "down": d}}}) for u, d in P4_WT]
                var += [("S", f"v{lo:g}_{mi:g}_{hi:g}", {"sizing": {"vol": {"lo": lo, "mid": mi, "hi": hi}}}) for lo, mi, hi in P4_VOL]
                var += [("S", f"n{nt}", {"sizing": {"natr_target": nt}}) for nt in P4_NATR]
            if "I" in axes:
                var += [("I", f"i{k:g}m{m:g}{'r' if t == 'rate' else 'c'}",
                         {"intra": {"enabled": True, "pullback_atr": k, "target_atr": m, "trigger": t}}) for k, m, t in P4_INTRA]
            if "X" in axes:
                var += [("X", f"mb{n}", {"macross": {"max_bars": n}}) for n in P4_MB if n != int(c0["macross"]["max_bars"])]
                var += [("X", f"tt{d:g}", {"macross": {"tp_trail_atr": d}}) for d in P4_TT]
                var += [("X", f"tr{d:g}", {"macross": {"runner_mode": "trailc", "runner_trail_atr": d}}) for d in P4_TRC]
                var += [("X", "th", {"macross": {"runner_mode": "th"}})]
                var += [("X", f"be{n}p{pk:g}", {"macross": {"be12_bars": n, "be12_min_peak_atr": pk}}) for n, pk in P4_BE]
            for blk, vt, patch in var:                            # имя конфига не зависит от разбиения батча по парам
                items.append((p, f"{pl}_{vt}", p4_variant(c0, patch), base, f"{blk}-{role}"))
    write_batch_p4(tag, items, write)


P4_DTREND = [(1.5, 0.5), (2.0, 0.5)]                       # журнал §4: дневной тренд up / down


def mode_p4d(pairs: list[str], write: bool, tag: str = "pp4d") -> None:
    """Фаза 4d (решение пользователя 29.09.2026 09:44, бриф §11 v3): ось сайзинга по ДНЕВНОМУ тренду поверх носителя, сид 42.
    Только на КОПИИ движка `MACrossFreqAI_2h_ds` (оркестратор `orchestrator_m2h_ds.sh`, env STRAT) — ключ `sizing.dtrend`
    исходный движок не знает; остальные батчи фазы 4 — на прежнем движке."""
    plan, items = p4_plan(), []
    for p in pairs:
        for role in ("A", "B"):
            spec = plan.get(p, {}).get(role)
            if not spec:
                continue
            c0 = json.loads((CDIR / f"{spec['src']}.json").read_text())
            base = base_name(p, frame_of(c0))
            for u, d in P4_DTREND:
                c = p4_variant(c0, {"sizing": {"dtrend": {"up": u, "down": d}}})
                items.append((p, f"pp4d_{p.lower()}_{role}_d{u:g}_{d:g}", c, base, f"S-{role}"))
    write_batch_p4(tag, items, write)


def mode_p4b(pairs: list[str], write: bool, tag: str = "pp4b") -> None:
    """Фаза 4b: комбо (≥ 8 на носитель) из лучших точек осей 4a: сайзинг + интра × две глубины барьера ± выход,
    вариант интра с другим триггером, без сайзинга, без интра (журнал §4, как zcb у ZEC)."""
    plan, items = p4_plan(), []
    for p in pairs:
        for role in ("A", "B"):
            spec, cb = plan.get(p, {}).get(role), plan.get("combos", {}).get(p, {}).get(role)
            if not spec or not cb:
                continue
            c0 = json.loads((CDIR / f"{spec['src']}.json").read_text())
            base, (mbl, mbs) = base_name(p, frame_of(c0)), cb["mb"]
            S, I, I2, X = cb.get("S"), cb.get("I"), cb.get("I2"), cb.get("X") or {}
            combos = {"c1": (S, I, mbl, X), "c2": (S, I, mbs, X), "c3": (S, I, mbl, {}), "c4": (S, I, mbs, {}),
                      "c5": (S, I2, mbl, X), "c6": (None, I, mbl, X), "c7": (S, None, mbl, X), "c8": (S, None, mbl, {}),
                      # 01.10.2026: при оси без эффекта (I / S = null) c1–c8 схлопываются до 5–6 — добор до «≥ 8 на носитель»
                      # (журнал §4) точками тех же осей: интра второго триггера на второй глубине барьера и без выхода, без сайзинга на второй
                      "c9": (S, I2, mbs, X), "c10": (S, I2, mbl, {}), "c11": (None, I, mbs, X)}
            seen = set()
            for key, (s, i, mb, x) in combos.items():
                patch = {"macross": {"max_bars": mb, **x}}
                if s:
                    patch["sizing"] = s
                if i:
                    patch["intra"] = i
                sig = json.dumps(patch, sort_keys=True)
                if sig in seen:                                     # совпавшие комбо (например, нет выхода X) не дублируются
                    continue
                seen.add(sig)
                items.append((p, f"pp4b_{p.lower()}_{role}_{key}", p4_variant(c0, patch), base, f"C-{role}"))
    write_batch_p4(tag, items, write)


def mode_p4s(write: bool, tag: str = "pp4s") -> None:
    """Фаза 4s: сиды 44 / 46 для списка `seeds` плана (топ-4 комбо пары); при ансамбле K — 42 + K, 42 + 2K."""
    items = []
    for src in p4_plan().get("seeds", []):
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = c0["exchange"]["pair_whitelist"][0].split("/")[0]
        k = int(c0["freqai"]["model_training_parameters"].get("seed_ensemble_k", 1) or 1)
        for s in ((44, 46) if k == 1 else (42 + k, 42 + 2 * k)):
            c = copy.deepcopy(c0)
            c["freqai"]["model_training_parameters"]["seed"] = s
            items.append((p, f"{src}_s{s}", c, base_name(p, frame_of(c0)), src))
    write_batch_p4(tag, items, write)


# ── Фаза 5 (журнал §4): валидация кандидата. План — `p5/plan.json` (пишет директор):
#   {"holdout_src": [конфиги, под метки голов которых строятся наборы «отбор 2022–2024» (`_w24`)],
#    "holdout": [конфиги → `pp5h_<cfg>`: тот же гейт / слои / сид, колонки голов — наборы `_w24` тех же меток],
#    "baseline": [конфиги → `pp5b_<cfg>`: база без ML (MACrossBaseline_2h) того же каркаса с теми же слоями]}
# Метка головы определяется по совпадению её колонок с набором 2022–2025 каркаса пары (как множество) — наборы не угадываются.
P5_BASE_KEYS = ("max_bars", "runner_mode", "runner_trail_atr", "runner_cap_bars")   # выходы, общие с базой
P5_ML_ONLY = ("tp_trail_atr", "be12_bars", "be12_min_peak_atr")                    # в MACrossBaseline_2h нет (тейк-трейл, брейк-ивен в ATR)


def p5_plan() -> dict:
    return json.loads((OUT / "p5" / "plan.json").read_text())


def pair_of(c: dict) -> str:
    return c["exchange"]["pair_whitelist"][0].split("/")[0]


def frame_key_of(p: str, c0: dict) -> str:
    """Ключ каркаса пары (ch | fa) по кресту / стопу / тейку конфига; барьер не сравнивается (слои фазы 4 его меняют)."""
    f = frame_of(c0)
    for k, v in load_frames().get(p, {}).items():
        if isinstance(v, dict) and v["kind"] == f["kind"] and all(float(v[x]) == float(f[x]) for x in ("short", "long", "sl", "tp")):
            return k
    raise ValueError(f"{p}: каркас {f} не найден в frames.json")


def head_label(p: str, fk: str, cols: list[str]) -> str:
    """Метка набора головы: набор 2022–2025 (ёмкость 14) каркаса `fk`, совпадающий с колонками головы как множество."""
    import re
    pre, hits = f"pp_{p.lower()}_{fk}_", []
    for y in sorted(FL_DIR.glob(f"{pre}*.yaml")):
        lab = y.stem[len(pre):]
        if not re.fullmatch(r"[a-z]+\d+", lab):                  # без `_w24` / `_c<ёмкость>`
            continue
        s = latest_set(y.stem)
        if s and set(s) == set(cols):
            hits.append(lab)
    if len(hits) != 1:
        raise ValueError(f"{p} {fk}: набор головы не определён однозначно — совпадения {hits}")
    return hits[0]


def mode_p5fl(write: bool) -> None:
    """Фаза 5, hold-out: YAML лаборатории `pp_<пара>_<каркас>_<метка>_w24` — копия YAML набора 2022–2025 той же метки, окно
    отбора 20220101–20250101 (2025 вне отбора); список `fl/fl_p5h.tsv`."""
    need: dict[tuple[str, str], set[str]] = {}
    for src in p5_plan().get("holdout_src", []):
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        fk = frame_key_of(p, c0)
        for col, cols in c0["freqai"]["macross_head_cols"].items():
            lab = head_label(p, fk, cols)
            need.setdefault((p, fk), set()).add(lab)
            print(f"{src}: {col} → {lab} ({fk})")
    frames, rows = load_frames(), []
    for (p, fk), labs in sorted(need.items()):
        f = frames[p][fk]
        for lab in sorted(labs):
            src_y, name = set_name(p, fk, lab), set_name(p, fk, lab, "2022-2024")
            c = yaml.safe_load((FL_DIR / f"{src_y}.yaml").read_text())
            c["name"], c["timerange"] = name, "20220101-20250101"
            if write:
                (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
            rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl").mkdir(parents=True, exist_ok=True)
        (OUT / "fl" / "fl_p5h.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL fl_p5h: {len(rows)} наборов")


def mode_p5(write: bool, tag: str = "pp5") -> None:
    """Фаза 5: hold-out (`pp5h_*`, ML с наборами `_w24`) и база без ML с теми же слоями (`pp5b_*`, MACrossBaseline_2h)."""
    plan, frames, items = p5_plan(), load_frames(), []
    for src in plan.get("holdout", []):
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        fk = frame_key_of(p, c0)
        c, cols = copy.deepcopy(c0), {}
        for col, cl in c0["freqai"]["macross_head_cols"].items():
            nm = set_name(p, fk, head_label(p, fk, cl), "2022-2024")
            s = latest_set(nm)
            if not s:
                raise ValueError(f"{src}: нет набора {nm} — сначала --mode p5fl и лаборатория")
            cols[col] = s
        c["freqai"]["macross_head_cols"] = cols
        items.append((p, f"pp5h_{src}", c, base_name(p, frames[p][fk]), f"H-{src}", "XGBoostMultiMACross"))
    for src in plan.get("baseline", []):
        p, bn, c, dropped = base_with_layers(src, frames)
        items.append((p, f"pp5b_{src}", c, bn, "BL-" + ("без_" + "_".join(dropped) if dropped else "все_слои"), "base"))
    write_batch_p5(tag, items, write)


def base_with_layers(src: str, frames: dict) -> tuple[str, str, dict, list[str]]:
    """База без ML (конфиг фазы 1 каркаса пары) + слои конфига `src`: барьер, сайзинг, интра, vol_state, трейл / «пока тренд жив».
    → (пара, имя базы-контроля, конфиг, слои ML-движка, которых в базе нет)."""
    c0 = json.loads((CDIR / f"{src}.json").read_text())
    p = pair_of(c0)
    bn = base_name(p, frames[p][frame_key_of(p, c0)])
    c, m0 = json.loads((CDIR / f"{bn}.json").read_text()), c0["macross"]
    m = c["macross"]
    for k in P5_BASE_KEYS:
        if k in m0:
            m[k] = m0[k]
    for k in ("sizing", "intra", "vol_state"):
        if k in m0:
            m[k] = copy.deepcopy(m0[k])
    if (m0.get("intra") or {}).get("enabled"):
        c["position_adjustment_enable"] = True
    c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), int(c0.get("startup_candle_count", 0)))
    return p, bn, c, [k for k in P5_ML_ONLY if m0.get(k)]


# ── Добор эшелона 1, блок G0 (бриф §12.3 v4, 02.10.2026): фильтры состояния рынка на базе БЕЗ ML (MACrossBaseline_2h, прежний каталог).
#   A: база «чемпион» пары + фильтр (5 × 6 = 30); B: база с теми же слоями для комбо, у которых её нет (5); C: фильтры поверх базы со слоями лучших
#   по деньгам комбо 6 пар (≤ 30; фильтр, совпадающий со слоями комбо, не дублируется). Ключи — как блок G фазы 3c (`mode_p3c`).
G0_FILTERS = ("vs67", "dq67", "em40", "em50", "em60")
G0_LAYER_NEW = ("pp4b_band_B_c7", "pp4b_band_B_c1", "pp4b_near_B_c6", "pp4b_dot_B_c4", "pp4b_bch_B_c9")
G0_LAYER_FILT = ("pp4b_iota_A_c5", "pp4b_hbar_B_c5", "pp4b_band_B_c7", "pp4b_near_B_c6", "pp4b_dot_B_c4", "pp4b_bch_B_c9")


def add_filter(c: dict, p: str, tag: str) -> dict:
    """Фильтр состояния поверх конфига (слияние: существующие поля vol_state — гейт, сайзинг по воле — сохраняются)."""
    c = copy.deepcopy(c)
    m = c["macross"]
    vs = dict(m.get("vol_state") or {})
    if tag == "vs67":
        vs.update({"enabled": True, "log_entries": False, "gate_long": 0.67, "gate_short": 0.67})
        m["vol_state"] = vs
    elif tag == "dq67":
        m["dtrend_gate"] = {"max_q": 0.67}
    else:                                                       # em40 / em50 / em60 — EmV-детектор режима (нужен vol_state.enabled)
        vs.update({"enabled": True})
        vs.setdefault("log_entries", False)
        m["vol_state"] = vs
        m["regime"] = {"enabled": True, "gate_p": int(tag[2:]) / 100,
                       "file": f"/freqtrade/user_data/configs/regime2h/{p}_2h_A_d30_Em_volrank.csv"}
    c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)   # окно vol_rank 365 дн (≥ 2300 баров)
    return c


def mode_g0(write: bool, tag: str = "pg0") -> None:
    frames, items = load_frames(), []
    for p in ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND"):
        bn = base_name(p, frames[p]["ch"])
        c0 = json.loads((CDIR / f"{bn}.json").read_text())
        for f in G0_FILTERS:
            items.append((p, f"pg0_{p.lower()}_base_{f}", add_filter(c0, p, f), bn, f"GA-{f}", "base"))
    for src in G0_LAYER_NEW:
        p, bn, c, dropped = base_with_layers(src, frames)
        items.append((p, f"pp5b_{src}", c, bn, "BL-" + ("без_" + "_".join(dropped) if dropped else "все_слои"), "base"))
    for src in G0_LAYER_FILT:
        p, bn, c, _ = base_with_layers(src, frames)
        sig0 = json.dumps(c["macross"], sort_keys=True)
        for f in G0_FILTERS:
            cf = add_filter(c, p, f)
            if json.dumps(cf["macross"], sort_keys=True) == sig0:      # фильтр уже входит в слои (NEAR: vol_state 0.67)
                print(f"{src} + {f}: совпадает с базой со слоями — пропуск")
                continue
            items.append((p, f"pg0L_{src[len('pp4b_'):]}_{f}", cf, bn, f"GC-{f}", "base"))
    write_batch_p5(tag, items, write, sub="g0")


# ── Добор эшелона 1, блок X6 (бриф §12.4 v4): выход «закрытие цены за EMA N против позиции 3 закрытых бара подряд → выход по открытию следующего»
#   (ZEC, MLExit §17.3 / §17.9). Только движок-копия `strategies_macross2h_x6/` (оркестратор `orchestrator_m2h_x6.sh`; регрессия 5 эталонов до батча).
#   X6a — база «чемпион» + правило, N {20, длинная средняя каркаса} × {с тейком, без тейка — `maturn` solo act 99, шаблон `notp` MLExit};
#   X6b — лучшие по деньгам комбо 6 пар: выход комбо (тейк-трейл / трейл по закрытиям / runner_cap) заменён правилом, тейк — как у носителя,
#   сайзинг / докупка / барьер / фильтры сохраняются; N {20, длинная}. Совпадающие N (длинная = 20) не дублируются.
X6_COMBOS = ("pp4b_iota_A_c5", "pp4b_hbar_B_c5", "pp4b_band_B_c7", "pp4b_near_B_c6", "pp4b_dot_B_c4", "pp4b_bch_B_c9")


def exit_rule(n: int) -> dict:
    return {"event": "px_ema", "mode": "xexit", "n": int(n), "confirm": "bars", "confirm_bars": 3}


def mode_x6(write: bool, tag: str = "px6") -> None:
    frames, items = load_frames(), []
    for p in ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND"):
        f = frames[p]["ch"]
        bn = base_name(p, f)
        c0 = json.loads((CDIR / f"{bn}.json").read_text())
        for n in sorted({20, int(f["long"])}):
            for keep_tp in (True, False):
                c = copy.deepcopy(c0)
                c["macross"]["exit_cross"] = exit_rule(n)
                if not keep_tp:
                    c["macross"]["maturn"] = {"mode": "solo", "act": 99}
                sfx = "" if keep_tp else "_nt"
                items.append((p, f"px6a_{p.lower()}_n{n}{sfx}", c, bn, f"X6a-n{n}{sfx}", "base"))
    for src in X6_COMBOS:
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        f = frames[p][frame_key_of(p, c0)]
        for n in sorted({20, int(f["long"])}):
            c = copy.deepcopy(c0)
            m = c["macross"]
            for k in ("tp_trail_atr", "runner_mode", "runner_trail_atr", "runner_cap_bars"):
                m.pop(k, None)
            m["exit_cross"] = exit_rule(n)
            items.append((p, f"px6b_{src[len('pp4b_'):]}_n{n}", c, base_name(p, f), f"X6b-n{n}", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="x6")


# ── Добор эшелона 1, блок U (бриф §12.5 v4): унификация конвейера на 7 парах (6 + ZEC), прежний движок.
#   U1 — одна конструкция целиком: K-ZEC-A (= `zcb_A_k4`, крест ema 5/20 стоп 3 тейк 6, and_up r H24 c25 + mae H12 c40, нед. 2.0/0.5, докупка rate 0.35/2.0,
#   барьер 72) и K-HBAR-B (= `pp4b_hbar_B_c5`, ema 20/100 2/6, and_up r H36 c50 + mae H12 c25, нед. 2.0/0.25, rate 0.15/1.5, барьер 72, trailc 4);
#   признаки — ПЕРЕОТБОР для каждой пары под метки конструкции на маске ЕЁ креста и ЕЁ стопа / тейка (каркасы `kza` / `khb`); контроль — база той же
#   конструкции без ML с теми же слоями (`pu1b_*`) и база пары. U2 — свой каркас «чемпион» + фиксированные ML-схема (S1 / S2) и слои (L1 / L2);
#   наборы — существующие фазы 2 каркаса «чемпион» (ZEC — наборы трека ZEC, r36 — новый отбор).
U_PAIRS = ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND", "ZEC")
U_FRAMES = {"kza": {"kind": "ema", "short": 5, "long": 20, "sl": 3.0, "tp": 6.0, "mb": 72},
            "khb": {"kind": "ema", "short": 20, "long": 100, "sl": 2.0, "tp": 6.0, "mb": 72}}
U_LABELS = {"kza": ("r24", "mae12"), "khb": ("r36", "mae12")}
U_TEMPLATE = {"kza": "zcb_A_k4", "khb": "pp4b_hbar_B_c5"}
U_HAVE = {("ZEC", "kza"), ("HBAR", "khb")}                       # конструкция на своей паре уже посчитана
# готовые наборы, совпадающие с нужными (пара, каркас, метка): трек ZEC и каркас «чемпион» HBAR = K-HBAR-B
U_SETS = {("ZEC", "kza", "r24"): "zec6_e520_r_h24", ("ZEC", "kza", "mae12"): "zec4_e520_mae_h12",
          ("HBAR", "khb", "r36"): "pp_hbar_ch_r36", ("HBAR", "khb", "mae12"): "pp_hbar_ch_mae12"}
U2_S = {"s1": {"gate": "and_up", "label_bars": 24, "pred_quantile": 0.25, "pred_quantile_2": 0.4, "r": "r24"},
        "s2": {"gate": "and_up", "label_bars": 36, "pred_quantile": 0.5, "pred_quantile_2": 0.25, "r": "r36"}}
U2_L = {"l1": {"sizing": {"wtrend": {"up": 2.0, "down": 0.5}}, "intra": {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0, "trigger": "rate"},
               "max_bars": 72},
        "l2": {"sizing": {"wtrend": {"up": 2.0, "down": 0.25}}, "intra": {"enabled": True, "pullback_atr": 0.15, "target_atr": 1.5, "trigger": "rate"},
               "max_bars": 72, "runner_mode": "trailc", "runner_trail_atr": 4.0}}


def u_frame(p: str) -> dict:
    """Каркас «чемпион» пары для U2 (ZEC — e5/20 3/6, как трек ZEC)."""
    return U_FRAMES["kza"] if p == "ZEC" else load_frames()[p]["ch"]


def u_set(p: str, fk: str, lab: str) -> str:
    return U_SETS.get((p, fk, lab), f"pp_{p.lower()}_{fk}_{lab}")


def mode_u1fl(write: bool) -> None:
    """YAML лаборатории под метки U1 (`pp_<пара>_kza|khb_<метка>`, окно 2022–2025, ёмкость 14) + ZEC r36 на e5/20 3/6 для U2 → `fl/fl_u1.tsv`."""
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    need = [(p, fk, lab) for fk in ("kza", "khb") for p in U_PAIRS if (p, fk) not in U_HAVE for lab in U_LABELS[fk]]
    need.append(("ZEC", "kza", "r36"))
    rows = []
    for p, fk, lab in need:
        if (p, fk, lab) in U_SETS:
            continue
        f, name = U_FRAMES[fk], u_set(p, fk, lab)
        c = copy.deepcopy(tpl)
        c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
        c["timerange"] = "20220101-20260101"
        c["selection"]["final_top_n"] = 14
        if write:
            (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl").mkdir(parents=True, exist_ok=True)
        (OUT / "fl" / "fl_u1.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL fl_u1: {len(rows)} наборов")


def u_base(p: str, fr: dict, layers: dict) -> dict:
    """База без ML (MACrossBaseline_2h) на каркасе `fr` с теми же слоями: шаблон — база «чемпион» пары (ZEC — `z1_zec_e520_s3_h36`)."""
    tpl = "z1_zec_e520_s3_h36" if p == "ZEC" else base_name(p, load_frames()[p]["ch"])
    c = json.loads((CDIR / f"{tpl}.json").read_text())
    c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT"]
    m = c["macross"]
    m.update({"kind": fr["kind"], "short": fr["short"], "long": fr["long"], "sl_mult": fr["sl"], "tp_mult": fr["tp"], "max_bars": fr["mb"]})
    for k in ("sizing", "intra", "runner_mode", "runner_trail_atr", "max_bars"):
        if k in layers:
            m[k] = copy.deepcopy(layers[k])
    if (layers.get("intra") or {}).get("enabled"):
        c["position_adjustment_enable"] = True
    c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)
    return c


def u_ml(tpl: str, p: str, cols: dict[str, list[str]]) -> dict:
    c = json.loads((CDIR / f"{tpl}.json").read_text())
    c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT"]
    c["freqai"]["macross_head_cols"] = cols
    return c


def need_set(name: str) -> list[str]:
    s = latest_set(name)
    if not s:
        raise ValueError(f"нет набора {name} — сначала --mode u1fl и лаборатория")
    return s


def mode_u1(write: bool, tag: str = "pu1") -> None:
    write_batch_p5(tag, u1_items(), write, sub="u")


def mode_u2(write: bool, tag: str = "pu2") -> None:
    write_batch_p5(tag, u2_items(), write, sub="u")


# 02.10.2026 16:40: паритет меток K-HBAR-B у BCH (H 12 / 36) и NEAR (H 36) — «= (NaN хвоста/прогрева)», не «бит-в-бит» → ML-конфиги исключены из батча `pu`
# до решения пользователя (бриф §4 / §5); базы той же конструкции остаются.
U_EXCLUDE = {"pu1_bch_khb", "pu1_near_khb"}


def mode_u(write: bool, tag: str = "pu") -> None:
    """U1 + U2 одной очередью (бриф §12.6), без конфигов `U_EXCLUDE`."""
    items = [it for it in u1_items() + u2_items() if it[1] not in U_EXCLUDE]
    write_batch_p5(tag, items, write, sub="u")


def mode_us(write: bool, tag: str = "pus") -> None:
    """Сиды 44 / 46 для ML-конфигов из `u/seeds.json` (пишет директор после свода U: пары, принявшие U1; конвейеры U2, принятые ≥ 4 парами из 7)."""
    items = []
    for src in json.loads((OUT / "u" / "seeds.json").read_text()):
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        for s in (44, 46):
            c = copy.deepcopy(c0)
            c["freqai"]["model_training_parameters"]["seed"] = s
            p = pair_of(c0)
            ctl = "z1_zec_e520_s3_h36" if p == "ZEC" else base_name(p, load_frames()[p]["ch"])
            items.append((p, f"{src}_s{s}", c, ctl, f"S-{src}", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="u")


def u1_items() -> list[tuple]:
    items = []
    for fk in ("kza", "khb"):
        tpl = U_TEMPLATE[fk]
        m0 = json.loads((CDIR / f"{tpl}.json").read_text())["macross"]
        lay = {k: m0[k] for k in ("sizing", "intra", "runner_mode", "runner_trail_atr", "max_bars") if k in m0}
        for p in U_PAIRS:
            if (p, fk) in U_HAVE:
                continue
            rl, ml = U_LABELS[fk]
            cols = {"&-r": need_set(u_set(p, fk, rl)), "&-mae": need_set(u_set(p, fk, ml))}
            ctl = "z1_zec_e520_s3_h36" if p == "ZEC" else base_name(p, load_frames()[p]["ch"])
            items.append((p, f"pu1_{p.lower()}_{fk}", u_ml(tpl, p, cols), ctl, f"U1-{fk}", "XGBoostMultiMACross"))
            items.append((p, f"pu1b_{p.lower()}_{fk}", u_base(p, U_FRAMES[fk], lay), ctl, f"U1b-{fk}", "base"))
    return items


def u2_items() -> list[tuple]:
    items = []
    for p in U_PAIRS:
        fr = u_frame(p)
        fk = "kza" if p == "ZEC" else "ch"
        ctl = "z1_zec_e520_s3_h36" if p == "ZEC" else base_name(p, fr)
        for sk, s in U2_S.items():
            rlab = s["r"]
            rname = u_set(p, "kza", rlab) if p == "ZEC" else f"pp_{p.lower()}_ch_{rlab}"
            mname = u_set(p, "kza", "mae12") if p == "ZEC" else f"pp_{p.lower()}_ch_mae12"
            cols = {"&-r": need_set(rname), "&-mae": need_set(mname)}
            for lk, lay in U2_L.items():
                if (p, sk, lk) in (("ZEC", "s1", "l1"), ("HBAR", "s2", "l2")):   # = zcb_A_k4 / pp4b_hbar_B_c5
                    continue
                c = u_ml("zcb_A_k4", p, cols)
                m = c["macross"]
                for k in ("sizing", "intra", "runner_mode", "runner_trail_atr", "tp_trail_atr"):
                    m.pop(k, None)
                m.update({"kind": fr["kind"], "short": fr["short"], "long": fr["long"], "sl_mult": fr["sl"], "tp_mult": fr["tp"],
                          "gate": s["gate"], "label_bars": s["label_bars"], "pred_quantile": s["pred_quantile"],
                          "pred_quantile_2": s["pred_quantile_2"], "head_bars": {"mae": 12}})
                m.update(copy.deepcopy(lay))
                c["freqai"]["label_period_candles"] = s["label_bars"]
                c["freqai"].setdefault("feature_parameters", {})["label_period_candles"] = s["label_bars"]
                items.append((p, f"pu2_{p.lower()}_{sk}{lk}", c, ctl, f"U2-{sk}{lk}", "XGBoostMultiMACross"))
    return items


# ── Добор 2 эшелона 1 (бриф §13 v5, 03.10.2026): правило X7 — обратный крест СОБСТВЕННЫХ средних каркаса с подтверждением k
#   (`exit_cross {"event": "ema_rev", "mode": "xexit", "confirm_bars": k}`; движок-копия x6). X7a — база «чемпион» × k {1, 3} × {тейк, без тейка} + буквальное правило ZEC
#   `x_ema 5/20` k 3 × {тейк, без}; X7b — k 3 ДОБАВЛЕНО к комбо без трейла (i) и ВМЕСТО трейла (ii); (д) — `px_ema` k 3 N {20, длинная} добавлено к комбо без трейла
#   + сиды 44 / 46 DOT `B_c4` + EMA50 (`px6b_dot_B_c4_n50`); (а) — DOT база со слоями + EmV p45 / p55, `B_c3` + p50; (б) — `dq67` поверх ML-комбо DOT / NEAR (прежний каталог).
X7_ADD = ("pp4b_iota_B_c3", "pp4b_dot_B_c3", "pp4b_dot_B_c4", "pp4b_near_B_c3", "pp4b_bch_B_c10", "pp4b_band_B_c3")
X7_REP = ("pp4b_iota_A_c5", "pp4b_hbar_B_c5", "pp4b_band_B_c7", "pp4b_near_B_c6", "pp4b_bch_B_c9")
XD_ADD = ("pp4b_iota_B_c3", "pp4b_dot_B_c3", "pp4b_near_B_c3", "pp4b_bch_B_c10", "pp4b_band_B_c3")
G1_DQ = ("pp4b_dot_B_c4", "pp4b_dot_B_c3", "pp4b_near_B_c6", "pp4b_near_B_c3")
TRAIL_KEYS = ("tp_trail_atr", "runner_mode", "runner_trail_atr", "runner_cap_bars")


def rule_rev(k: int) -> dict:
    return {"event": "ema_rev", "mode": "xexit", "confirm_bars": int(k)}


def rule_x520() -> dict:
    return {"event": "x_ema", "mode": "xexit", "a": 5, "b": 20, "confirm": "bars", "confirm_bars": 3}


def mode_x7a(write: bool, tag: str = "px7a") -> None:
    frames, items = load_frames(), []
    for p in ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND"):
        bn = base_name(p, frames[p]["ch"])
        c0 = json.loads((CDIR / f"{bn}.json").read_text())
        for code, rule in (("k1", rule_rev(1)), ("k3", rule_rev(3)), ("x520", rule_x520())):
            for keep_tp in (True, False):
                c = copy.deepcopy(c0)
                c["macross"]["exit_cross"] = copy.deepcopy(rule)
                if not keep_tp:
                    c["macross"]["maturn"] = {"mode": "solo", "act": 99}
                sfx = "" if keep_tp else "_nt"
                items.append((p, f"px7a_{p.lower()}_{code}{sfx}", c, bn, f"X7a-{code}{sfx}", "base"))
    write_batch_p5(tag, items, write, sub="x7")


def mode_x7m(write: bool, tag: str = "px7m") -> None:
    """ML-очередь на движке x6: X7b (i) добавлено / (ii) вместо трейла, (д) px_ema добавлено, сиды DOT `B_c4` + EMA50."""
    frames, items = load_frames(), []
    for src, how in [(s, "add") for s in X7_ADD] + [(s, "rep") for s in X7_REP]:
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        c = copy.deepcopy(c0)
        if how == "rep":
            for k in TRAIL_KEYS:
                c["macross"].pop(k, None)
        elif any(c0["macross"].get(k) for k in TRAIL_KEYS):
            raise ValueError(f"{src}: у комбо есть трейл — «добавлено» требует комбо без трейла")
        c["macross"]["exit_cross"] = rule_rev(3)
        items.append((p, f"px7b_{src[len('pp4b_'):]}_{how}", c, base_name(p, frames[p]["ch"]), f"X7b-{how}", "XGBoostMultiMACross"))
    for src in XD_ADD:
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        f = frames[p][frame_key_of(p, c0)]
        for n in sorted({20, int(f["long"])}):
            c = copy.deepcopy(c0)
            c["macross"]["exit_cross"] = exit_rule(n)
            items.append((p, f"px7d_{src[len('pp4b_'):]}_n{n}", c, base_name(p, f), f"X7d-n{n}", "XGBoostMultiMACross"))
    c0 = json.loads((CDIR / "px6b_dot_B_c4_n50.json").read_text())
    for s in (44, 46):
        c = copy.deepcopy(c0)
        c["freqai"]["model_training_parameters"]["seed"] = s
        items.append(("DOT", f"px6b_dot_B_c4_n50_s{s}", c, base_name("DOT", frames["DOT"]["ch"]), "S-px6b_dot_B_c4_n50", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="x7")


def mode_g1(write: bool, tag: str = "pg1") -> None:
    """Прежний движок: (а) DOT база со слоями + EmV p45 / p55 (`B_c4`), p50 (`B_c3`); (б) `dq67` поверх ML-комбо DOT / NEAR."""
    frames, items = load_frames(), []
    for src, f in (("pp4b_dot_B_c4", "em45"), ("pp4b_dot_B_c4", "em55"), ("pp4b_dot_B_c3", "em50")):
        p, bn, c, _ = base_with_layers(src, frames)
        items.append((p, f"pg1L_{src[len('pp4b_'):]}_{f}", add_filter(c, p, f), bn, f"G1a-{f}", "base"))
    for src in G1_DQ:
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        items.append((p, f"pg1M_{src[len('pp4b_'):]}_dq67", add_filter(c0, p, "dq67"), base_name(p, frames[p]["ch"]), "G1b-dq67", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="g1")


def mode_s2(write: bool, tag: str, sub: str) -> None:
    """Сиды добора 2 (§13.1): ML-конфиги из `<sub>/seeds_<tag>.json` (директор пишет после разбора: выше контроля по экв. деньгам И PF мин);
    сиды 44 / 46, при ансамбле K — 42 + K, 42 + 2K. Очередь в `<sub>/` — движок тот же, что у исходного батча (x7 → копия x6, g1 → прежний)."""
    frames, items = load_frames(), []
    for src in json.loads((OUT / sub / f"seeds_{tag}.json").read_text()):
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        k = int(c0["freqai"]["model_training_parameters"].get("seed_ensemble_k", 1) or 1)
        for s in ((44, 46) if k == 1 else (42 + k, 42 + 2 * k)):
            c = copy.deepcopy(c0)
            c["freqai"]["model_training_parameters"]["seed"] = s
            items.append((p, f"{src}_s{s}", c, base_name(p, frames[p]["ch"]), f"S-{src}", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub=sub)


# ── Блок X8 (бриф §14 v6, 03.10.2026): вся семья выходов на пересечении из MLExit ZEC (x12 / x13) на парах, движок-копия x6.
#   X8a — носители без слоёв × 9 режимов (ema_rev × {xexit k0, xexit_ml k0, xexit_ml k3, flip, flip_next, fc_exit, fc_hold}, px_slow / px_fast xexit k0);
#   плацебо К3 для xexit_ml (pmode exit / flip, доля из `x8/placebo_share.json`); X8b — xexit_ml k0 / k3 поверх 6 комбо со слоями; X8c — база
#   «чемпион» + ema_rev xexit k0 ± тейк; дым — fc_exit на каждый тип гейта + flip + flip_next, только 2025.
#   Стекинг (`position_stacking: true`, `max_open_trades: 2`) — только flip / fc_* / плацебо переворота, как в MLExit x12 (`_mx_p12_gen.py`).
X8_CARRIERS = {"IOTA": "pp3_iota_sl24_c30", "HBAR": "pp3b_hbar_ch_D_r36c50_m12c25", "BCH": "pp3b_bch_ch_E_argmax24_c50",
               "DOT": "pp3c_pp3b_dot_ch_D_tp36c40_m12c25_tr540", "NEAR": "pp3c_pp3b_near_ch_D_r24c25_m12c50_vs67",
               "BAND": "pp3b_band_ch_D_r24c25_m6c25"}
X8_COMBOS = ("pp4b_iota_A_c5", "pp4b_hbar_B_c5", "pp4b_band_B_c7", "pp4b_near_B_c6", "pp4b_dot_B_c4", "pp4b_bch_B_c9")
# код варианта → (событие, режим, k); fc_* требуют силы `xc_strength`
X8_VARS = {"er_xexit": ("ema_rev", "xexit", 0), "er_mlk0": ("ema_rev", "xexit_ml", 0), "er_mlk3": ("ema_rev", "xexit_ml", 3),
           "er_flip": ("ema_rev", "flip", 0), "er_flipn": ("ema_rev", "flip_next", 0), "er_fcexit": ("ema_rev", "fc_exit", 0),
           "er_fchold": ("ema_rev", "fc_hold", 0), "ps_xexit": ("px_slow", "xexit", 0), "pf_xexit": ("px_fast", "xexit", 0)}
X8_STACK = ("flip", "fc_exit", "fc_hold")
# гейты, у которых сила на кресте не определена / ошибочна (по итогу дыма, журнал §9): у них fc_* не считаются.
# slveto: гейт пропускает при `sl` НИЖЕ порога ⇒ сила (перцентиль − q) у прошедшего сигнала < 0, fc_* переворачивает на более слабом сигнале (дым px8d 03.10)
X8_NO_STRENGTH_GATES: tuple[str, ...] = ("slveto",)


def x8_cfg(c0: dict, sec: dict) -> dict:
    """Копия конфига с правилом `macross.exit_cross`; стекинг — для переворота (flip / fc_* / placebo flip)."""
    c = copy.deepcopy(c0)
    c["macross"]["exit_cross"] = copy.deepcopy(sec)
    if sec["mode"] in X8_STACK or (sec["mode"] == "placebo" and sec.get("pmode") == "flip"):
        c["position_stacking"] = True
        c["max_open_trades"] = 2
    return c


def x8_sec(code: str) -> dict:
    ev, mode, k = X8_VARS[code]
    sec = {"event": ev, "mode": mode}
    if k:
        sec["confirm_bars"] = k
    return sec


def x8a_items(codes: tuple[str, ...] = tuple(X8_VARS), pairs: tuple[str, ...] = tuple(X8_CARRIERS)) -> list[tuple]:
    items = []
    for p in pairs:
        src = X8_CARRIERS[p]
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        for code in codes:
            if X8_VARS[code][1] in ("fc_exit", "fc_hold") and c0["macross"].get("gate") in X8_NO_STRENGTH_GATES:
                continue
            items.append((p, f"px8a_{p.lower()}_{code}", x8_cfg(c0, x8_sec(code)), src, f"X8a-{code}", "XGBoostMultiMACross"))
    return items


def mode_x8d(write: bool, tag: str = "px8d") -> None:
    """Дым X8 (бриф §14.1): fc_exit на slveto (IOTA), and_up (HBAR), and_up + vol_state (NEAR), argmax (BCH) + flip (HBAR) + flip_next (DOT); 2025."""
    items = []
    for p, code in (("IOTA", "er_fcexit"), ("HBAR", "er_fcexit"), ("NEAR", "er_fcexit"), ("BCH", "er_fcexit"), ("HBAR", "er_flip"), ("DOT", "er_flipn")):
        c0 = json.loads((CDIR / f"{X8_CARRIERS[p]}.json").read_text())
        items.append((p, f"px8d_{p.lower()}_{code}", x8_cfg(c0, x8_sec(code)), X8_CARRIERS[p], f"X8d-{code}", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="x8")


def mode_x8m(write: bool, tag: str = "px8m") -> None:
    """Основная очередь X8: X8a (носители × 9 режимов, без fc_* у гейтов X8_NO_STRENGTH_GATES) + X8b (xexit_ml k0 / k3 на 6 комбо) + X8c (база + xexit k0 ± тейк)."""
    frames, items = load_frames(), x8a_items()
    for src in X8_COMBOS:
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        p = pair_of(c0)
        for code in ("er_mlk0", "er_mlk3"):
            items.append((p, f"px8b_{src[len('pp4b_'):]}_{code}", x8_cfg(c0, x8_sec(code)), src, f"X8b-{code}", "XGBoostMultiMACross"))
    for p in ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND"):
        bn = base_name(p, frames[p]["ch"])
        c0 = json.loads((CDIR / f"{bn}.json").read_text())
        for keep_tp in (True, False):
            c = x8_cfg(c0, x8_sec("er_xexit"))
            if not keep_tp:
                c["macross"]["maturn"] = {"mode": "solo", "act": 99}
            sfx = "" if keep_tp else "_nt"
            items.append((p, f"px8c_{p.lower()}_k0{sfx}", c, bn, f"X8c-k0{sfx}", "base"))
    write_batch_p5(tag, items, write, sub="x8")


def mode_x8p(write: bool, tag: str = "px8p") -> None:
    """Плацебо К3 для xexit_ml (бриф §14.1): pmode exit / flip, `share` = N `xc_exit_ml` ÷ N `xc_exit` носителя по IS (`x8/placebo_share.json`), сид 1."""
    shares = json.loads((OUT / "x8" / "placebo_share.json").read_text())
    items = []
    for p, src in X8_CARRIERS.items():
        c0 = json.loads((CDIR / f"{src}.json").read_text())
        sh = round(float(shares[p]), 4)
        for pm in ("exit", "flip"):
            sec = {"event": "ema_rev", "mode": "placebo", "pmode": pm, "share": sh, "seed": 1}
            items.append((p, f"px8p_{p.lower()}_{pm}", x8_cfg(c0, sec), src, f"X8p-{pm}", "XGBoostMultiMACross"))
    write_batch_p5(tag, items, write, sub="x8")


def write_batch_p5(tag: str, items: list[tuple], write: bool, sub: str = "p5") -> None:
    """Как write_batch_p4, но очередь и контроли — в `<sub>/` (по умолчанию `p5/`), модель строки очереди своя (ML или `base`)."""
    d = OUT / sub
    d.mkdir(parents=True, exist_ok=True)
    q, ctl = [], ["cfg,pair,control,block"]
    for p, name, c, control, blk, model in items:
        c["bot_name"] = f"MACross-2H-{name}"
        if "freqai" in c:
            c["freqai"]["identifier"] = name
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        q.append(f"{tag.upper()}\tm2h/{name}\t-\t{model}\n")
        ctl.append(f"{name},{p},{control},{blk}")
    if write:
        (d / f"run_queue_{tag}.tsv").write_text("".join(q))
        (d / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
    print(f"{tag}: {len(q)} конфигов × 5 лет = {len(q) * 5} прогонов")


def write_batch_p4(tag: str, items: list[tuple], write: bool) -> None:
    """Как write_batch, но очередь и контроли — в `p4/`."""
    d = OUT / "p4"
    d.mkdir(parents=True, exist_ok=True)
    q, ctl = [], ["cfg,pair,control,block"]
    for p, name, c, control, blk in items:
        c["bot_name"] = f"MACross-2H-{name}"
        c["freqai"]["identifier"] = name
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        q.append(f"{tag.upper()}\tm2h/{name}\t-\tXGBoostMultiMACross\n")
        ctl.append(f"{name},{p},{control},{blk}")
    if write:
        (d / f"run_queue_{tag}.tsv").write_text("".join(q))
        (d / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
    print(f"{tag}: {len(q)} конфигов × 5 лет = {len(q) * 5} прогонов")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["p1", "fl", "auc", "choose", "p3solo", "p3b", "p3c", "p3d", "p4a", "p4b", "p4s", "p4d",
                                       "p5fl", "p5", "g0", "x6", "u1fl", "u1", "u2", "u", "us", "x7a", "x7m", "g1", "x7s", "g1s",
                                       "x8d", "x8m", "x8p", "x8s"], required=True)
    ap.add_argument("--pairs", nargs="+", default=list(CHAMPIONS))
    ap.add_argument("--frame", default="ch")
    ap.add_argument("--labels", default="mae6,mae12,slf24")
    ap.add_argument("--window", default="2022-2025")
    ap.add_argument("--cap", type=int, default=14)
    ap.add_argument("--list", default="fl_list")
    ap.add_argument("--tag", default="pp3")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.mode == "p1":
        mode_p1(a.pairs, a.write)
    elif a.mode == "fl":
        labels = P2_LABELS if a.labels == "p2" else a.labels
        mode_fl(a.pairs, a.frame, labels.split(","), a.window, a.cap, a.list, a.write)
    elif a.mode == "choose":
        mode_choose(a.pairs, a.write)
    elif a.mode == "p3solo":
        mode_p3solo(a.pairs, a.write, a.frame if a.frame in ("p3", "other") else "p3", a.tag)
    elif a.mode == "p3b":
        mode_p3b(a.pairs, a.write)
    elif a.mode == "p3c":
        mode_p3c(a.pairs, a.write)
    elif a.mode == "p3d":
        mode_p3d(a.pairs, a.write)
    elif a.mode in ("p4a", "p4b", "p4s", "p4d"):            # тег батча фазы 4 — из --tag (разбиение очереди по парам)
        tag = a.tag if a.tag.startswith("pp4") else f"p{a.mode}"
        if a.mode == "p4a":
            mode_p4a(a.pairs, a.write, tag)
        elif a.mode == "p4d":
            mode_p4d(a.pairs, a.write, tag)
        elif a.mode == "p4b":
            mode_p4b(a.pairs, a.write, tag)
        else:
            mode_p4s(a.write, tag)
    elif a.mode == "p5fl":
        mode_p5fl(a.write)
    elif a.mode == "p5":                                     # тег батча фазы 5 — из --tag (pp5…)
        mode_p5(a.write, a.tag if a.tag.startswith("pp5") else "pp5")
    elif a.mode == "g0":                                     # добор §12.3: фильтры состояния на базе без ML
        mode_g0(a.write, a.tag if a.tag.startswith("pg0") else "pg0")
    elif a.mode == "x6":                                     # добор §12.4: выход «цена за EMA N, подтверждение 3» (движок-копия x6)
        mode_x6(a.write, a.tag if a.tag.startswith("px6") else "px6")
    elif a.mode == "u1fl":                                   # добор §12.5: наборы под метки U1 (+ ZEC r36 для U2)
        mode_u1fl(a.write)
    elif a.mode == "u1":
        mode_u1(a.write, a.tag if a.tag.startswith("pu") else "pu1")
    elif a.mode == "u2":
        mode_u2(a.write, a.tag if a.tag.startswith("pu") else "pu2")
    elif a.mode == "u":
        mode_u(a.write, a.tag if a.tag.startswith("pu") else "pu")
    elif a.mode == "us":                                     # сиды 44 / 46 для U (список u/seeds.json)
        mode_us(a.write, a.tag if a.tag.startswith("pus") else "pus")
    elif a.mode == "x7a":                                    # добор 2 §13: X7a (база, движок x6)
        mode_x7a(a.write, a.tag if a.tag.startswith("px7") else "px7a")
    elif a.mode == "x7m":                                    # добор 2 §13: X7b + (д) + сиды DOT B_c4+EMA50 (ML, движок x6)
        mode_x7m(a.write, a.tag if a.tag.startswith("px7") else "px7m")
    elif a.mode == "g1":                                     # добор 2 §13: (а) + (б) (прежний движок)
        mode_g1(a.write, a.tag if a.tag.startswith("pg1") else "pg1")
    elif a.mode == "x7s":                                    # добор 2 §13.1: сиды для x7 (движок x6), список x7/seeds_px7s.json
        mode_s2(a.write, a.tag if a.tag.startswith("px7s") else "px7s", "x7")
    elif a.mode == "g1s":                                    # добор 2 §13.1: сиды для g1 (прежний движок), список g1/seeds_pg1s.json
        mode_s2(a.write, a.tag if a.tag.startswith("pg1s") else "pg1s", "g1")
    elif a.mode == "x8d":                                    # бриф §14.1: дым X8 (6 конфигов, только 2025)
        mode_x8d(a.write, a.tag if a.tag.startswith("px8d") else "px8d")
    elif a.mode == "x8m":                                    # бриф §14.1: X8a + X8b + X8c (движок x6)
        mode_x8m(a.write, a.tag if a.tag.startswith("px8m") else "px8m")
    elif a.mode == "x8p":                                    # бриф §14.1: плацебо К3 для xexit_ml (доли из x8/placebo_share.json)
        mode_x8p(a.write, a.tag if a.tag.startswith("px8p") else "px8p")
    elif a.mode == "x8s":                                    # бриф §14.1: сиды X8, список x8/seeds_px8s.json
        mode_s2(a.write, a.tag if a.tag.startswith("px8s") else "px8s", "x8")
    else:
        mode_auc(a.pairs, a.frame, a.write)


if __name__ == "__main__":
    main()
