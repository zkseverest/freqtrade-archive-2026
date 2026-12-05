"""
Копия `ge_pf.py` (фабрика Grid_1h4h_P7, цикл 2, бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 3, 28.10.2026) = `gc_pf.py` части 5 со стендом части 7
`ge_stand.py` (ключи цикла 2: правило g_pos gpos_s / gpos_l; гейты ML по сторонам) и своим кэшем кандидатов out/e_cache; остальное — без изменений (регрессия REP).

Копия `gc_pf.py` (фабрика Grid_1h4h_P5, бриф `agent/factory/briefs/Grid_1h4h_P5_2026-10.md` §2.1, 26.10.2026) = `gv_pf.py` части 3 со стендом части 5 `gc_stand.py`
(ключи частей 4–5: цель SMA ± k·ATR, фильтр ширины области, GK-шорт …) и разложением по СТОРОНАМ: у каждой цепочки — метрики лонга и шорта отдельно (USDT/год, PF по
годам, DD, K2′, ликвидации N / доля / Σ, 2026) — таблица `pf.md` «по сторонам», колонки L_* / S_* в pf.csv. Кэш кандидатов — out/c_cache. Регрессия REP: цепочка
(ключ rep «<тег стенда>:<узел>», плечо 3, без лимита) = метрики отчёта части 4 `gp_report.metrics` по сделкам стенда (обе / лонг / шорт) побайтно.
Ниже — описание `gv_pf.py` без изменений.

Grid 1h / 2h / 4h, часть 3 (бриф `agent/factory/briefs/Grid_1h4h_P3_2026-10.md` §2): портфельные цепочки сделок опор ТФ со слоями капитала — плечо фикс / от ATR
и ликвидации по пути 1h (блок V), лимит позиций и приоритет входов (блок N), общий счёт трёх ТФ тремя способами объединения (блок G); эквити с открытыми ногами,
K2 / K2′, контроли (плацебо плеч A3 / A4, случайный отсев). Образцы — `gl_m7_pf.py` (2H: кандидаты, перецепление, лимит), `gh_pause.py` (кандидаты ТФ, пауза по тени),
`gp_concur.py` / `gp_sum_tf.py` (эквити, K2′, сводка `p_sum`).

Ступень A (ряд «cand», по парам, функции стенда `grid_stand_tf` без правок): все сигналы узла (тот же гейт ML и порог по портфелю) и сделка каждого сигнала (`simulate`);
  у сделки — ноги (legs_h: «откр:закр:маржа», часы от входа; цена ноги — open 1h-бара исполнения, первая нога — p0), сверка Σ ног = P&L стенда (LEG_OK); ранг ATR %
  и глубина сетапа (сторона × (средняя − закрытие) / ATR сигнального бара) для приоритета; доля стопа первого входа |p0 − стоп| / p0 и mmr пары (плечо от ATR);
  таблица ликвидаций для плеч L = 3…15 в двух моделях:
    path (основная, бриф §2.1 / §3): час q — первый 1h-бар, где цена ликвидации средней открытых ног (D(L) = 0.95 · (1 − (1 − 1/L) / (1 − mmr)), лонг; шорт зеркально)
      достигнута раньше выхода; на баре стопа — ликвидация, если её уровень ближе к open, чем стоп («по пути»: свеча через обе цены — первой срабатывает ближняя);
      исход: тейки до q — P&L ног × L / 3, открытые ноги — потеря маржи + комиссия входа + фандинг (изолированная маржа теряется целиком);
    stand (сверка с прямым прогоном стенда `lev` + `liq 1`): как стенд — стоп раньше ликвидации, на баре выхода ликвидация не проверяется, выход по min(open, цена ликвидации).
  Пауза после стопов (ряд с ключом pause, «тень» — как `gh_pause` sh:pr:K3:W24:win:s): маска запрета входа по стопам цепочки носителя без паузы.
Ряд «post» — готовые сделки (`gp_concur.load_series`: freqtrade-zip или trades.feather стенда) без кандидатов: перецепления нет; ликвидация — path по open / low / high 1h
  (без фандинга, стоп-цена неизвестна — на баре стопа проверки нет; оговорка); ранг / глубина / доля стопа — из ряда stop_from по (пара, час входа).

Ступень B (цепочка, общий счёт): события по часу входа; при равенстве — приоритет (rank: ранг ATR % по убыванию; depth: глубина; first: порядок пар), затем старший ТФ
  (G3а — старший ТФ раньше приоритета), затем пара, бар. Правила: (1) пара ряда свободна, если бар сигнала > бара ТФ выхода прошлой принятой сделки этой пары в этом ряду
  (стенд); (2) G2 / G3а — пара занята сделкой ЛЮБОГО ряда, открытой в час входа (одна позиция на пару); G1 — ряды независимы; (3) пауза — сигнал под маской пропускается;
  (4) лимит N — вход пропускается при ≥ N открытых позиций (пропущенный сигнал пару не занимает — перецепление, как `gl_m7_pf`). Позиция открыта [час входа, час выхода);
  выход стопом / ликвидацией освобождает со следующего часа. Плечо ряда: «3», «5», «10», «atr10», «atr15» (наибольшее целое L ∈ [3, cap]: D(L) ≥ доля стопа + 1 %, иначе 3).
  Маржа ноги — 100 USDT при любом плече (растёт нотионал): P&L без ликвидации × L / 3, пик маржи — по ногам (100 на ногу).
Метрики (как `gp_sum_tf.row`, эквити — `gp_concur.equity` с плечом сделки): N, Σ, PF по годам, PF ср / мин, USDT/год, DD закр. (дневной) и DD эквити (часовой), пик маржи,
  K2 / K2′ и доход на них, 2026 (Σ, PF, DD эквити, доля кластера 5–6 февраля), гейт M; ликвидации (N, доля, Σ), плечо (медиана, p10–p90, гистограмма), пропуски по причинам,
  простой счёта (доля часов без позиций), пар с двумя ТФ одновременно (G1), пропущенные сигналы G2 / G3 и их P&L.
Контроли: A3 — тот же ряд с фикс. плечом = медиане назначений от ATR (автоматическая цепочка «<имя>·A3»); A4 — назначения плеча перемешаны между принятыми сделками
  (цепочка та же; draws_a4 розыгрышей, p95 K2′ и перцентиль); случайный отсев — без лимита, каждая попытка пропускается с той же долей (draws_skip розыгрышей); разложение
  kept / dropped / new против цепочки без лимита (N, Σ, PF по годам).
Регрессии: REG_OK — цепочка без лимита при плече 3 = trades.feather стенда (ключ ref) по (пара, бар, сторона, выход, P&L до 1e-9, причина); PSUM_OK — метрики цепочки =
  строке `out/p_sum/summary.csv` (ключ psum) побайтно (USDT/год, DD, DD экв., пик маржи, K2′, PF лет, 2026).

    bash runs/grid_1h4h_p3/run_py.sh analytics/runs/grid_range/gv_pf.py --spec runs/grid_1h4h_p3/specs/v_0.json --out v_0 --workers 4
Спецификация: {"series": {"<метка>": {"tf": "1h", "nodes": "<тег nodes_*.json>", "node": k, "pred": "<каталог pred_h>", "pause": "sh:pr:K3:W24:win:s", "ref": "<тег>:<узел>",
               "years": "2022-2026"} | {"post": "<источник load_series>", "tf": "1h", "stop_from": "<метка>"}},
               "chains": [{"name": "...", "series": ["A", …], "join": "G1|G2|G3a", "limit": 0, "prio": "rank|depth|first", "lev": {"A": "atr10", …} | "3", "liq": "path|stand",
                           "a3": 0|1, "draws_a4": 0, "draws_skip": 0, "decomp": 0|1, "export": 0|1, "psum": "<ряд p_sum>"}]}
Выход: out/<out>/pf.csv, pf.md, stops.md (доли стопа и назначения плеча по рядам), regression.txt, trades_<цепочка>.feather (export), кэш кандидатов out/v_cache/<ключ>.feather.
"""
from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import os
import sys
import time
from multiprocessing import get_context
from typing import Dict, List, Optional, Tuple

os.environ.setdefault("GRID_M5_COLS", "1")                      # колонки re / legs_h у стенда (ноги сделки)

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
from analytics.runs.grid_range import ge_stand as gs  # noqa: E402   # часть 7: стенд с ключами частей 4–5 и цикла 2 (gpos), гейты ML по сторонам
import gh_pause as ghp  # noqa: E402
import gp_concur as g  # noqa: E402
from gt_report import margin_peak, max_dd  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
OUT = os.path.join(BASE, "out")
CACHE = os.path.join(OUT, "e_cache")                             # часть 7: свой кэш кандидатов (out/c_cache — части 5)
LS = list(range(3, 16))                                           # плечи таблицы ликвидаций
H_NS = 3600 * 10 ** 9
TF_H = {"1h": 1, "2h": 2, "4h": 4}
MMR_PATH = os.environ.get("GRID_MMR", "") or os.path.join(BASE, "gv_mmr.json")
_MMR: Dict[str, float] = {}
FEB0 = int((pd.Timestamp("2026-02-05", tz="UTC") - g.T0).value // H_NS)   # кластер стопов 5–6 февраля 2026
FEB1 = int((pd.Timestamp("2026-02-07", tz="UTC") - g.T0).value // H_NS)
_E_ALL: pd.DataFrame = pd.DataFrame()                             # события всех рядов (ступень B, общий для воркеров)


def mmr(pair: str) -> float:
    """mmr первого уровня пары (файл gv_mmr.json — копия m5 `out/m5/mmr.json`), иначе 1 %."""
    if not _MMR:
        if os.path.exists(MMR_PATH):
            _MMR.update({k: float(v) for k, v in json.load(open(MMR_PATH)).items()})
        _MMR.setdefault("_default", 0.01)
    return _MMR.get(pair, _MMR["_default"])


def dliq(L: float, m: float, side: int) -> float:
    """D(L) — расстояние до цены ликвидации от средней в долях цены (формула стенда `liq_dist`: freqtrade isolated, буфер 0.05)."""
    d = (1.0 + 1.0 / L) / (1.0 + m) - 1.0 if side == -1 else 1.0 - (1.0 - 1.0 / L) / (1.0 - m)
    return 0.95 * d


def lev_atr(sfrac: float, m: float, side: int, cap: int, reserve: float = 0.01, lmin: int = 3) -> int:
    """Плечо от стопа (правило m4 / m6 линии 2H): наибольшее целое L ∈ [lmin, cap], при котором D(L) ≥ доля стопа + резерв; иначе lmin."""
    if not np.isfinite(sfrac):
        return lmin
    for L in range(cap, lmin - 1, -1):
        if dliq(float(L), m, side) >= sfrac + reserve:
            return L
    return lmin


# ----------------------------------------------------------------------------------------------
# Ступень A: кандидаты ряда по парам
# ----------------------------------------------------------------------------------------------
def legs_of(lh: str) -> List[Tuple[int, int, float]]:
    out = []
    for leg in (lh.split(";") if isinstance(lh, str) and lh else []):
        x, y, s = leg.split(":")
        out.append((int(x), int(y), float(s)))
    return out


def liq_table(tr: Dict, o1: np.ndarray, h1: np.ndarray, l1: np.ndarray, cumf: np.ndarray, m: float) -> Dict:
    """Ноги сделки, сверка P&L и ликвидации для L ∈ LS в моделях path / stand (см. шапку)."""
    j0, jx, side = int(tr["j0"]), int(tr["jx"]), int(tr["side"])
    legs = legs_of(tr["legs_h"])
    p0 = float(tr["p0"])
    px_in = [p0 if x == 0 else float(o1[j0 + x]) for x, _, _ in legs]
    dur = jx - j0
    px_out = [float(tr["exit_px"]) if y == dur else float(o1[j0 + y]) for _, y, _ in legs]
    # сверка: Σ ног (порядок legs_h = порядок накопления стенда) = P&L стенда
    pn = 0.0
    leg_pnl3 = []
    for (x, y, s), a, b in zip(legs, px_in, px_out):
        v = gs._leg_pnl(a, b, side, j0 + x, j0 + y, cumf, s * gs.LEV)
        leg_pnl3.append(v)
        pn += v
    err = abs(pn - float(tr["pnl"]))
    # средняя открытых ног по часам j0..jx (после действий open часа j)
    hrs = np.arange(j0, jx + 1)
    off = hrs - j0
    w = np.zeros(len(hrs))
    inv = np.zeros(len(hrs))
    for (x, y, s), a in zip(legs, px_in):
        mk = (off >= x) & ((off < y) | ((y == dur) & (off == dur)))   # на баре выхода — ноги, закрытые выходом (для проверки бара стопа в path)
        w[mk] += s
        inv[mk] += s / a
    with np.errstate(invalid="ignore", divide="ignore"):
        avg = np.where(inv > 0, w / inv, np.nan)
    lo, hi, op = l1[hrs], h1[hrs], o1[hrs]
    reason = str(tr["reason"])
    stop = float(tr["stop"])
    res = {"err": err, "q_path": [], "pnl_path": [], "q_stand": [], "pnl_stand": []}
    n_chk = len(hrs) - 1                                          # часы j0..jx−1 (на jx выход уже случился)
    for L in LS:
        d = dliq(float(L), m, side)
        lp = avg * (1.0 - side * d)
        if side == 1:
            hit = np.isfinite(lp[:n_chk]) & np.isfinite(lo[:n_chk]) & (lo[:n_chk] <= lp[:n_chk])
        else:
            hit = np.isfinite(lp[:n_chk]) & np.isfinite(hi[:n_chk]) & (hi[:n_chk] >= lp[:n_chk])
        k = int(np.argmax(hit)) if hit.any() else -1
        # stand: как стенд (стоп раньше ликвидации, на баре выхода проверки нет)
        if k >= 0:
            ex = min(op[k], lp[k]) if side == 1 else max(op[k], lp[k])
            v = 0.0
            for (x, y, s), a, b, p3 in zip(legs, px_in, px_out, leg_pnl3):
                if y <= k and y < dur:                            # тейк до часа ликвидации (порядок legs_h — хронологический у тейков)
                    v += p3 * L / gs.LEV
            for (x, y, s), a in sorted(zip(legs, px_in), key=lambda z: z[0][0]):
                if x <= k < y:
                    v += gs._leg_pnl(a, ex, side, j0 + x, j0 + k, cumf, s * L)
            res["q_stand"].append(k)
            res["pnl_stand"].append(v)
        else:
            res["q_stand"].append(-1)
            res["pnl_stand"].append(float(tr["pnl"]) * L / gs.LEV)
        # path: + бар стопа — ликвидация, если её уровень ближе к open, чем стоп
        kp = k
        if kp < 0 and reason in ("stop", "trail") and np.isfinite(lp[n_chk]):
            o_ = op[n_chk]
            if side == 1 and min(o_, lp[n_chk]) >= min(o_, stop):
                kp = n_chk
            if side == -1 and max(o_, lp[n_chk]) <= max(o_, stop):
                kp = n_chk
        if kp >= 0:
            v = 0.0
            for (x, y, s), p3 in zip(legs, leg_pnl3):
                if y <= kp and y < dur:
                    v += p3 * L / gs.LEV
            for (x, y, s) in legs:
                if x <= kp < y or (kp == n_chk and x <= kp and y == dur):
                    nt = s * L
                    v += -s - gs.FEE * nt - nt * side * (cumf[min(j0 + kp, len(cumf) - 1)] - cumf[min(j0 + x, len(cumf) - 1)])
            res["q_path"].append(kp)
            res["pnl_path"].append(v)
        else:
            res["q_path"].append(-1)
            res["pnl_path"].append(float(tr["pnl"]) * L / gs.LEV)
    return res


def cand_pair(args: Tuple) -> Dict:
    """Все сигналы узла на паре со сделками, ногами, рангом, глубиной и таблицей ликвидаций; эталонная цепочка стенда (ключи)."""
    pair, tf, years, nd, data_dir, pred_dirs = args
    gs.PRED_DIRS = list(pred_dirs)
    try:
        ctx = gs.build_ctx(pair, tf, years, data_dir)
    except RuntimeError as e:
        return {"pair": pair, "error": str(e)}
    ctx["out_dir"] = gs.OUT_DIR
    sim_cache: Dict = {}
    base = gs.run_node_pair(ctx, nd, 0, sim_cache=sim_cache)
    skey = gs.sim_key(nd)
    ind = sim_cache["_ind"][skey]
    cache = sim_cache.setdefault(skey, {})
    ind_df = gs.indicators_for(ctx, nd)
    idx, side = gs.signals_for(ctx, nd, ind_df)
    bpt = gs.mc.TF_HOURS[tf]
    n_tf = len(ctx["c_tf"])
    rank = ind_df["vol_rank_365"].values.astype(float)
    mean, atr, c_tf = ind["g_mean"], ind["atr14"], ctx["c_tf"]
    o1, h1, l1, cumf = ctx["o1"], ctx["h1"], ctx["l1"], ctx["cumf"]
    m = mmr(pair)
    rows: List[Dict] = []
    max_err = 0.0
    for i, s in zip(idx, side):
        i, s = int(i), int(s)
        if i + 1 >= n_tf:
            continue
        ck = (i, s)
        if ck not in cache:
            cache[ck] = gs.simulate(ctx, nd, ind, i, s)
        tr = cache[ck]
        if tr is None:
            continue
        lt = liq_table(tr, o1, h1, l1, cumf, m)
        max_err = max(max_err, lt["err"])
        r = {"pair": pair, "side": s, "i": i, "jx": int(tr["jx"]), "dur_h": int(tr["dur_h"]), "pnl": float(tr["pnl"]), "reason": tr["reason"],
             "legs_h": tr.get("legs_h", ""), "p0": float(tr["p0"]), "stop": float(tr["stop"]), "exit_px": float(tr["exit_px"]),
             "open": ctx["dates"][i + 1], "year": int(ctx["dates"][min(tr["jx"] // bpt, len(ctx["dates"]) - 1)].year),
             "dec_ns": int((ctx["dates"][i] + pd.Timedelta(hours=bpt)).value), "exit_bar": int(tr["jx"] // bpt), "re": 0,
             "rank": float(rank[i]), "depth": float(s * (mean[i] - c_tf[i]) / atr[i]) if np.isfinite(atr[i]) and atr[i] > 0 else np.nan,
             "sfrac": abs(float(tr["p0"]) - float(tr["stop"])) / float(tr["p0"]), "mmr": m, "dp": True}
        for L, qa, va, qs, vs in zip(LS, lt["q_path"], lt["pnl_path"], lt["q_stand"], lt["pnl_stand"]):
            r[f"qp{L}"], r[f"vp{L}"], r[f"qs{L}"], r[f"vs{L}"] = qa, va, qs, vs
        rows.append(r)
    return {"pair": pair, "cand": pd.DataFrame(rows), "base_keys": [(int(t["i"]), int(t["side"])) for t in base], "base_n": len(base),
            "base_sum": float(sum(t["pnl"] for t in base)), "max_err": max_err}


def series_key(sp: Dict) -> str:
    return hashlib.md5(json.dumps(sp, sort_keys=True).encode()).hexdigest()[:10]


def build_cand(label: str, sp: Dict, workers: int, log: List[str]) -> pd.DataFrame:
    """Кандидаты ряда «cand» (кэш out/v_cache)."""
    os.makedirs(CACHE, exist_ok=True)
    key = series_key({**{k: v for k, v in sp.items() if k not in ("ref",)}, **({"slip": gs.SLIP} if gs.SLIP != 0.0002 else {})})   # slip 0 (сверка с freqtrade) — свой кэш
    fp = os.path.join(CACHE, f"{label}_{key}.feather")
    if os.path.exists(fp):
        C = pd.read_feather(fp)
        log.append(f"{label}: кандидаты из кэша {os.path.basename(fp)} ({len(C)})")
        print(log[-1], flush=True)
        return C
    t0 = time.time()
    tf = sp["tf"]
    y0, y1 = (int(x) for x in str(sp.get("years", "2022-2026")).split("-"))
    years = list(range(y0, y1 + 1))
    nd = gs.norm_node(json.load(open(os.path.join(BASE, f"nodes_{sp['nodes']}.json")))[int(sp["node"])])
    pred_dirs = [os.path.join(BASE, "pred_h", sp["pred"])] if sp.get("pred") else []
    gs.PRED_DIRS = list(pred_dirs)
    if str(nd.get("ml", "none")) != "none" and not str(nd["ml"]).startswith("pause:"):
        gs.ensure_pf_events([nd], tf, years, gs.DATA_DIR, gs.OUT_DIR, workers)
    if str(nd.get("ml", "")).startswith("pause:"):
        nd = dict(nd, ml="none")
    jobs = [(p, tf, years, nd, gs.DATA_DIR, pred_dirs) for p in gs.PAIRS_ALL]
    res: List[Dict] = []
    with get_context("fork").Pool(workers) as pool:
        for r in pool.imap_unordered(cand_pair, jobs):
            res.append(r)
    res.sort(key=lambda r: gs.PAIRS_ALL.index(r["pair"]))
    errs = [f"{r['pair']}: {r['error']}" for r in res if "error" in r]
    parts = [r["cand"] for r in res if "cand" in r and len(r["cand"])]
    C = pd.concat(parts, ignore_index=True)
    C["tf"] = tf
    C["bpt"] = TF_H[tf]
    me = max((r.get("max_err", 0.0) for r in res), default=0.0)
    # R1: цепочка стенда по каждой паре = эталонные ключи run_node_pair
    ok1 = True
    for r in res:
        if "cand" not in r or not len(r["cand"]):
            continue
        d = r["cand"].sort_values(["dec_ns", "i"], kind="stable")
        last, keys, s_ = -1, [], 0.0
        for i_, s1, eb, pn in zip(d["i"], d["side"], d["exit_bar"], d["pnl"]):
            if i_ <= last:
                continue
            keys.append((int(i_), int(s1)))
            s_ += pn
            last = eb
        ok1 &= sorted(keys) == sorted(r["base_keys"]) and abs(s_ - r["base_sum"]) < 1e-6
    # пауза по тени (sh:pr:K<k>:W<w>:win:s, как gh_pause.run_variant)
    C["blocked"] = False
    if sp.get("pause"):
        src, cnt, K, W, dur, known = sp["pause"].split(":")
        if src != "sh":
            raise SystemExit(f"{label}: пауза {sp['pause']} — поддерживается только тень (sh)")
        pairs = sorted(C["pair"].unique(), key=gs.PAIRS_ALL.index)
        C2 = C.copy()
        C2["pidx"] = C2["pair"].map({p: k for k, p in enumerate(pairs)})
        c = ghp.Cand(C2, pairs)
        acc0, _, _ = ghp.chain(c)
        st = acc0[c.stop[acc0]]
        sk, spp = ghp.known_of(c, st, known), c.pidx[st]
        blk = ghp.blocked_from(None, c, sk, spp, int(K[1:]), int(W[1:]) * H_NS, cnt, dur)
        key_df = c.df[["pair", "i", "side"]].copy()
        key_df["blocked"] = blk
        C = C.drop(columns=["blocked"]).merge(key_df, on=["pair", "i", "side"], how="left")
        C["blocked"] = C["blocked"].fillna(False).astype(bool)
    C.to_feather(fp)
    log.append(f"{label}: {tf} узел nodes_{sp['nodes']}[{sp['node']}]{' ML ' + sp['pred'] if sp.get('pred') else ''}{' пауза ' + sp['pause'] if sp.get('pause') else ''}: "
               f"кандидатов {len(C)}, R1 {'REG_OK' if ok1 else 'REG_FAIL'}, LEG max |Σ ног − P&L| {me:.2e} ({'LEG_OK' if me < 1e-6 else 'LEG_FAIL'}), "
               f"пауза: заблокировано {int(C['blocked'].sum())}; {time.time() - t0:.0f} с" + (f"; ошибки {errs}" if errs else ""))
    print(log[-1], flush=True)
    return C


# ----------------------------------------------------------------------------------------------
# Ряды: общая таблица событий
# ----------------------------------------------------------------------------------------------
_HL: Dict[str, Tuple[np.ndarray, ...]] = {}


def hl(pair: str) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Open / high / low 1h на сетке часов g.HOURS (для ликвидаций рядов post)."""
    if pair not in _HL:
        df = pd.read_feather(os.path.join(g.DATA, f"{pair}_USDT_USDT-1h-futures.feather"), columns=["date", "open", "high", "low"])
        df["date"] = pd.to_datetime(df["date"], utc=True)
        df = df.set_index("date").reindex(g.HOURS)
        _HL[pair] = (df["open"].values.astype(float), df["high"].values.astype(float), df["low"].values.astype(float))
    return _HL[pair]


def prep_cand(label: str, C: pd.DataFrame) -> pd.DataFrame:
    """Кандидаты → события в окне сводки (`gp_concur.load_series`: входы 2022-01-01 → 2026-10-13, пары 36, молодые пары с FIRST_YEAR)."""
    t = C.copy()
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t = t[t["pair"].isin(g.ALL36) & (t["open"] >= g.T0) & (t["open"] < g.TE)].copy()
    fy = t["pair"].map(g.FIRST_YEAR).fillna(2022).astype(int)
    t = t[t["open"].dt.year >= fy].copy()
    t["src"] = label
    t["kind"] = "cand"
    t["a"] = ((t["open"] - g.T0).dt.total_seconds() // 3600).astype(int)
    return t.reset_index(drop=True)


def ft_lev(src: str) -> Dict[Tuple[str, pd.Timestamp], float]:
    """Плечо сделок freqtrade-zip ряда post («zip:<путь>[@от@до][+…]»): {(пара, вход): плечо}."""
    import zipfile
    out: Dict[Tuple[str, pd.Timestamp], float] = {}
    if not src.startswith("zip:"):
        return out
    for part in src[4:].split("+"):
        path = part.split("@")[0]
        path = path if os.path.isabs(path) else os.path.join(g.ROOT, path)
        with zipfile.ZipFile(path) as z:
            name = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
            data = json.loads(z.read(name))
        for _, res in data["strategy"].items():
            for tr in res["trades"]:
                out[(tr["pair"].split("/")[0], pd.Timestamp(tr["open_date"]).tz_convert("UTC"))] = float(tr.get("leverage") or 3.0)
    return out


def prep_post(label: str, sp: Dict, R: Dict[str, pd.DataFrame]) -> pd.DataFrame:
    """Готовые сделки ряда post + таблица ликвидаций path по open / low 1h (ноги — open 1h часа ноги; фандинга нет)."""
    _, t = g.load_series(f"{label}={sp['post']}")
    t = t.copy()
    lv = ft_lev(sp["post"])                                        # плечо сделки freqtrade (режим плеча «asis» — как в прогоне)
    t["lev_ft"] = [lv.get((p, o), 3.0) for p, o in zip(t["pair"], t["open"])]
    if int(sp.get("rescale", 0)):                                  # P&L к плечу 3 (линейно по нотионалу: комиссия, фандинг) — для контроля A4 и ликвидаций path
        t["pnl"] = t["pnl"].astype(float) * 3.0 / t["lev_ft"].astype(float)
    t["kind"] = "post"
    t["tf"] = sp.get("tf", "1h")
    t["bpt"] = TF_H[t["tf"].iloc[0]] if len(t) else 1
    t["i"] = -1
    t["blocked"] = False
    t["dec_ns"] = t["open"].values.astype("datetime64[ns]").astype("int64")
    sf = sp.get("stop_from")
    if sf:
        ref = R[sf][["pair", "open", "rank", "depth", "sfrac"]].copy()
        ref["open"] = pd.to_datetime(ref["open"], utc=True)
        t = t.merge(ref, on=["pair", "open"], how="left")
    for c in ("rank", "depth", "sfrac"):
        if c not in t.columns:
            t[c] = np.nan
    t["mmr"] = t["pair"].map(mmr)
    t["p0"] = np.nan
    t["stop"] = np.nan
    Q: Dict[str, List] = {f"qp{L}": [] for L in LS}
    V: Dict[str, List] = {f"vp{L}": [] for L in LS}
    for pair, a, dur, lh, sd, pn in zip(t["pair"], t["a"], t["dur_h"], t["legs_h"], t["side"], t["pnl"]):
        op, hi_, lo_ = hl(pair)
        legs = legs_of(lh)
        dur = int(dur)
        hrs = np.arange(a, min(a + dur, g.NH))
        w = np.zeros(len(hrs))
        inv = np.zeros(len(hrs))
        for x, y, s in legs:
            px = op[min(a + x, g.NH - 1)]
            if not np.isfinite(px) or px <= 0:
                continue
            mk = (hrs - a >= x) & (hrs - a < y)
            w[mk] += s
            inv[mk] += s / px
        with np.errstate(invalid="ignore", divide="ignore"):
            avg = np.where(inv > 0, w / inv, np.nan)
        m = mmr(pair)
        for L in LS:
            lp = avg * (1.0 - sd * dliq(float(L), m, int(sd)))
            hit = (lo_[hrs] <= lp) if sd == 1 else (hi_[hrs] >= lp)
            hit &= np.isfinite(lp)
            k = int(np.argmax(hit)) if hit.any() else -1
            Q[f"qp{L}"].append(k)
            if k < 0:
                V[f"vp{L}"].append(float(pn) * L / 3.0)
            else:
                V[f"vp{L}"].append(-sum(s * (1.0 + gs.FEE * L) for x, y, s in legs if x <= k < y))
    for L in LS:
        t[f"qp{L}"] = Q[f"qp{L}"]
        t[f"vp{L}"] = V[f"vp{L}"]
        t[f"qs{L}"] = Q[f"qp{L}"]
        t[f"vs{L}"] = V[f"vp{L}"]
    t["exit_bar"] = -1
    return t.reset_index(drop=True)


# ----------------------------------------------------------------------------------------------
# Ступень B: цепочка
# ----------------------------------------------------------------------------------------------
def lev_vector(E: pd.DataFrame, lev_spec) -> np.ndarray:
    """Плечо каждого события по спецификации ряда («3» / «5» / «atr10» …)."""
    out = np.full(len(E), 3, dtype=np.int64)
    for src in E["src"].unique():
        spec = lev_spec if isinstance(lev_spec, str) else lev_spec.get(src, "3")
        mk = (E["src"] == src).values
        if str(spec) == "asis":                                    # плечо сделки freqtrade как в прогоне (ряды post)
            out[mk] = np.round(E.loc[mk, "lev_ft"].astype(float).values).astype(np.int64)
        elif str(spec).startswith("atr"):
            cap = int(str(spec)[3:])
            out[mk] = [lev_atr(sf, m_, int(sd), cap) for sf, m_, sd in zip(E.loc[mk, "sfrac"], E.loc[mk, "mmr"], E.loc[mk, "side"])]
        else:
            out[mk] = int(spec)
    return out


def outcome(E: pd.DataFrame, L: np.ndarray, liq: str) -> Tuple[np.ndarray, np.ndarray]:
    """Час ликвидации (смещение от входа, −1 — нет) и P&L события при плече L; liq off — без ликвидаций (P&L × L / 3, регрессия плеча 3 = сводка)."""
    if liq == "off":
        return np.full(len(E), -1, dtype=np.int64), E["pnl"].values.astype(float) * L / 3.0
    if liq == "asis":                                              # сделки freqtrade как есть (P&L и ликвидации — из прогона)
        return np.full(len(E), -1, dtype=np.int64), E["pnl"].values.astype(float)
    qcol, vcol = ("qp", "vp") if liq == "path" else ("qs", "vs")
    Q = np.stack([E[f"{qcol}{x}"].values for x in LS], axis=1)
    V = np.stack([E[f"{vcol}{x}"].values for x in LS], axis=1)
    k = (L - LS[0]).astype(np.int64)
    r = np.arange(len(E))
    return Q[r, k].astype(np.int64), V[r, k].astype(float)


def order_of(E: pd.DataFrame, prio: str, join: str) -> np.ndarray:
    """Порядок событий: час входа → приоритет / старший ТФ (G3а — старший ТФ первым) → пара → бар."""
    pv = np.zeros(len(E))
    if prio == "rank":
        pv = -np.nan_to_num(E["rank"].values.astype(float), nan=-1.0)
    elif prio == "depth":
        pv = -np.nan_to_num(E["depth"].values.astype(float), nan=-1e9)
    elif prio == "wl":                                            # как freqtrade: порядок пар белого списка (P10 + P26), внутри пары — старший ТФ
        pv = E["pair"].map({p: k for k, p in enumerate(g.ALL36)}).values.astype(float)
    tfp = -E["bpt"].values.astype(float)
    pidx = E["pair"].map({p: k for k, p in enumerate(gs.PAIRS_ALL)}).values
    sord = E["sord"].values
    if join == "G3a":
        keys = (E["i"].values, pidx, sord, pv, tfp, E["a"].values)
    else:
        keys = (E["i"].values, pidx, sord, tfp, pv, E["a"].values)
    return np.lexsort(keys)


def chain(E: pd.DataFrame, order: np.ndarray, qliq: np.ndarray, limit: int, join: str, skip_p: float = 0.0,
          rng: Optional[np.random.Generator] = None) -> Dict:
    """Портфельная цепочка: принятые индексы событий, счётчики пропусков по причинам."""
    n = len(E)
    src = E["sord"].values
    pk = E["pair"].map({p: k for k, p in enumerate(gs.PAIRS_ALL)}).values
    ib = E["i"].values
    a = E["a"].values
    dur = E["dur_h"].values.astype(np.int64)
    bpt = E["bpt"].values.astype(np.int64)
    kind_post = (E["kind"] == "post").values
    blocked = E["blocked"].values.astype(bool)
    stopx = E["reason"].isin(["stop", "trail", "liq"]).values
    off = np.where(qliq >= 0, qliq, dur)
    free_h = a + off + np.where((qliq >= 0) | stopx, 1, 0)
    exit_bar = np.where(kind_post, -1, ib + 1 + off // np.maximum(bpt, 1))
    ns = int(src.max()) + 1 if n else 1
    last = np.full((ns, len(gs.PAIRS_ALL)), -1, dtype=np.int64)
    own_free = np.full((ns, len(gs.PAIRS_ALL)), -1, dtype=np.int64)
    occ = np.full(len(gs.PAIRS_ALL), -1, dtype=np.int64)
    heap: List[int] = []
    acc = np.zeros(n, dtype=bool)
    cnt = {"attempts": 0, "lim": 0, "cross": 0, "pause": 0, "rand": 0}
    cross_ix: List[int] = []
    for t in order:
        s, p = src[t], pk[t]
        if kind_post[t]:
            if a[t] < own_free[s, p]:
                continue
        elif ib[t] <= last[s, p]:
            continue
        if blocked[t]:
            cnt["pause"] += 1
            continue
        if join in ("G2", "G3a") and occ[p] > a[t]:
            cnt["cross"] += 1
            cross_ix.append(int(t))
            continue
        while heap and heap[0] <= a[t]:
            heapq.heappop(heap)
        cnt["attempts"] += 1
        if limit and len(heap) >= limit:
            cnt["lim"] += 1
            continue
        if skip_p > 0 and rng is not None and rng.random() < skip_p:
            cnt["rand"] += 1
            continue
        acc[t] = True
        last[s, p] = exit_bar[t]
        own_free[s, p] = free_h[t]
        occ[p] = max(occ[p], free_h[t])
        heapq.heappush(heap, int(free_h[t]))
    return {"acc": np.flatnonzero(acc), "cnt": cnt, "cross": np.array(cross_ix, dtype=np.int64)}


def trades_of(E: pd.DataFrame, ix: np.ndarray, L: np.ndarray, q: np.ndarray, v: np.ndarray) -> pd.DataFrame:
    """Принятые события → сделки в формате `gp_concur` (open, close, dur_h, year, pnl, reason, legs_h, a, b, lev)."""
    t = E.iloc[ix][["src", "pair", "side", "open", "dur_h", "year", "pnl", "reason", "legs_h", "a", "tf", "i"]].copy()
    t["lev"] = L[ix].astype(float)
    qq = q[ix]
    liqm = qq >= 0
    t["liq"] = liqm
    t["pnl"] = v[ix]
    dur = t["dur_h"].values.astype(np.int64).copy()
    dur[liqm] = qq[liqm]
    t["dur_h"] = dur
    if liqm.any():
        lh = t["legs_h"].to_numpy(dtype=object).copy()                # строки Arrow → numpy (присваивание по индексу)
        rs = t["reason"].to_numpy(dtype=object).copy()
        for k in np.flatnonzero(liqm):
            qk = int(qq[k])
            lh[k] = ";".join(f"{x}:{min(y, qk)}:{s:.6g}" for x, y, s in legs_of(lh[k]) if x <= qk)
            rs[k] = "liq"
        t["legs_h"] = lh
        t["reason"] = rs
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"].astype(float), unit="h")
    t.loc[t["liq"], "year"] = t.loc[t["liq"], "close"].dt.year
    t["liq"] = t["liq"] | t["reason"].astype(str).str.contains("liquidation").values   # ликвидации прогона freqtrade (режим asis)
    t["b"] = ((t["close"] - g.T0).dt.total_seconds() // 3600).astype(int).clip(upper=g.NH - 1)
    return t.sort_values(["open", "pair"], kind="mergesort").reset_index(drop=True)


def equity_lev(t: pd.DataFrame) -> np.ndarray:
    """Часовая эквити с открытыми ногами (как `gp_concur.equity`; количество ноги = маржа × плечо сделки / цена)."""
    realized = np.zeros(g.NH)
    unreal = np.zeros(g.NH)
    np.add.at(realized, t["b"].values, t["pnl"].values.astype(float))
    for pair, a, lh, sd, lv in zip(t["pair"].values, t["a"].values, t["legs_h"].values, t["side"].values, t["lev"].values):
        if not lh:
            continue
        op, cl = g.closes(pair)
        for leg in lh.split(";"):
            x, y, s = leg.split(":")
            s0, s1 = a + int(x), min(a + int(y), g.NH)
            if s1 <= s0 or s0 >= g.NH:
                continue
            px = op[s0]
            if not np.isfinite(px) or px <= 0:
                continue
            amt = float(s) * lv / px
            unreal[s0:s1] += np.nan_to_num(amt * (cl[s0:s1] - px) * sd)
    return np.cumsum(realized) + unreal


def pf(x) -> float:
    x = np.asarray(x, dtype=float)
    gain, loss = x[x > 0].sum(), -x[x < 0].sum()
    return float(gain / loss) if loss > 0 else float("inf")


def metrics(t: pd.DataFrame, full: bool = True) -> Dict:
    """Метрики цепочки (определения `gp_sum_tf.row`) + ликвидации, плечо, простой."""
    r: Dict = {}
    if t.empty:
        return {"N": 0}
    eq = equity_lev(t)
    ti = t[t["year"].isin(g.YEARS)]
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
    r["DD"] = float(max_dd(ti["close"], ti["pnl"]))
    r["DDe"] = float(g.dd_level(eq[: g.H_IS1]))
    r["mrg_pk"] = float(margin_peak(t))
    r["K2"] = r["mrg_pk"] + 2 * r["DD"]
    r["K2e"] = r["mrg_pk"] + 2 * r["DDe"]
    r["ret_K2"] = 100 * r["usd_y"] / r["K2"] if r["K2"] > 0 else float("nan")
    r["ret_K2e"] = 100 * r["usd_y"] / r["K2e"] if r["K2e"] > 0 else float("nan")
    s26 = g.YS[2026]
    r["DDe2026"] = float(g.dd_level(eq[s26], base=float(eq[s26.start - 1])))
    r["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
    if not full:
        return r
    r["feb_drop"] = float(eq[FEB1] - eq[FEB0])
    r["feb_share"] = float(-r["feb_drop"] / r["DDe2026"]) if r["DDe2026"] > 0 else float("nan")
    for y in g.YEARS_ALL:
        sl = g.YS[y]
        r[f"DDe{y}"] = float(g.dd_level(eq[sl], base=float(eq[sl.start - 1]) if sl.start > 0 else 0.0))
    lq = t[t["liq"]]
    lqi = lq[lq["year"].isin(g.YEARS)]
    r["liq_N"] = int(len(lqi))
    r["liq_N_all"] = int(len(lq))
    r["liq_share"] = float(len(lqi) / max(len(ti), 1))
    r["liq_S"] = float(lqi["pnl"].sum())
    lv = t["lev"].astype(float)
    r["lev_med"] = float(lv.median())
    r["lev_p10"] = float(lv.quantile(0.1))
    r["lev_p90"] = float(lv.quantile(0.9))
    r["lev_hist"] = " ".join(f"{int(k)}:{v}" for k, v in lv.value_counts().sort_index().items())
    r["force_N"] = int(t["reason"].astype(str).str.contains("force").sum())   # freqtrade: принудительные выходы (границы частей по времени / конец окна)
    cnt, _ = g.hourly(t)
    r["idle"] = float((cnt[: g.H_IS1] == 0).mean())
    r["pos_p95"] = float(np.quantile(cnt[: g.H_IS1], 0.95))
    r["pos_max"] = float(cnt[: g.H_IS1].max())
    return r


SIDE_KEYS = ("N_y", "usd_y", "PF2022", "PF2023", "PF2024", "PF2025", "PFavg", "PFmin", "DD", "DDe", "mrg_pk", "ret_K2e", "S2026", "PF2026", "N2026",
             "liq_N", "liq_share", "liq_S", "lev_med")


def side_metrics(t: pd.DataFrame) -> Dict:
    """Часть 5: метрики лонга (L_*) и шорта (S_*) — сделки цепочки «обе стороны», разложенные по стороне (как `gs_report`: эквити стороны — только её сделки)."""
    out: Dict = {}
    for s, nm in ((1, "L"), (-1, "S")):
        ts = t[t["side"] == s]
        m = metrics(ts.reset_index(drop=True)) if len(ts) else {}
        for k in SIDE_KEYS:
            out[f"{nm}_{k}"] = m.get(k, float("nan"))
    return out


REP_KEYS = ("usd_y", "N_y", "DD", "DDe", "ret_K2e", "PF2022", "PF2023", "PF2024", "PF2025", "S2026", "DDe2026")


def rep_check(ch: Dict, r: Dict, t: pd.DataFrame) -> str:
    """REP: метрики цепочки (обе / лонг / шорт) = `gp_report.metrics` по сделкам стенда части 4 (ключ rep «<тег>:<узел>») — как отчёт `gs_report`."""
    from gp_report import metrics as rep_metrics
    _, rt = g.load_series(f"x=stand:{ch['rep']}")
    out, worst = [], 0.0
    for s, nm in ((None, "обе"), (1, "лонг"), (-1, "шорт")):
        a = rt if s is None else rt[rt["side"] == s]
        b = t if s is None else t[t["side"] == s]
        ra, rb = rep_metrics(a.reset_index(drop=True)), metrics(b.reset_index(drop=True))
        keys = REP_KEYS if s is None else ("usd_y", "N_y", "ret_K2e", "PF2022", "PF2023", "PF2024", "PF2025", "S2026")
        diffs = {k: (rb[k], ra[k]) for k in keys if not (rb[k] == ra[k] or (np.isinf(rb[k]) and np.isinf(ra[k])))}
        mx = max((abs(x - y) for x, y in diffs.values() if np.isfinite(x) and np.isfinite(y)), default=0.0)
        worst = max(worst, mx)
        out.append(f"{nm}: {'=' if not diffs else ('≈ ' + format(mx, '.1e') if mx < 1e-6 else 'Δ ' + str(diffs))} (USDT/год {rb['usd_y']:+.1f} / {ra['usd_y']:+.1f}, "
                   f"K2′ {rb['ret_K2e']:.2f} / {ra['ret_K2e']:.2f})")
    verdict = "REP_OK" if worst < 1e-6 else "REP_FAIL"
    return f"отчёт части 4 {ch['rep']}: " + "; ".join(out) + f" → {verdict}"


def two_tf(t: pd.DataFrame) -> float:
    """Доля сделок, пересекающихся со сделкой ДРУГОГО ряда той же пары (G1: две позиции по паре)."""
    if t["src"].nunique() < 2:
        return 0.0
    hit = np.zeros(len(t), dtype=bool)
    for p, d in t.groupby("pair"):
        a, b, s = d["a"].values, np.maximum(d["b"].values, d["a"].values + 1), d["src"].to_numpy(dtype=object)
        m = (a[:, None] < b[None, :]) & (b[:, None] > a[None, :]) & (s[:, None] != s[None, :])
        hit[d.index.values] = m.any(axis=1)
    return float(hit.mean())


def decomp(E: pd.DataFrame, acc: np.ndarray, acc0: np.ndarray, v: np.ndarray, v0: np.ndarray) -> Dict:
    """kept / dropped / new против цепочки без лимита (N, Σ, PF по годам IS)."""
    s1, s0 = set(acc.tolist()), set(acc0.tolist())
    out = {}
    for nm, ix, vv in (("kept", np.array(sorted(s1 & s0), dtype=np.int64), v), ("dropped", np.array(sorted(s0 - s1), dtype=np.int64), v0),
                       ("new", np.array(sorted(s1 - s0), dtype=np.int64), v)):
        yr = E["year"].values[ix] if len(ix) else np.array([], dtype=int)
        pn = vv[ix] if len(ix) else np.array([])
        isy = np.isin(yr, g.YEARS)
        out[f"{nm}_N"] = int(isy.sum())
        out[f"{nm}_S"] = float(pn[isy].sum())
        out[f"{nm}_PF"] = " / ".join(f"{pf(pn[yr == y]):.2f}" for y in g.YEARS)
    return out


def run_chain(job: Tuple) -> List[Dict]:
    """Одна цепочка спецификации (+ автоматические A3; контроли A4 / отсев; разложение) → строки pf.csv."""
    ch, seed, out_dir = job
    E_all = _E_ALL
    t0 = time.time()
    ser = ch["series"]
    E = E_all[E_all["src"].isin(ser)].copy()
    E["sord"] = E["src"].map({s: k for k, s in enumerate(ser)})
    E = E.sort_values("sord", kind="stable").reset_index(drop=True)   # порядок рядов цепочки (как объединение `gp_sum_tf`: равные (вход, пара) — по ряду)
    join, limit, prio, liq = ch.get("join", "G1"), int(ch.get("limit", 0) or 0), ch.get("prio", "rank"), ch.get("liq", "path")
    order = order_of(E, prio, join)
    L = lev_vector(E, ch.get("lev", "3"))
    q, v = outcome(E, L, liq)
    res = chain(E, order, q, limit, join)
    t = trades_of(E, res["acc"], L, q, v)
    r = {"name": ch["name"], "series": "+".join(ser), "join": join, "limit": limit, "prio": prio, "lev": json.dumps(ch.get("lev", "3"), ensure_ascii=False),
         "liq": liq, **metrics(t)}
    r.update(side_metrics(t))
    c = res["cnt"]
    r.update({"attempts": c["attempts"], "skip_lim": c["lim"], "skip_cross": c["cross"], "skip_pause": c["pause"],
              "skip_share": c["lim"] / c["attempts"] if c["attempts"] else 0.0, "two_tf": two_tf(t) if join == "G1" else float("nan")})
    if join in ("G2", "G3a") and len(res["cross"]):
        cx = res["cross"]
        yr = E["year"].values[cx]
        r["cross_N_IS"] = int(np.isin(yr, g.YEARS).sum())
        r["cross_S_IS"] = float(v[cx][np.isin(yr, g.YEARS)].sum())
        r["cross_PF"] = pf(v[cx][np.isin(yr, g.YEARS)])
    rows = [r]
    need0 = limit > 0 and (int(ch.get("decomp", 0)) or int(ch.get("draws_skip", 0)))
    if need0:                                                     # та же цепочка без лимита
        res0 = chain(E, order, q, 0, join)
        if int(ch.get("decomp", 0)):
            r.update(decomp(E, res["acc"], res0["acc"], v, v))
        dk = int(ch.get("draws_skip", 0))
        qs = r["skip_share"]
        if dk > 0 and qs > 0:
            ks, us = [], []
            for d in range(dk):
                rp = chain(E, order, q, 0, join, skip_p=qs, rng=np.random.default_rng(seed + 7919 * d))
                mp = metrics(trades_of(E, rp["acc"], L, q, v), full=False)
                ks.append(mp["ret_K2e"])
                us.append(mp["usd_y"])
            ks = np.array(ks)
            r["skip_K2e_p50"], r["skip_K2e_p95"] = float(np.median(ks)), float(np.quantile(ks, 0.95))
            r["skip_K2e_pct"] = float(100 * (ks < r["ret_K2e"]).mean())
            r["skip_usd_p50"] = float(np.median(us))
    da4 = int(ch.get("draws_a4", 0))
    if da4 > 0:                                                   # A4: плечи перемешаны между принятыми сделками (цепочка та же)
        acc = res["acc"]
        ks, lqn = [], []
        for d in range(da4):
            Lp = L.copy()
            Lp[acc] = np.random.default_rng(seed + d).permutation(L[acc])
            qp, vp = outcome(E, Lp, liq)
            tp = trades_of(E, acc, Lp, qp, vp)
            mp = metrics(tp, full=False)
            ks.append(mp["ret_K2e"])
            lqn.append(int((qp[acc] >= 0).sum()))
            if d < 2:
                r[f"a4_s{seed + d}_K2e"] = mp["ret_K2e"]
        ks = np.array(ks)
        r["a4_K2e_p50"], r["a4_K2e_p95"] = float(np.median(ks)), float(np.quantile(ks, 0.95))
        r["a4_K2e_pct"] = float(100 * (ks < r["ret_K2e"]).mean())
        r["a4_liq_med"] = float(np.median(lqn))
    if int(ch.get("a3", 0)):                                      # A3: фикс. плечо = медиане назначений принятых сделок
        med = int(round(float(np.median(L[res["acc"]]))))
        L3 = np.full(len(E), med, dtype=np.int64)
        q3, v3 = outcome(E, L3, liq)
        res3 = chain(E, order, q3, limit, join)
        t3 = trades_of(E, res3["acc"], L3, q3, v3)
        r3 = {"name": ch["name"] + "·A3", "series": r["series"], "join": join, "limit": limit, "prio": prio, "lev": f"фикс {med} (медиана)", "liq": liq,
              **metrics(t3), **side_metrics(t3)}
        c3 = res3["cnt"]
        r3.update({"attempts": c3["attempts"], "skip_lim": c3["lim"], "skip_cross": c3["cross"], "skip_pause": c3["pause"],
                   "skip_share": c3["lim"] / c3["attempts"] if c3["attempts"] else 0.0})
        rows.append(r3)
        r["a3_med"] = med
        r["a3_K2e"] = r3["ret_K2e"]
    if ch.get("ref"):                                             # сверка с прямым прогоном стенда (ключи lev / liq): пара, бар, сторона, причина, P&L (1e-6)
        tag, node = ch["ref"].rsplit(":", 1)
        rt = pd.read_feather(os.path.join(OUT, tag, "trades.feather"))
        rt = rt[rt["node"] == int(node)].copy()
        rt["open"] = pd.to_datetime(rt["open"], utc=True)
        rt = rt[rt["pair"].isin(g.ALL36) & (rt["open"] >= g.T0) & (rt["open"] < g.TE)]
        rt = rt[rt["open"].dt.year >= rt["pair"].map(g.FIRST_YEAR).fillna(2022).astype(int)]
        mine = {(p, int(i), int(s)): (str(rs), float(x)) for p, i, s, rs, x in zip(t["pair"], t["i"], t["side"], t["reason"], t["pnl"])}
        theirs = {(p, int(i), int(s)): (str(rs), float(x)) for p, i, s, rs, x in zip(rt["pair"], rt["i"], rt["side"], rt["reason"], rt["pnl"])}
        both = set(mine) & set(theirs)
        same_r = sum(mine[k][0] == theirs[k][0] for k in both)
        dmax = max((abs(mine[k][1] - theirs[k][1]) for k in both), default=0.0)
        r["ref_cmp"] = (f"стенд {ch['ref']}: сделок {len(mine)} / {len(theirs)}, общих {len(both)}, причина совпала {same_r}, max |ΔP&L| {dmax:.2e}, "
                        f"Σ {t['pnl'].sum():.2f} / {rt['pnl'].sum():.2f}, ликв. {int((t['reason'] == 'liq').sum())} / {int((rt['reason'] == 'liq').sum())} → "
                        f"{'STAND_OK' if len(both) == len(mine) == len(theirs) and same_r == len(both) and dmax < 1e-6 else 'STAND_DIFF'}")
        print(f"  {ch['name']}: {r['ref_cmp']}", flush=True)
    if ch.get("rep"):                                             # часть 5: регрессия «плечо 3 = отчёт части 4»
        r["rep_cmp"] = rep_check(ch, r, t)
        print(f"  {ch['name']}: {r['rep_cmp']}", flush=True)
    if int(ch.get("export", 0)):
        t.to_feather(os.path.join(out_dir, f"trades_{ch['name']}.feather"))
    print(f"  {ch['name']}: N/год {r['N_y']:.0f} USDT/год {r['usd_y']:+.0f} DD {r['DD']:.0f} / экв. {r['DDe']:.0f} пик {r['mrg_pk']:.0f} K2′ {r['ret_K2e']:.1f} % "
          f"ликв. {r['liq_N']} ({time.time() - t0:.0f} с)", flush=True)
    return rows


# ----------------------------------------------------------------------------------------------
# Отчёт
# ----------------------------------------------------------------------------------------------
def fnum(x, nd: int = 0) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    if isinstance(x, float) and np.isinf(x):
        return "∞"
    return f"{x:,.{nd}f}".replace(",", " ")


def md_rows(rows: List[Dict]) -> List[str]:
    L = ["| цепочка | ряды · способ | лимит · приоритет | плечо (мед, p10–p90) | гейт | 2022: Σ · PF · N | 2023 | 2024 | 2025 | PF ср / мин | USDT/год | N/год | "
         "DD закр. / экв. | пик маржи | доход K2 / **K2′** | ликв. IS N (доля) · Σ | пропуски: лимит / пара / пауза | 2026: Σ · PF · DD экв. · доля 5–6 фев | контроль |",
         "|---|---|---|---|---|---|---|---|---|---|---:|---:|---|---:|---|---|---|---|---|"]
    for r in rows:
        if not r.get("N_y") and r.get("N") == 0:
            L.append(f"| {r['name']} | нет сделок |")
            continue
        ys = " | ".join(f"{fnum(r[f'S{y}'])} · {fnum(r[f'PF{y}'], 2)} · {r[f'N{y}']}" for y in g.YEARS)
        gate = "M" if r["gateM"] else ("A" if r["PFmin"] >= 1.2 else "✗")
        ctrl = []
        if "a4_K2e_p95" in r and r["a4_K2e_p95"] == r["a4_K2e_p95"]:
            ctrl.append(f"A4 p95 {fnum(r['a4_K2e_p95'], 1)} (перц. {fnum(r['a4_K2e_pct'])}), ликв. мед {fnum(r['a4_liq_med'])}")
        if "a3_K2e" in r and r["a3_K2e"] == r["a3_K2e"]:
            ctrl.append(f"A3 фикс {r['a3_med']}: {fnum(r['a3_K2e'], 1)}")
        if "skip_K2e_p95" in r and r["skip_K2e_p95"] == r["skip_K2e_p95"]:
            ctrl.append(f"отсев p95 {fnum(r['skip_K2e_p95'], 1)} (перц. {fnum(r['skip_K2e_pct'])})")
        if "kept_N" in r and r["kept_N"] == r["kept_N"]:
            ctrl.append(f"kept {r['kept_N']} / {fnum(r['kept_S'])} ({r['kept_PF']}); dropped {r['dropped_N']} / {fnum(r['dropped_S'])} ({r['dropped_PF']}); "
                        f"new {r['new_N']} / {fnum(r['new_S'])}")
        if r.get("two_tf") == r.get("two_tf") and r.get("two_tf"):
            ctrl.append(f"сделок с другим ТФ той же пары {100 * r['two_tf']:.1f} %")
        if r.get("cross_N_IS"):
            ctrl.append(f"пропущено «пара занята» IS {r['cross_N_IS']} · Σ {fnum(r['cross_S_IS'])} · PF {fnum(r['cross_PF'], 2)}")
        L.append(f"| {r['name']} | {r['series']} · {r['join']} | {r['limit'] or '—'} · {r['prio']} | {fnum(r['lev_med'])} ({fnum(r['lev_p10'])}–{fnum(r['lev_p90'])}) | {gate} | "
                 f"{ys} | {fnum(r['PFavg'], 2)} / {fnum(r['PFmin'], 2)} | {fnum(r['usd_y'])} | {fnum(r['N_y'])} | {fnum(r['DD'])} / {fnum(r['DDe'])} | {fnum(r['mrg_pk'])} | "
                 f"{fnum(r['ret_K2'], 1)} / **{fnum(r['ret_K2e'], 1)} %** | {r['liq_N']} ({100 * r['liq_share']:.2f} %) · {fnum(r['liq_S'])} | "
                 f"{r.get('skip_lim', 0)} / {r.get('skip_cross', 0)} / {r.get('skip_pause', 0)} | "
                 f"{fnum(r['S2026'])} · {fnum(r['PF2026'], 2)} · {fnum(r['DDe2026'])} · {fnum(100 * r['feb_share'] if r['feb_share'] == r['feb_share'] else float('nan'))} % | "
                 f"{'; '.join(ctrl) or '—'} |")
    return L


def md_side_rows(rows: List[Dict]) -> List[str]:
    """Часть 5: таблица «цепочка × сторона» — PF по годам, ср / мин, USDT/год, N/год, DD закр. / экв., K2′ стороны, ликвидации, 2026."""
    L = ["| цепочка | сторона | PF 22 / 23 / 24 / 25 | PF ср / мин | USDT/год | N/год | DD закр. / экв. | K2′ стороны | плечо мед. | ликв. IS N (доля) · Σ | 2026: Σ · PF · N |",
         "|---|---|---|---|---:|---:|---|---:|---:|---|---|"]
    for r in rows:
        if not r.get("N_y"):
            continue
        for nm, ru in (("L", "лонг"), ("S", "шорт")):
            if not r.get(f"{nm}_N_y") or r.get(f"{nm}_N_y") != r.get(f"{nm}_N_y"):
                L.append(f"| {r['name']} | {ru} | нет сделок |  |  |  |  |  |  |  |  |")
                continue
            pfs = " / ".join(fnum(r[f"{nm}_PF{y}"], 2) for y in g.YEARS)
            L.append(f"| {r['name']} | {ru} | {pfs} | {fnum(r[f'{nm}_PFavg'], 2)} / {fnum(r[f'{nm}_PFmin'], 2)} | {fnum(r[f'{nm}_usd_y'])} | {fnum(r[f'{nm}_N_y'])} | "
                     f"{fnum(r[f'{nm}_DD'])} / {fnum(r[f'{nm}_DDe'])} | {fnum(r[f'{nm}_ret_K2e'], 1)} % | {fnum(r[f'{nm}_lev_med'])} | "
                     f"{r[f'{nm}_liq_N']} ({100 * r[f'{nm}_liq_share']:.2f} %) · {fnum(r[f'{nm}_liq_S'])} | "
                     f"{fnum(r[f'{nm}_S2026'])} · {fnum(r[f'{nm}_PF2026'], 2)} · {r[f'{nm}_N2026']} |")
    return L


def stops_md(R: Dict[str, pd.DataFrame], E_all: pd.DataFrame, acc0: Dict[str, np.ndarray]) -> List[str]:
    """Доли стопа первого входа p10 / p50 / p90 и назначения плеча от ATR (cap 10 / 15) по принятым сделкам рядов без лимита (IS 2022–2025)."""
    L = ["| ряд | ТФ | сделок IS | стоп, % цены: p10 / p50 / p90 | плечо от ATR cap 10: медиана · гистограмма | cap 15: медиана · гистограмма | D(L) при mmr 1 %: 5× / 10× / 15× |",
         "|---|---|---:|---|---|---|---|"]
    for lab, ix in acc0.items():
        d = E_all.iloc[ix]
        d = d[d["year"].isin(g.YEARS)]
        if not len(d) or d["sfrac"].isna().all():
            L.append(f"| {lab} | — | {len(d)} | нет данных о стопе |  |  |  |")
            continue
        sf = 100 * d["sfrac"].astype(float)
        l10 = [lev_atr(a, m, int(s), 10) for a, m, s in zip(d["sfrac"], d["mmr"], d["side"])]
        l15 = [lev_atr(a, m, int(s), 15) for a, m, s in zip(d["sfrac"], d["mmr"], d["side"])]
        h10 = " ".join(f"{k}:{v}" for k, v in pd.Series(l10).value_counts().sort_index().items())
        h15 = " ".join(f"{k}:{v}" for k, v in pd.Series(l15).value_counts().sort_index().items())
        L.append(f"| {lab} | {d['tf'].iloc[0]} | {len(d)} | {sf.quantile(.1):.1f} / {sf.quantile(.5):.1f} / {sf.quantile(.9):.1f} | {np.median(l10):.0f} · {h10} | "
                 f"{np.median(l15):.0f} · {h15} | {100 * dliq(5, .01, 1):.1f} / {100 * dliq(10, .01, 1):.1f} / {100 * dliq(15, .01, 1):.1f} % |")
    return L


PSUM_KEYS = ["usd_y", "DD", "DDe", "mrg_pk", "K2e", "ret_K2e", "PF2022", "PF2023", "PF2024", "PF2025", "S2026", "DDe2026", "N_y"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    od = os.path.join(OUT, a.out)
    os.makedirs(od, exist_ok=True)
    t0 = time.time()
    log: List[str] = []
    R: Dict[str, pd.DataFrame] = {}
    for lab, sp in spec["series"].items():
        if "post" in sp:
            continue
        R[lab] = prep_cand(lab, build_cand(lab, sp, a.workers, log))
    for lab, sp in spec["series"].items():
        if "post" in sp:
            R[lab] = prep_post(lab, sp, R)
            share = float(R[lab]["sfrac"].notna().mean()) if len(R[lab]) else 0.0
            log.append(f"{lab}: готовые сделки {sp['post']} ({len(R[lab])}){'; стоп / ранг из ' + sp['stop_from'] + f' — найдены у {100 * share:.1f} % сделок (нет — плечо 3)' if sp.get('stop_from') else ''}")
            print(log[-1], flush=True)
    E_all = pd.concat(list(R.values()), ignore_index=True)
    # регрессия REG: цепочка без лимита, плечо 3 = trades.feather стенда (ряды cand с ref)
    reg = list(log)
    acc0: Dict[str, np.ndarray] = {}
    for lab, sp in spec["series"].items():
        E = E_all[E_all["src"] == lab].copy()
        E["sord"] = 0
        idx_glob = E.index.values
        E = E.reset_index(drop=True)
        L3 = np.full(len(E), 3, dtype=np.int64)
        q, v = outcome(E, L3, "path")
        res = chain(E, order_of(E, "rank", "G1"), np.full(len(E), -1, dtype=np.int64), 0, "G1")
        acc0[lab] = idx_glob[res["acc"]]
        if sp.get("ref"):
            tag, node = sp["ref"].rsplit(":", 1)
            rt = pd.read_feather(os.path.join(OUT, tag, "trades.feather"))
            rt = rt[rt["node"] == int(node)].copy()
            rt["open"] = pd.to_datetime(rt["open"], utc=True)
            rt = rt[rt["pair"].isin(g.ALL36) & (rt["open"] >= g.T0) & (rt["open"] < g.TE)]
            rt = rt[rt["open"].dt.year >= rt["pair"].map(g.FIRST_YEAR).fillna(2022).astype(int)]
            mine = sorted((p, int(i), int(s), int(j), round(float(x), 9), str(rs)) for p, i, s, j, x, rs in
                          zip(E["pair"].values[res["acc"]], E["i"].values[res["acc"]], E["side"].values[res["acc"]], E["jx"].values[res["acc"]],
                              E["pnl"].values[res["acc"]], E["reason"].values[res["acc"]]))
            theirs = sorted((p, int(i), int(s), int(j), round(float(x), 9), str(rs)) for p, i, s, j, x, rs in
                            zip(rt["pair"], rt["i"], rt["side"], rt["jx"], rt["pnl"], rt["reason"]))
            ok = mine == theirs
            reg.append(f"REG {lab} = {sp['ref']}: {'REG_OK' if ok else 'REG_FAIL'} (сделок {len(mine)} / {len(theirs)})")
            if not ok:
                sa, sb = set(mine), set(theirs)
                reg.append(f"    только у gv: {sorted(sa - sb)[:4]}; только у стенда: {sorted(sb - sa)[:4]}")
            print(reg[-1], flush=True)
    stl = stops_md(R, E_all, acc0)
    open(os.path.join(od, "stops.md"), "w").write("# Доли стопа первого входа и назначения плеча от ATR (принятые сделки рядов без лимита, IS 2022–2025)\n\n" + "\n".join(stl) + "\n")
    # цепочки
    global _E_ALL
    _E_ALL = E_all                                                # события — воркерам через fork (без пересылки)
    jobs = [(ch, a.seed, od) for ch in spec.get("chains", [])]
    rows: List[Dict] = []
    if jobs:
        with get_context("fork").Pool(min(a.workers, len(jobs))) as pool:
            for rr in pool.imap(run_chain, jobs):
                rows += rr
    # PSUM: метрики = строка p_sum (побайтно)
    ps_path = os.path.join(OUT, "p_sum", "summary.csv")
    if os.path.exists(ps_path):
        PS = pd.read_csv(ps_path, float_precision="round_trip").set_index("ряд")
        for ch, r in zip(spec.get("chains", []), [x for x in rows if not x["name"].endswith("·A3")]):
            if not ch.get("psum"):
                continue
            if ch["psum"] not in PS.index:
                reg.append(f"PSUM {ch['name']}: нет ряда «{ch['psum']}» в p_sum")
                continue
            ref = PS.loc[ch["psum"]]
            diffs = {k: (r[k], float(ref[k])) for k in PSUM_KEYS if not (r[k] == float(ref[k]) or (np.isinf(r[k]) and np.isinf(float(ref[k]))))}
            mx = max((abs(x - y) for x, y in diffs.values() if np.isfinite(x) and np.isfinite(y)), default=0.0)
            reg.append(f"PSUM {ch['name']} = «{ch['psum']}»: {'PSUM_OK' if not diffs else ('PSUM_≈ (max |Δ| ' + format(mx, '.2e') + ')' if mx < 1e-6 else 'PSUM_FAIL')}"
                       + (f" {diffs}" if diffs and mx >= 1e-6 else ""))
            print(reg[-1], flush=True)
    pd.DataFrame(rows).to_csv(os.path.join(od, "pf.csv"), index=False)
    reg += [f"STAND {r['name']}: {r['ref_cmp']}" for r in rows if r.get("ref_cmp")]
    reg += [f"REP {r['name']}: {r['rep_cmp']}" for r in rows if r.get("rep_cmp")]
    head = [f"# {a.title or 'Grid 1h / 4h, часть 5 — портфельные цепочки (слои капитала)'} ({a.out})", "",
            "Стейк (маржа) 100 USDT на ногу при любом плече; IS 2022–2025, 2026 — один взгляд (входы до 13.10.2026); стенд slip 0.02 % × 2, ft — freqtrade без проскальзывания.",
            "K2′ = пик маржи + 2 × DD эквити (часовой, с открытыми ногами); ликвидации — модель path (уровень ближе стопа — ликвидация, потеря маржи ноги).", "",
            "Ряды: " + "; ".join(f"`{k}` = {json.dumps(v, ensure_ascii=False)}" for k, v in spec["series"].items()), "", "Регрессии:", ""] + [f"- {x}" for x in reg] + [""]
    open(os.path.join(od, "regression.txt"), "w").write("\n".join(reg) + "\n")
    open(os.path.join(od, "pf.md"), "w").write("\n".join(head + md_rows(rows) + ["", "## По сторонам", ""] + md_side_rows(rows)
                                                         + ["", "## Стопы и плечо от ATR", ""] + stl) + "\n")
    print(f"готово за {time.time() - t0:.0f} с → {od}", flush=True)


if __name__ == "__main__":
    main()
