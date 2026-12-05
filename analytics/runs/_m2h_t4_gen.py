#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — генератор конфигов ЭШЕЛОНА 4 (OP, SUI; сид 42, каденция переобучения 30 дней).
КОПИЯ `_m2h_t3_gen.py` (эшелон 3, не меняется): пары OP / SUI, чемпион SUI — якорь фазы 1a (`v2b_sui_r*`), каталог `analytics/runs/m2h/t4/`,
префикс имён `t4`. Главное отличие эшелона 4 — ОКНА ЛЕТ ПО ПАРЕ И КЛАССУ (бриф §1.1, `_m2h_t4_win.py`): OP без ML 2023–2025 / с ML 2024–2025,
SUI без ML 2024–2025 / с ML 2025; 2026 — вне отбора. Везде, где эшелон 3 брал общие YEARS / IS (выбор каркаса, Т1, лучший фильтр 1b, окно
лабораторий, hold-out), берётся окно пары: лаборатория = IS без ML (OP 20230101–20260101, SUI 20240101–20260101), hold-out —
OP 20230101–20250101, SUI 20240101–20250101 (отбор на 2024 — один год, пометка).
Ниже — шапка эшелона 3 (логика та же). Копия `_m2h_t2_gen.py` (эшелон 2, не меняется) с заменой пар / чемпионов / каталога и префикса имён `t2` → `t3`. Отличия логики (бриф Tier3):
  • `eq_pfmin` — экв. по формуле брифа §1: 100·Σ USDT / Σ стейков × сделок/год (IS 2022–2025), а не среднее годовых;
  • фаза 1c (`g1c`) — без точек докупки ir1 / ir2: докупка считается сеткой k × m (`_m2h_t4_ix_gen.py`, ir1 = точка сетки 0.35 / 2);
  • `SOLO_RE` допускает цифры в имени пары (`1inch`, `1000shib`).

Журнал `user-data-ai/strategies/MACross_2h_Pairs_Tier4_Research.md` §4 (ступени, фазы, редкие сетки). Все имена — с префикса `t4`.
Реестр каркасов — `analytics/runs/m2h/t4/frames.json`: `<PAIR>` → {"anchor": чемпион v2b, "ch": каркас фазы 1,
"h": {"mae": [H p50, H p80], "sl": H p80} — горизонты меток из статистики стопов каркаса}; каркас = {kind, short, long, sl, tp, mb}.
ML-конфиги — только из шаблона `t2_ml_template` (каденция 30: `backtest_period_days 30`, `live_retrain_hours 720`) — проверяется
при записи каждого ML-конфига.

Режимы (docker на VPS-2, пути /freqtrade/...):
  --mode p1      фаза 1: база без ML — якорь (чемпион v2b) ± 1 шаг по осям (вид средней, крест, стоп, тейк, барьер) + справочные
                 ячейки (ZEC e5/20 3/6 hb36; якорь с барьером 72 и 96) → `t4p1_<пара>_<каркас>`, очередь `t4/p1/run_queue_t4p1.tsv`.
  --mode choose  итог фазы 1 по zip: каркас «чемпион» = max PF ср IS-годов при ≥ 40 крестов/год (минимум IS) и Σ IS > 0, равенство
                 (до 0.01) → якорь; справочные ячейки в выбор не входят, если не совпали с соседом; статистика базы каркаса (Т1):
                 время до стопа p50 / p80 (баров), доли стопов / тейков / барьера, 2026 по месяцам → горизонты меток в frames.json.
  --mode g1b     фаза 1b: фильтры состояния на базе «чемпион» (vs67, dq67, em40 / em50 / em60), барьер ± 1 шаг, `runner_mode th` →
                 `t4g_<пара>_<тег>` (барьер, совпавший с конфигом фазы 1, не дублируется), очередь и контроли `t4/g1b/`.
  --mode g1c     фаза 1c (бриф Tier4 §4): слои на базе без ML — сайзинг нед. 2.0/0.5 и 2.0/0.25 (докупка — сеткой `_m2h_t4_ix_gen.py`),
                 L1 / L2 (барьер 72; и с барьером каркаса, если ≠ 72), L1 / L2 + лучший фильтр 1b, `th` + L1 → `t4s_<пара>_<тег>`, `t4/g1c/`.
  --mode fl      YAML Feature Lab под метки фазы 2 и AUC (ёмкость 14, окно 2022–2025, маска креста каркаса) → `t2_<пара>_<метка>`,
                 список `t4/fl/<list>.tsv` (пара, yaml, крест).
  --mode auc     фаза 0: ML-конфиги с gate none (сделки = база, предсказания сохраняются) — `t4a_<пара>_m6s24` (mae H6 + sl H24)
                 и `t4a_<пара>_m12r24` (mae H12 + r H24) → список `t4/p0/auc.list`.
  --mode u2      скрин U2: S1 (and_up r24 c25 + mae12 c40) / S2 (and_up r36 c50 + mae12 c25) × L1 / L2 (сайзинг, докупка, барьер 72,
                 L2 + trailc 4) на каркасе «чемпион» + контроли без ML (база с теми же слоями L1 / L2) → `t4u_*`, `t4ub_*`, очередь `t4/u2/`.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path

import yaml

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
FL_DIR = ROOT / "analytics/feature_lab/configs"
OUT = ROOT / "analytics/runs/m2h/t4"
FRAMES = OUT / "frames.json"
ZDIR = ROOT / "backtest_results/m2h/m2h"
ML_TEMPLATE = "t2_ml_template"                 # каденция 30 (решение пользователя 08.10.2026)
FL_TEMPLATE = "zec3_e520_slf"                  # ZEC-шаблон Feature Lab (ёмкость 14, группы трёх блоков)

PAIRS = ("OP", "SUI")
# OP — чемпион v2b (`v2b_op_r2`: EMA 10/40, 3/6, hb48); SUI — якорь фазы 1a (правило v2 select с IS 2024–2025, `runs/t4p1a.log`)
CHAMPIONS = {"OP": "v2b_op_r2", "SUI": "v2b_sui_r1"}
CROSSES = ((5, 20), (8, 34), (10, 40), (10, 50), (12, 48), (20, 100))
KINDS = ("ema", "sma", "wma")
SLS = (1.0, 1.5, 2.0, 2.5, 3.0, 4.0)
TPS = (3.0, 4.0, 5.0, 6.0, 8.0)
MBS = (12, 24, 36, 48, 72, 96)
GRID_MAE = (4, 6, 8, 12, 18, 24, 36)
GRID_SL = (6, 12, 24, 36, 48)
import sys as _sys
_sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import is_years, years as win_years   # noqa: E402  окна по паре и классу (бриф §1.1)
LAB_TR = {"OP": "20230101-20260101", "SUI": "20240101-20260101"}     # окно лаборатории = IS-годы без ML пары (бриф §4, фаза 2)
HO_TR = {"OP": "20230101-20250101", "SUI": "20240101-20250101"}      # hold-out наборов: отбор OP 2023–2024, SUI 2024 (фаза 5)
STOP_REASONS = ("stop_loss", "trailing_stop_loss")
G1B_FILTERS = ("vs67", "dq67", "em40", "em50", "em60")
U2_S = {"s1": {"gate": "and_up", "label_bars": 24, "pred_quantile": 0.25, "pred_quantile_2": 0.4, "r": "r24"},
        "s2": {"gate": "and_up", "label_bars": 36, "pred_quantile": 0.5, "pred_quantile_2": 0.25, "r": "r36"}}
U2_L = {"l1": {"sizing": {"wtrend": {"up": 2.0, "down": 0.5}},
               "intra": {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0, "trigger": "rate"}, "max_bars": 72},
        "l2": {"sizing": {"wtrend": {"up": 2.0, "down": 0.25}},
               "intra": {"enabled": True, "pullback_atr": 0.15, "target_atr": 1.5, "trigger": "rate"}, "max_bars": 72,
               "runner_mode": "trailc", "runner_trail_atr": 4.0}}


def ftag(f: dict) -> str:
    """Тег каркаса: w10_50_s3t4_h72 (стоп/тейк без «.0»)."""
    return f"{f['kind'][0]}{f['short']}_{f['long']}_s{f['sl']:g}t{f['tp']:g}_h{f['mb']}"


def frame_of(cfg: dict) -> dict:
    m = cfg["macross"]
    return {"kind": m["kind"], "short": int(m["short"]), "long": int(m["long"]),
            "sl": float(m["sl_mult"]), "tp": float(m["tp_mult"]), "mb": int(m["max_bars"])}


def load_frames() -> dict:
    return json.loads(FRAMES.read_text()) if FRAMES.exists() else {}


def save_frames(fr: dict) -> None:
    FRAMES.write_text(json.dumps(fr, indent=2, ensure_ascii=False) + "\n")


def neighbours(seq: tuple, v) -> list:
    i = list(seq).index(v)
    return [seq[j] for j in (i - 1, i + 1) if 0 <= j < len(seq)]


def p1_name(p: str, f: dict, suf: str = "") -> str:
    return f"t4p1_{p.lower()}_{ftag(f)}{suf}"


def base_cfg(p: str, f: dict, extra: dict | None = None) -> dict:
    """База без ML (MACrossBaseline_2h) на каркасе `f` — копия конфига чемпиона v2b пары с заменой блока `macross`."""
    c = json.loads((CDIR / f"{CHAMPIONS[p]}.json").read_text())
    c["macross"] = {"kind": f["kind"], "short": f["short"], "long": f["long"],
                    "sl_mult": f["sl"], "tp_mult": f["tp"], "max_bars": f["mb"], **(extra or {})}
    return c


def write_batch(tag: str, sub: str, items: list[tuple], write: bool, no_queue: set[str] | None = None) -> None:
    """items: (пара, имя, конфиг, контроль, блок, модель). Очередь `t4/<sub>/run_queue_<tag>.tsv`, контроли `controls_<tag>.csv`.
    no_queue (эшелон 4, бриф §4 фаза 4): имена, которые пишутся как конфиги и входят в контроли, но НЕ в очередь (комбо = точка оси — zip копируется)."""
    d = OUT / sub
    d.mkdir(parents=True, exist_ok=True)
    q, ctl, nrun = [], ["cfg,pair,control,block"], 0
    for p, name, c, control, blk, model in items:
        c["bot_name"] = f"MACross-2H-{name}"
        if "freqai" in c:
            fq = c["freqai"]
            fq["identifier"] = name
            assert fq["backtest_period_days"] == 30 and fq["live_retrain_hours"] == 720, f"{name}: каденция ≠ 30"
            assert fq["model_training_parameters"]["seed"] == 42, f"{name}: сид ≠ 42"
        if write:
            (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
        if no_queue and name in no_queue:
            ctl.append(f"{name},{p},{control},{blk}")
            continue
        q.append(f"{tag.upper()}\tm2h/{name}\t-\t{model}\n")
        nrun += len(win_years(p, model != "base"))
        ctl.append(f"{name},{p},{control},{blk}")
    if write:
        (d / f"run_queue_{tag}.tsv").write_text("".join(q))
        (d / f"controls_{tag}.csv").write_text("\n".join(ctl) + "\n")
    print(f"{tag}: {len(q)} конфигов, {nrun} прогонов (годы по паре и классу)")


# ── фаза 1 ───────────────────────────────────────────────────────────────────────────────────────────────────────────────

def mode_p1(pairs: list[str], write: bool, tag: str = "t4p1") -> None:
    frames, items, n_by, refs = load_frames(), [], {}, {}
    for p in pairs:
        a = frame_of(json.loads((CDIR / f"{CHAMPIONS[p]}.json").read_text()))
        frames.setdefault(p, {})["anchor"] = a
        plan: dict[str, tuple[dict, str]] = {}

        def put(f: dict, blk: str) -> None:
            plan.setdefault(p1_name(p, f), (f, blk))

        put(a, "anchor")
        for k in KINDS:
            if k != a["kind"]:
                put({**a, "kind": k}, "kind")
        i = CROSSES.index((a["short"], a["long"]))
        for j in (i - 1, i + 1):
            if 0 <= j < len(CROSSES):
                put({**a, "short": CROSSES[j][0], "long": CROSSES[j][1]}, "cross")
        for v in neighbours(SLS, a["sl"]):
            put({**a, "sl": v}, "sl")
        for v in neighbours(TPS, a["tp"]):
            put({**a, "tp": v}, "tp")
        for v in neighbours(MBS, a["mb"]):
            put({**a, "mb": v}, "mb")
        put({"kind": "ema", "short": 5, "long": 20, "sl": 3.0, "tp": 6.0, "mb": 36}, "ref_zec")   # справочная ZEC-ячейка
        for mb in (72, 96):                                                                    # якорь с барьером 72 / 96
            put({**a, "mb": mb}, "ref_mb")
        n_by[p] = len(plan)
        refs[p] = [n for n, (_, b) in plan.items() if b.startswith("ref")]
        for name, (f, blk) in plan.items():
            items.append((p, name, base_cfg(p, f), p1_name(p, a), blk, "base"))
        frames[p]["p1_frames"] = {n: f for n, (f, _) in plan.items()}
        frames[p]["p1_blocks"] = {n: b for n, (_, b) in plan.items()}
    write_batch(tag, "p1", items, write)
    if write:
        save_frames(frames)
    print(f"по парам: {n_by}")


def zip_trades(cfg: str, year: int) -> list[dict] | None:
    import zipfile
    z = ZDIR / f"{cfg}_{year}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    return [t for s in d["strategy"].values() for t in s["trades"]]


def year_stats(tr: list[dict]) -> tuple[float, float, int]:
    pa = [float(t["profit_abs"]) for t in tr]
    gp, gl = sum(x for x in pa if x > 0), -sum(x for x in pa if x < 0)
    return sum(pa), (gp / gl if gl > 0 else (9.99 if gp > 0 else float("nan"))), len(pa)


def to_grid(v: float, grid: tuple) -> int:
    """Ближайшая точка сетки (равенство расстояний → большая)."""
    return min(grid, key=lambda g: (abs(g - v), -g))


def mode_choose(pairs: list[str], write: bool) -> None:
    import numpy as np
    import pandas as pd
    frames = load_frames()
    cr = pd.read_csv(OUT / "p0" / "p0_crosses.csv")
    rows, t1 = [], []
    for p in pairs:
        fr = frames[p]
        a = fr["anchor"]
        YEARS, IS = win_years(p, False), is_years(p, False)       # окно без ML пары
        best = None
        for name, f in fr["p1_frames"].items():
            blk = fr["p1_blocks"][name]
            ys = {y: zip_trades(name, y) for y in YEARS}
            st = {y: year_stats(ys[y]) for y in YEARS if ys[y] is not None}
            pfs = [st[y][1] for y in IS if y in st]
            s_is = sum(st[y][0] for y in IS if y in st)
            n_is = sum(st[y][2] for y in IS if y in st)
            ck = f"{f['kind'][0]}{f['short']}/{f['long']}"
            crow = cr[(cr.pair == p) & (cr.cross == ck)]
            cmin = int(crow["min_IS"].iloc[0]) if len(crow) else -1
            pf_avg = float(np.mean([min(x, 10.0) for x in pfs])) if len(pfs) == len(IS) else float("nan")
            eligible = (not blk.startswith("ref")) and cmin >= 40 and s_is > 0 and len(pfs) == len(IS)
            row = {"pair": p, "cfg": name, "block": blk, "frame": ftag(f), "crosses_min_IS": cmin, "sum_IS": round(s_is, 1),
                   "N_year_IS": round(n_is / len(IS), 1), "IS": f"{IS[0]}–{IS[-1]}", "PF_avg_IS": round(pf_avg, 3), "PF_min_IS": round(min(pfs), 3) if pfs else None,
                   **{str(y): (f"{st[y][0]:+.0f}/{st[y][1]:.2f}/{st[y][2]}" if y in st else "—") for y in YEARS},
                   "eligible": eligible}
            rows.append(row)
            if eligible:
                key = (round(pf_avg, 2), name == p1_name(p, a))
                if best is None or key > best[0]:
                    best = (key, name, f)
        if best is None:
            print(f"{p}: НЕТ допустимого каркаса — якорь по умолчанию")
            best = ((0, True), p1_name(p, a), a)
        name, f = best[1], best[2]
        fr["ch"], fr["ch_cfg"] = f, name
        # статистика базы каркаса (Т1): IS-годы
        tr = [t for y in IS for t in (zip_trades(name, y) or [])]
        bars = np.array([t["trade_duration"] / 120.0 for t in tr if t["exit_reason"] in STOP_REASONS])
        rs = [t["exit_reason"] for t in tr]
        p50, p80 = (float(np.percentile(bars, 50)), float(np.percentile(bars, 80))) if len(bars) else (12.0, 24.0)
        m50, m80 = to_grid(p50, GRID_MAE), to_grid(p80, GRID_MAE)
        if m80 == m50:                                              # совпадение → сосед сверху
            m80 = GRID_MAE[min(GRID_MAE.index(m50) + 1, len(GRID_MAE) - 1)]
        s80 = to_grid(p80, GRID_SL)
        fr["h"] = {"mae": [m50, m80], "sl": s80, "stop_p50": round(p50, 1), "stop_p80": round(p80, 1)}
        t26 = zip_trades(name, 2026) or []
        by_m: dict[str, float] = {}
        for t in t26:
            k = t["close_date"][:7]
            by_m[k] = by_m.get(k, 0.0) + float(t["profit_abs"])
        n = max(len(rs), 1)
        t1.append({"pair": p, "cfg": name, "frame": ftag(f), "is_anchor": name == p1_name(p, a), "N_IS": len(rs),
                   "stop_share": round(sum(r in STOP_REASONS for r in rs) / n, 3),
                   "tp_share": round(rs.count("take_profit") / n, 3), "barrier_share": round(rs.count("time_barrier") / n, 3),
                   "other_share": round(sum(r not in STOP_REASONS + ("take_profit", "time_barrier") for r in rs) / n, 3),
                   "stop_bars_p50": round(p50, 1), "stop_bars_p80": round(p80, 1), "H_mae": f"{m50}/{m80}", "H_sl": s80,
                   "m2026": " ".join(f"{k[5:]}:{v:+.0f}" for k, v in sorted(by_m.items()))})
        print(f"{p}: каркас «чемпион» = {name} ({'якорь' if name == p1_name(p, a) else 'сосед'}); стоп p50/p80 {p50:.1f}/{p80:.1f} баров "
              f"→ mae H {m50}/{m80}, sl H {s80}")
    R, T = pd.DataFrame(rows), pd.DataFrame(t1)
    if write:
        (OUT / "p1").mkdir(parents=True, exist_ok=True)
        R.to_csv(OUT / "p1" / "t4p1_frames_eval.csv", index=False)
        T.to_csv(OUT / "p1" / "t4p1_T1.csv", index=False)
        save_frames(frames)
    pd.set_option("display.width", 250)
    pd.set_option("display.max_columns", 30)
    print(T.to_string(index=False))


# ── фаза 1b ──────────────────────────────────────────────────────────────────────────────────────────────────────────────

def add_filter(c: dict, p: str, tag: str) -> dict:
    """Фильтр состояния поверх базы (ключи — блок G0 эшелона 1, `_m2h_pairs_gen.add_filter`)."""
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


def emv_ok(p: str, flts: tuple[str, ...]) -> list[str]:
    """Эшелон 4: фильтры `em*` — только если у пары есть EmV-файл (у SUI строится по канону в цепочке A; не построился — `em*` исключены, бриф §4 1b)."""
    has = (ROOT / "configs/regime2h" / f"{p}_2h_A_d30_Em_volrank.csv").exists()
    if not has:
        print(f"{p}: EmV-файла нет — фильтры em* исключены")
    return [f for f in flts if has or not f.startswith("em")]


def mode_g1b(pairs: list[str], write: bool, tag: str = "t4g") -> None:
    frames, items = load_frames(), []
    for p in pairs:
        f, ctl = frames[p]["ch"], frames[p]["ch_cfg"]
        c0 = base_cfg(p, f)
        for flt in emv_ok(p, G1B_FILTERS):
            items.append((p, f"t4g_{p.lower()}_{flt}", add_filter(c0, p, flt), ctl, f"F-{flt}", "base"))
        for mb in neighbours(MBS, f["mb"]):
            nm = p1_name(p, {**f, "mb": mb})
            if nm in frames[p]["p1_frames"]:
                print(f"{p}: барьер {mb} = {nm} (фаза 1) — не дублируется")
                continue
            items.append((p, f"t4g_{p.lower()}_hb{mb}", base_cfg(p, {**f, "mb": mb}), ctl, "F-mb", "base"))
        items.append((p, f"t4g_{p.lower()}_th", base_cfg(p, f, {"runner_mode": "th"}), ctl, "F-th", "base"))
    write_batch(tag, "g1b", items, write)


# ── фаза 1c (поправка брифа v2 §11.1): слои на базе без ML ───────────────────────────────────────────────────────────────

def eq_pfmin(cfg: str, IS: tuple[int, ...]) -> tuple[float, float] | None:
    """(экв. при стейке 100 по формуле брифа Tier4 §1: 100·Σ USDT / Σ стейков × сделок/год за IS 2022–2025, PF мин IS) по zip;
    None — не все IS-годы посчитаны. (В эшелоне 2 здесь было среднее годовых — ошибка 09.10, бриф Tier4 §10.)"""
    s = st = 0.0
    n, pfs = 0, []
    for y in IS:
        tr = zip_trades(cfg, y)
        if tr is None:
            return None
        s += sum(float(t["profit_abs"]) for t in tr)
        st += sum(float(t.get("stake_amount") or 0.0) for t in tr)
        n += len(tr)
        pfs.append(min(year_stats(tr)[1], 9.99))
    return (100.0 * s / st * n / len(IS) if st > 0 else 0.0), min(pfs)


def best_filter(p: str, frames: dict) -> str | None:
    """Лучший фильтр 1b: экв. выше базы И PF мин не ниже базы; из нескольких — с бо́льшим экв. (журнал §9 14:15)."""
    IS = is_years(p, False)
    b = eq_pfmin(frames[p]["ch_cfg"], IS)
    if b is None:
        return None
    best = None
    for flt in G1B_FILTERS:
        r = eq_pfmin(f"t4g_{p.lower()}_{flt}", IS)
        if r is None or not (r[0] > b[0] and r[1] >= b[1]):
            continue
        if best is None or r[0] > best[1]:
            best = (flt, r[0])
    return best[0] if best else None


def mode_g1c(pairs: list[str], write: bool, tag: str = "t4s") -> None:
    frames, items = load_frames(), []
    lay_sz = {"sz05": {"sizing": {"wtrend": {"up": 2.0, "down": 0.5}}}, "sz025": {"sizing": {"wtrend": {"up": 2.0, "down": 0.25}}}}
    # эшелон 3: докупка ir1 / ir2 эшелона 2 не считается — сетка k × m (`_m2h_t4_ix_gen.py base`), ir1 = её точка 0.35 / 2
    for p in pairs:
        f, ctl = frames[p]["ch"], frames[p]["ch_cfg"]

        def mk(extra: dict, flt: str | None = None) -> dict:
            c = base_cfg(p, f)
            c["macross"].update(copy.deepcopy(extra))
            if (extra.get("intra") or {}).get("enabled"):
                c["position_adjustment_enable"] = True
            c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)
            return add_filter(c, p, flt) if flt else c

        for k, v in lay_sz.items():
            items.append((p, f"t4s_{p.lower()}_{k}", mk(v), ctl, f"S-{k}", "base"))
        for lk, lay in U2_L.items():
            items.append((p, f"t4s_{p.lower()}_{lk.upper()}", mk(lay), ctl, f"S-{lk.upper()}", "base"))
            if f["mb"] != 72:
                items.append((p, f"t4s_{p.lower()}_{lk.upper()}f", mk({**lay, "max_bars": f["mb"]}), ctl, f"S-{lk.upper()}f", "base"))
        flt = best_filter(p, frames)
        frames[p]["best_1b"] = flt
        if flt:
            for lk, lay in U2_L.items():
                items.append((p, f"t4s_{p.lower()}_{lk.upper()}F", mk(lay, flt), f"t4g_{p.lower()}_{flt}", f"S-{lk.upper()}F-{flt}", "base"))
        items.append((p, f"t4s_{p.lower()}_thL1", mk({**U2_L["l1"], "runner_mode": "th"}), ctl, "S-thL1", "base"))
        print(f"{p}: лучший фильтр 1b = {flt or 'нет'}")
    write_batch(tag, "g1c", items, write)
    if write:
        save_frames(frames)


# ── фаза 2: метки и наборы ───────────────────────────────────────────────────────────────────────────────────────────────

def target_of(label: str, f: dict) -> dict:
    """Метка лаборатории по коду: mae6, slf24, r24, tp24, mfe12 (как `_m2h_pairs_gen.target_of`)."""
    kind, h = re.fullmatch(r"([a-z]+)(\d+)", label).groups()
    h = int(h)
    cr = {"short": f["short"], "long": f["long"], "kind": f["kind"]}
    if kind in ("mae", "mfe"):
        return {"module": "ma_cross_quality", "params": {"horizon": h, "mode": kind, "cost_frac": 0.0012, "clip": 8.0, **cr}}
    if kind == "slf":
        return {"module": "ma_cross_stop_survival",
                "params": {"horizon": h, "sl_mult": f["sl"], "mode": "sl_first", "tp_mult": f["tp"], **cr}}
    if kind in ("r", "tp", "to"):
        return {"module": "ma_cross_outcome",
                "params": {"horizon": h, "sl_mult": f["sl"], "tp_mult": f["tp"], "cost_frac": 0.0012,
                           "mode": {"r": "r", "tp": "tp_first", "to": "timeout"}[kind], **cr}}
    raise ValueError(label)


def set_name(p: str, label: str) -> str:
    return f"t4_{p.lower()}_{label}"


def labels_of(p: str, frames: dict) -> list[str]:
    """Метки пары: AUC фазы 0 (mae6, mae12, slf24, r24) ∪ фаза 2 (mae p50 / p80, slf p80, r24, r36, r max_bars, tp24, mfe12, mae12)."""
    fr = frames[p]
    h = fr["h"]
    labs = ["mae6", "mae12", "slf24", "r24", f"mae{h['mae'][0]}", f"mae{h['mae'][1]}", f"slf{h['sl']}", "r36", "tp24", "mfe12"]
    if fr["ch"]["mb"] not in (24, 36):
        labs.append(f"r{fr['ch']['mb']}")
    return list(dict.fromkeys(labs))


def mode_fl(pairs: list[str], write: bool, lst: str) -> None:
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    frames, rows = load_frames(), []
    for p in pairs:
        f = frames[p]["ch"]
        for lab in labels_of(p, frames):
            name = set_name(p, lab)
            c = copy.deepcopy(tpl)
            c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
            c["timerange"] = LAB_TR[p]
            c["selection"]["final_top_n"] = 14
            if write:
                (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
            rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl").mkdir(parents=True, exist_ok=True)
        (OUT / "fl" / f"{lst}.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL {lst}: {len(rows)} наборов")


def latest_set(name: str) -> list[str] | None:
    """Последний завершённый отбор лаборатории для конфига `name` → список `%-…`."""
    for r in reversed(sorted((ROOT / "analytics/runs/feature_lab").glob(f"*_{name}"))):
        pth = r / "selected_features.yaml"
        if pth.exists():
            feats = yaml.safe_load(pth.read_text()).get("features") or []
            if feats:
                return [f"%-{x}" for x in feats]
    return None


def need_set(p: str, label: str) -> list[str]:
    s = latest_set(set_name(p, label))
    if not s:
        raise ValueError(f"нет набора {set_name(p, label)} — сначала --mode fl и лаборатория")
    return s


def ml_cfg(p: str, f: dict) -> dict:
    """ML-конфиг из шаблона эшелона 2 (каденция 30) с каркасом пары; gate / головы заполняет вызывающий."""
    c = json.loads((CDIR / f"{ML_TEMPLATE}.json").read_text())
    c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT"]
    m = c["macross"]
    m.update({"kind": f["kind"], "short": f["short"], "long": f["long"], "sl_mult": f["sl"], "tp_mult": f["tp"], "max_bars": f["mb"]})
    c["freqai"]["model_training_parameters"]["seed"] = 42
    c["freqai"].pop("macross_head_missing_ok", None)
    return c


def set_heads(c: dict, cols: dict, label_bars: int, head_bars: dict | None = None) -> None:
    m, fq = c["macross"], c["freqai"]
    m["label_bars"] = label_bars
    if head_bars:
        m["head_bars"] = head_bars
    fq["macross_heads"] = [k[2:] for k in cols]
    fq["macross_head_cols"] = cols
    fq["label_period_candles"] = label_bars
    fq.setdefault("feature_parameters", {})["label_period_candles"] = label_bars


def mode_auc(pairs: list[str], write: bool) -> None:
    frames, names = load_frames(), []
    for p in pairs:
        f = frames[p]["ch"]
        for name, cols, lb, hb in ((f"t4a_{p.lower()}_m6s24", {"&-mae": need_set(p, "mae6"), "&-sl": need_set(p, "slf24")}, 24, {"mae": 6}),
                                   (f"t4a_{p.lower()}_m12r24", {"&-mae": need_set(p, "mae12"), "&-r": need_set(p, "r24")}, 24, {"mae": 12})):
            c = ml_cfg(p, f)
            c["macross"]["gate"] = "none"
            set_heads(c, cols, lb, hb)
            c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
            assert c["freqai"]["backtest_period_days"] == 30
            if write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            names.append(name)
    if write:
        (OUT / "p0").mkdir(parents=True, exist_ok=True)
        (OUT / "p0" / "auc.list").write_text("\n".join(names) + "\n")
    print(f"AUC: {len(names)} конфигов")


# ── скрин U2 ─────────────────────────────────────────────────────────────────────────────────────────────────────────────

def mode_u2(pairs: list[str], write: bool, tag: str = "t4u") -> None:
    frames, items = load_frames(), []
    for p in pairs:
        f, ctl = frames[p]["ch"], frames[p]["ch_cfg"]
        for lk, lay in U2_L.items():                                 # база без ML с теми же слоями
            c = base_cfg(p, f)
            m = c["macross"]
            m.update(copy.deepcopy(lay))
            c["position_adjustment_enable"] = True
            c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)
            items.append((p, f"t4ub_{p.lower()}_{lk}", c, ctl, f"U2b-{lk}", "base"))
        for sk, s in U2_S.items():
            cols = {"&-r": need_set(p, s["r"]), "&-mae": need_set(p, "mae12")}
            for lk, lay in U2_L.items():
                c = ml_cfg(p, f)
                m = c["macross"]
                m.update({"gate": s["gate"], "pred_quantile": s["pred_quantile"], "pred_quantile_2": s["pred_quantile_2"]})
                set_heads(c, cols, s["label_bars"], {"mae": 12})
                m.update(copy.deepcopy(lay))
                c["position_adjustment_enable"] = True
                items.append((p, f"t4u_{p.lower()}_{sk}{lk}", c, ctl, f"U2-{sk}{lk}", "XGBoostMultiMACross"))
    write_batch(tag, "u2", items, write)


# ── ступень B, фаза 3 (журнал §4; сид 42, каденция 30, редкие сетки) ───────────────────────────────────────────────────────
#   соло (t4p3): A `mae` H {p50, p80} × отсечь {25, 40, 60} % (score λ 0); B `sl` H p80 × отсечь {20, 40} % (slveto); C `r` H {24, 36} × {25, 50},
#   `tp` H24 × {25, 50}, `mfe` H12 × {25, 50} (score λ 0) → 16;
#   сочетания (t4p3b): D — схема Ишимоку `and_up`: h1 = лучшая по рангу соло из `r` / `tp`, H1 {24, 36} × отсечь {25, 50} × `mae` H {p50, p80} × отсечь {25, 40} → 16;
#   E — `score` λ {0.5, 2} на (`mae`, `sl`) горизонта лучшей соло-`mae` с её отсечением + `argmax` (tp / sl / to H24, отсечь 25 %) → 3;
#   детекторы (t4p3c): G — топ-2 по рангу (соло + D / E) × {EmV p50, EmV p60, dq67, vs67} → 8.
#   Ранг пары (вместо Σ IS эшелона 1 — экв. деньги): среднее min-max-нормировок экв. (доход на капитал IS % × сделок/год), PF мин, PF ср, плацебо.
#   Носители: A — лучший по рангу одноголовый (соло и его G), B — лучший двухголовый (D / E и их G) → frames[p]["carriers"].
P3_A_CUTS = (25, 40, 60)
P3_B_CUTS = (20, 40)
P3_C = {"r": ((24, 36), (25, 50)), "tp": ((24,), (25, 50)), "mfe": ((12,), (25, 50))}
SOLO_RE = re.compile(r"^t4p3_[a-z0-9]+_(mae|sl|r|tp|mfe)(\d+)_c(\d+)$")
G_FILTERS = ("em50", "em60", "dq67", "vs67")


def ml_named(p: str, f: dict, name: str) -> dict:
    c = ml_cfg(p, f)
    c["bot_name"], c["freqai"]["identifier"] = f"MACross-2H-{name}", name
    return c


def mode_p3(pairs: list[str], write: bool, tag: str = "t4p3") -> None:
    frames, items, miss = load_frames(), [], []
    for p in pairs:
        f, h, ctl, pl = frames[p]["ch"], frames[p]["h"], frames[p]["ch_cfg"], p.lower()
        plan = []
        for H in h["mae"]:
            for cut in P3_A_CUTS:
                plan.append(("A", f"{tag}_{pl}_mae{H}_c{cut}", "score", cut / 100, {"&-mae": f"mae{H}", "&-sl": f"mae{H}"}, H))
        for cut in P3_B_CUTS:
            plan.append(("B", f"{tag}_{pl}_sl{h['sl']}_c{cut}", "slveto", 1 - cut / 100, {"&-sl": f"slf{h['sl']}"}, h["sl"]))
        for hd, (hs, cuts) in P3_C.items():
            for H in hs:
                for cut in cuts:
                    plan.append(("C", f"{tag}_{pl}_{hd}{H}_c{cut}", "score", cut / 100, {f"&-{hd}": f"{hd}{H}", "&-sl": f"{hd}{H}"}, H))
        for blk, name, gate, qq, labs, lb in plan:
            cols = {k: latest_set(set_name(p, v)) for k, v in labs.items()}
            if any(v is None for v in cols.values()):
                miss.append(name)
                continue
            c = ml_named(p, f, name)
            c["macross"].update({"gate": gate, "pred_quantile": round(qq, 4)})
            if gate == "score":
                c["macross"]["score_lam"] = 0.0
            set_heads(c, cols, lb)
            items.append((p, name, c, ctl, blk, "XGBoostMultiMACross"))
    if miss:
        print(f"⚠️ без набора {len(miss)}: {miss}")
    write_batch(tag, "p3", items, write)


MIN_N_CARRIER = 15        # сделок в год IS: порог для топ-2 G и носителей (журнал §9 09.10 02:40; бриф §1 «10–15 / год — слабо»)


def k3_map(evals: list[str]) -> dict[str, float]:
    """К3 % по cfg (правило «хуже случайного» п. 5: Σ IS гейта против случайных k_оставленных из всех сделок контроля) — из `<sub>/<tag>_decomp.csv`;
    файла нет или он старше eval — считает `_m2h_t4_gate_decomp.decomp` по `<sub>/controls_<tag>.csv` (1000 розыгрышей, сид 42) и сохраняет.
    14.10 (итерация 9): штатный `placebo_pct` `_m2h_pairs_eval.py` разыгрывает N_гейта — смещён новыми сделками, занявшими освобождённый слот."""
    import csv
    import random
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import _m2h_t4_gate_decomp as gd
    out: dict[str, float] = {}
    for e in evals:
        ev = OUT / e
        if not ev.exists():
            continue
        sub, tag = ev.parent, ev.name[: -len("_eval.csv")]
        dc, ctl = sub / f"{tag}_decomp.csv", sub / f"controls_{tag}.csv"
        if (not dc.exists() or dc.stat().st_mtime < ev.stat().st_mtime) and ctl.exists():
            rng, rows = random.Random(42), []
            for c in csv.DictReader(open(ctl)):
                r = gd.decomp(c["cfg"], c["control"], 1000, rng, c["pair"])     # общее окно с ML у 1INCH / 1000SHIB (2022)
                if r is not None:
                    rows.append({"pair": c["pair"], "cfg": c["cfg"], "control": c["control"], **r})
            if rows:
                with open(dc, "w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=list(rows[0]))
                    w.writeheader()
                    w.writerows(rows)
                print(f"К3 (п. 5): {dc.name} — {len(rows)} конфигов")
        if dc.exists():
            out.update({r["cfg"]: float(r["k3_pct"]) for r in csv.DictReader(open(dc))})
    return out


def defects() -> set[str]:
    """Конфиги с сорванным обучением FreqAI («raised exception» в логе прогона, например «голова &-to: признаки не найдены в обучающем наборе» —
    признак константен в окне и выброшен пайплайном; флаг `macross_head_missing_ok` снят по конструкции эшелонов 2–3) → `t4/defects.txt`
    (ведёт `runs/_m2h_t4_defects_watch.sh`); из рангов и отбора исключаются (14.10, итерация 11; аналог брифа §4 «исключить набор, записать»)."""
    f = OUT / "defects.txt"
    return set(f.read_text().split()) if f.exists() else set()


def rank_pair(p: str, evals: list[str], min_n: float = 0.0, k3: bool = False) -> "list[dict]":
    """Строки оценок пары (status ok, сделок в год ≥ min_n), по убыванию ранга: нормировки экв. (ret_IS × N_yr), PF мин, PF ср, плацебо.
    k3=True (топ-2 G и носители, с 14.10): плацебо = К3 % по правилу п. 5 (`k3_map`); иначе штатный `placebo_pct` (план D / E фазы 3 — как был)."""
    import pandas as pd
    E = pd.concat([pd.read_csv(OUT / e) for e in evals if (OUT / e).exists()], ignore_index=True)
    E = E[(E["status"] == "ok") & (E["pair"] == p) & (E["N_yr"] >= min_n) & ~E["cfg"].isin(defects())].drop_duplicates("cfg").copy()
    E["eq"] = E["ret_IS"] * E["N_yr"]
    E["plc"] =(E["cfg"].map(k3_map(evals)).fillna(E["placebo_pct"]) if k3 else E["placebo_pct"]).fillna(0.0)

    def norm(s):
        lo, hi = s.min(), s.max()
        return (s - lo) / (hi - lo) if hi > lo else s * 0 + 0.5
    E["rank_t4"] = (norm(E["eq"]) + norm(E["PF_min"]) + norm(E["PF_avg"]) + norm(E["plc"])) / 4
    return E.sort_values("rank_t4", ascending=False).to_dict("records")


def p3b_plan(p: str, frames: dict, tag: str = "t4p3b") -> tuple[list, set]:
    """План сочетаний D / E пары по рангу соло → ([(блок, имя, gate, q, q2, λ, {голова: метка}, label_bars, head_bars)], нужные метки)."""
    h = frames[p]["h"]
    R = rank_pair(p, ["p3/t4p3_eval.csv"])
    solo = [(r["cfg"], *SOLO_RE.match(r["cfg"]).groups()) for r in R if SOLO_RE.match(r["cfg"])]
    h1 = next(hd for _, hd, _, _ in solo if hd in ("r", "tp"))
    _, _, hstar, cut_m = next(s for s in solo if s[1] == "mae")
    hstar, cut_m, pl = int(hstar), int(cut_m), p.lower()
    plan = []
    for H1 in (24, 36):
        for c1 in (25, 50):
            for hm in h["mae"]:
                for c2 in (25, 40):
                    plan.append(("D", f"{tag}_{pl}_D_{h1}{H1}c{c1}_m{hm}c{c2}", "and_up", c1 / 100, c2 / 100, None,
                                 {f"&-{h1}": f"{h1}{H1}", "&-mae": f"mae{hm}"}, H1, {"mae": hm}))
    for lam in (0.5, 2.0):
        plan.append(("E", f"{tag}_{pl}_E_sc{hstar}_l{lam:g}_c{cut_m}", "score", cut_m / 100, None, lam,
                     {"&-mae": f"mae{hstar}", "&-sl": f"slf{hstar}"}, hstar, None))
    plan.append(("E", f"{tag}_{pl}_E_argmax24_c25", "argmax", 0.25, None, None,
                 {"&-tp": "tp24", "&-sl": "slf24", "&-to": "to24"}, 24, None))
    need = {lab for it in plan for lab in it[6].values() if latest_set(set_name(p, lab)) is None}
    return plan, need


def mode_p3b(pairs: list[str], write: bool, need_only: bool, tag: str = "t4p3b") -> None:
    """need_only: YAML лаборатории под недостающие метки D / E (tp36, slf<H>, to24) → `t4/fl/fl_<tag>.tsv`; иначе — конфиги и очередь."""
    frames, items, rows = load_frames(), [], []
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    for p in pairs:
        f, ctl = frames[p]["ch"], frames[p]["ch_cfg"]
        plan, need = p3b_plan(p, frames, tag)
        if need_only:
            for lab in sorted(need):
                name = set_name(p, lab)
                c = copy.deepcopy(tpl)
                c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
                c["timerange"], c["selection"]["final_top_n"] = LAB_TR[p], 14
                if write:
                    (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
                rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
            continue
        for blk, name, gate, q1, q2, lam, labs, lb, hb in plan:
            cols = {k: need_set(p, v) for k, v in labs.items()}
            c = ml_named(p, f, name)
            c["macross"].update({"gate": gate, "pred_quantile": round(q1, 4)})
            if q2 is not None:
                c["macross"]["pred_quantile_2"] = round(q2, 4)
            if lam is not None:
                c["macross"]["score_lam"] = lam
            set_heads(c, cols, lb, hb)
            items.append((p, name, c, ctl, blk, "XGBoostMultiMACross"))
    if need_only:
        if write:
            (OUT / "fl").mkdir(parents=True, exist_ok=True)
            (OUT / "fl" / f"fl_{tag}.tsv").write_text("\n".join(rows) + ("\n" if rows else ""))
        print(f"FL fl_{tag}: {len(rows)} наборов")
        return
    write_batch(tag, "p3", items, write)


def mode_p3c(pairs: list[str], write: bool, tag: str = "t4p3c") -> None:
    frames, items = load_frames(), []
    for p in pairs:
        ctl = frames[p]["ch_cfg"]
        R = rank_pair(p, ["p3/t4p3_eval.csv", "p3/t4p3b_eval.csv"], MIN_N_CARRIER, k3=True)
        top = [r["cfg"] for r in R[:2]]
        frames[p]["p3c_top2"] = top
        for src in top:
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            for flt in emv_ok(p, G_FILTERS):
                name = f"{tag}_{src.split('_', 1)[1]}_{flt}"
                items.append((p, name, add_filter(c0, p, flt), ctl, f"G-{flt}", "XGBoostMultiMACross"))
    write_batch(tag, "p3", items, write)
    if write:
        save_frames(frames)


def is_two_head(cfg: str) -> bool:
    """Двухголовый вариант: сочетания D / E (`t4p3b_…`) и детекторы поверх них."""
    return "_D_" in cfg or "_E_" in cfg


def mode_carriers(pairs: list[str], write: bool) -> None:
    frames = load_frames()
    for p in pairs:
        evs = ["p3/t4p3_eval.csv", "p3/t4p3b_eval.csv", "p3/t4p3c_eval.csv"]
        R = rank_pair(p, evs, MIN_N_CARRIER, k3=True)
        R0 = rank_pair(p, evs, 0.0, k3=True)             # эшелон 3: запасной ранг без порога сделок (нет носителя с ≥ 15/год → не падать, пометка)
        a = next((r for r in R if not is_two_head(r["cfg"])), None) or next(r for r in R0 if not is_two_head(r["cfg"]))
        b = next((r for r in R if is_two_head(r["cfg"])), None) or next(r for r in R0 if is_two_head(r["cfg"]))
        for k, r in (("A", a), ("B", b)):
            if r["N_yr"] < MIN_N_CARRIER:
                print(f"⚠️ {p} носитель {k}: нет варианта с ≥ {MIN_N_CARRIER} сделок/год — взят лучший без порога ({r['N_yr']:.0f}/год)")
        frames[p]["carriers"] = {"A": a["cfg"], "B": b["cfg"]}
        for k, r in (("A", a), ("B", b)):
            print(f"{p} носитель {k}: {r['cfg']} — экв. {r['eq']:.0f}, PF мин {r['PF_min']:.2f}, PF ср {r['PF_avg']:.2f}, К3 % {r['plc']:.0f}, "
                  f"2026 {r.get('S2026', float('nan')):+.0f}, ранг {r['rank_t4']:.3f}")
    if write:
        save_frames(frames)


# ── ступень B, фаза 4 (журнал §4): оси над носителями A / B, сид 42 ─────────────────────────────────────────────────────────
#   S сайзинг нед. {2.0/0.5, 2.0/0.25, 1.5/0.5}; I докупка rate {0.35/2.0, 0.15/1.5}, closed_bar {0.25/2.0}; M барьер {каркас −1 / +1 шаг, 72};
#   X выходы: тейк-трейл {0.25, 1.0}, трейл по закрытиям 4, `th`, безубыток {12, 24} × пик 1.0;
#   XC выход на кресте (расширенный движок): ema_rev xexit k3, ema_rev xexit_ml k0; RF режим флэта (расширенный движок, пороги ZEC):
#   ratio N40 ρ 0.5 → стейк ×0.5, dflat N20 r 4.0 (flat, in, at_entry) → тейк 4.
#   Очереди: `t4p4` (основной движок), `t4p4x` (расширенный, оркестратор orchestrator_m2h_t2x.sh). Контроль — носитель.
P4_S = ((2.0, 0.5), (2.0, 0.25), (1.5, 0.5))
# 14.10 (бриф Tier4 §4): докупка по касанию (`rate`) — сетка k × m с правилом стопа / тейка на носителях A и B (`_m2h_t4_ix_gen.py ml` → `t4ixm_*`, контроль = носитель);
#   отдельной точкой оси I в `t4p4` остаётся только докупка по закрытию бара 0.25 / 2.0 (в эшелоне 2 были rate 0.35 / 2.0 и 0.15 / 1.5 — их покрывает сетка)
P4_I = ((0.25, 2.0, "closed_bar"),)
IXM_RE = re.compile(r"^t4ixm_[a-z0-9]+_[AB]_k([\d.]+)_m([\d.]+)$")     # сетка докупки на носителе (`_m2h_t4_ix_gen.py ml`)
P4_XC = {"xcr3": {"event": "ema_rev", "mode": "xexit", "confirm_bars": 3}, "xcml": {"event": "ema_rev", "mode": "xexit_ml", "confirm_bars": 0}}
P4_RF = {"rfratio": {"def": "ratio", "n": 40, "rho": 0.5, "use": "size_flat", "m": 0.5},
         "rfdflat": {"def": "dflat", "n": 20, "r": 4.0, "region": "flat", "mode": "in", "trigger": "at_entry", "use": "tp_dflat", "T": 4}}


def p4_axes(c0: dict) -> list[tuple[str, str, dict]]:
    """[(ось, тег, patch-функция над macross / верхним уровнем)] — точки осей фазы 4 над носителем `c0`."""
    m0 = c0["macross"]
    pts: list[tuple[str, str, dict]] = []
    for u, d in P4_S:
        pts.append(("S", f"s{u:g}_{d:g}", {"sizing": {"wtrend": {"up": u, "down": d}}}))
    for k, t, trig in P4_I:
        pts.append(("I", f"i{'r' if trig == 'rate' else 'c'}{k:g}_{t:g}",
                    {"intra": {"enabled": True, "pullback_atr": k, "target_atr": t, "trigger": trig}}))
    mbs = sorted({*neighbours(MBS, int(m0["max_bars"])), 72} - {int(m0["max_bars"])})
    for mb in mbs:
        pts.append(("M", f"hb{mb}", {"max_bars": mb}))
    for tt in (0.25, 1.0):
        pts.append(("X", f"tt{tt:g}", {"tp_trail_atr": tt}))
    pts.append(("X", "trc4", {"runner_mode": "trailc", "runner_trail_atr": 4.0}))
    pts.append(("X", "th", {"runner_mode": "th"}))
    for n in (12, 24):
        pts.append(("X", f"be{n}", {"be12_bars": n, "be12_min_peak_atr": 1.0}))
    for k, v in P4_XC.items():
        pts.append(("XC", k, {"exit_cross": v}))
    for k, v in P4_RF.items():
        pts.append(("RF", k, {"regime_dcbb": v}))
    return pts


def apply_patch(c0: dict, patch: dict) -> dict:
    c = copy.deepcopy(c0)
    c["macross"].update(copy.deepcopy(patch))
    if (patch.get("intra") or {}).get("enabled"):
        c["position_adjustment_enable"] = True
    if "sizing" in patch or "regime_dcbb" in patch:
        c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), 2400)
    return c


def short_src(src: str) -> str:
    """t4p3b_aave_D_r24c25_m18c25 → aave_D_r24c25_m18c25 (для имён фазы 4)."""
    return src.split("_", 1)[1]


def mode_p4(pairs: list[str], write: bool, tag: str = "t4p4") -> None:
    frames, main, ext = load_frames(), [], []
    for p in pairs:
        for car, src in frames[p]["carriers"].items():
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            for ax, t, patch in p4_axes(c0):
                name = f"{tag}_{short_src(src)}_{t}"
                c = apply_patch(c0, patch)
                (ext if ax in ("XC", "RF") else main).append((p, name, c, src, f"{car}-{ax}-{t}", "XGBoostMultiMACross"))
    write_batch(tag, "p4", main, write)
    write_batch(f"{tag}x", "p4", ext, write)


# Комбо фазы 4 (предрегистрация журнала §9 09.10 02:50, до данных осей): лучшая точка оси = max экв. среди точек оси выше носителя по экв. И не ниже по PF мин;
#   оси без эффекта в комбо не входят. Комбо на носитель: C1 = все оси с эффектом из S / I / M / X; C2 = C1 без S (без сайзинга); C3 = C1 без I (без докупки);
#   C4 = C1 без X; C5 = C1 без M; C6 = C1 + лучшая точка XC / RF (расширенный движок; если у X есть runner_mode — XC не добавляется: при runner_mode правило креста
#   не вызывается). Совпадающие конфиги схлопываются; пустые (нет осей) — не пишутся.
def axis_best(p: str, car: str, src: str) -> dict[str, tuple[str, dict, float]]:
    """{ось: (тег, patch, экв.)} — лучшая точка оси над носителем `src` по оценкам t4p4 / t4p4x (правило выше)."""
    import pandas as pd
    base = next(r for r in rank_pair(p, ["p3/t4p3_eval.csv", "p3/t4p3b_eval.csv", "p3/t4p3c_eval.csv"]) if r["cfg"] == src)
    E = pd.concat([pd.read_csv(OUT / "p4" / f) for f in ("t4p4_eval.csv", "t4p4x_eval.csv", "t4ixm_eval.csv") if (OUT / "p4" / f).exists()],
                  ignore_index=True)
    E = E[(E["status"] == "ok") & (E["control"] == src) & ~E["cfg"].isin(defects())].copy()
    E["eq"] = E["ret_IS"] * E["N_yr"]
    c0 = json.loads((CDIR / f"{src}.json").read_text())
    pts = {t: (ax, patch) for ax, t, patch in p4_axes(c0)}
    best: dict[str, tuple[str, dict, float]] = {}
    for r in E.itertuples():
        mi = IXM_RE.match(r.cfg)
        if mi:                                                       # точка сетки докупки `t4ixm` на носителе → ось I (14.10, бриф §4)
            k, m = float(mi.group(1)), float(mi.group(2))
            t, ax, patch = f"ir{k:g}_{m:g}", "I", {"intra": {"enabled": True, "pullback_atr": k, "target_atr": m, "trigger": "rate"}}
        else:
            t = r.cfg.rsplit("_", 1)[1] if r.cfg.rsplit("_", 1)[1] in pts else next((k for k in pts if r.cfg.endswith("_" + k)), None)
            if t is None:
                continue
            ax, patch = pts[t]
        if r.eq > base["eq"] and r.PF_min >= base["PF_min"] and (ax not in best or r.eq > best[ax][2]):
            best[ax] = (t, patch, float(r.eq))
    return best


def axis_point_name(p: str, car: str, src: str, ax: str, t: str) -> str | None:
    """Имя конфига точки оси фазы 4 по тегу: ось I — точка сетки `t4ixm_<пара>_<A|B>_k_m`, прочие — `t4p4_<носитель>_<тег>`."""
    if ax == "I" and t.startswith("ir"):
        k, m = t[2:].split("_")
        nm = f"t4ixm_{p.lower()}_{car}_k{k}_m{m}"
    else:
        nm = f"t4p4_{short_src(src)}_{t}"
    return nm if (CDIR / f"{nm}.json").exists() else None


def same_cfg(a: dict, b: dict) -> bool:
    """Одна и та же торговая конструкция: блок macross, докупка, прогрев и ML-блок (без identifier / bot_name)."""
    def key(c: dict) -> str:
        fq = {k: v for k, v in (c.get("freqai") or {}).items() if k != "identifier"}
        return json.dumps({"m": c["macross"], "pae": bool(c.get("position_adjustment_enable")), "sc": int(c.get("startup_candle_count", 0)),
                           "fq": fq}, sort_keys=True)
    return key(a) == key(b)


def copy_alias_zips(aliases: dict[str, str]) -> int:
    """Комбо = точка оси: zip / meta точки копируются под имя комбо (годы ML пары) — оценки, фаза 5 и сводка читают комбо как обычно."""
    import shutil
    n = 0
    for combo, pt in aliases.items():
        for y in win_years(pair_of_name(combo), True):
            for ext_ in (".zip", ".meta.json"):
                s, d = ZDIR / f"{pt}_{y}{ext_}", ZDIR / f"{combo}_{y}{ext_}"
                if s.exists() and not d.exists():
                    shutil.copy2(s, d)
                    n += ext_ == ".zip"
    return n


def pair_of_name(name: str) -> str:
    from _m2h_t4_win import pair_of
    return pair_of(name)


def mode_p4c(pairs: list[str], write: bool, tag: str = "t4p4c") -> None:
    frames, main, ext = load_frames(), [], []
    aliases: dict[str, str] = {}
    repeats: list[tuple[str, str]] = []
    alias_left = [2]                                                  # бриф §4 фаза 4: 1–2 повтора оставить как проверку
    for p in pairs:
        for car, src in frames[p]["carriers"].items():
            best = axis_best(p, car, src)
            frames[p].setdefault("p4_best", {})[car] = {ax: v[0] for ax, v in best.items()}
            core = [ax for ax in ("S", "I", "M", "X") if ax in best]
            c0 = json.loads((CDIR / f"{src}.json").read_text())
            plans = {"C1": core, "C2": [a for a in core if a != "S"], "C3": [a for a in core if a != "I"],
                     "C4": [a for a in core if a != "X"], "C5": [a for a in core if a != "M"]}
            ext_ax = max((ax for ax in ("XC", "RF") if ax in best), key=lambda a: best[a][2], default=None)
            if ext_ax == "XC" and "X" in best and "runner_mode" in best["X"][1]:
                ext_ax = "RF" if "RF" in best else None
            seen: set[str] = set()
            for cname, axes in list(plans.items()) + ([("C6", core + [ext_ax])] if ext_ax else []):
                if not axes:
                    continue
                c = copy.deepcopy(c0)
                for ax in axes:
                    c = apply_patch(c, best[ax][1])
                sig = json.dumps(c["macross"], sort_keys=True)
                if sig in seen or sig == json.dumps(c0["macross"], sort_keys=True):
                    continue
                seen.add(sig)
                name = f"{tag}_{short_src(src)}_{cname}"
                if len(axes) == 1:                                   # комбо = точка оси (бриф Tier4 §4 фаза 4)
                    pt = axis_point_name(p, car, src, axes[0], best[axes[0]][0])
                    if pt and same_cfg(c, json.loads((CDIR / f"{pt}.json").read_text())):
                        if alias_left[0] > 0:
                            alias_left[0] -= 1                       # 1–2 повтора — проверка воспроизводимости (считаются)
                            repeats.append((name, pt))
                        else:
                            aliases[name] = pt
                    else:
                        print(f"⚠️ {name}: точка оси {pt} не найдена или конфиг ≠ — считается")
                (ext if ext_ax in axes else main).append((p, name, c, src, f"{car}-{cname}-" + "+".join(best[a][0] for a in axes),
                                                          "XGBoostMultiMACross"))
            print(f"{p} {car} {src}: оси с эффектом {', '.join(f'{a}={best[a][0]}' for a in best) or 'нет'}")
    write_batch(tag, "p4", main, write, set(aliases))
    write_batch(f"{tag}x", "p4", ext, write, set(aliases))
    print(f"комбо = точка оси: не пересчитываются {len(aliases)} (zip — копия точки), повторов-проверок {len(repeats)}: {repeats}")
    for k, v in aliases.items():
        print(f"  {k} ← {v}")
    if write:
        n = copy_alias_zips(aliases)
        print(f"скопировано zip: {n}")
        for p in pairs:
            frames[p]["p4c_alias"] = {k: v for k, v in aliases.items() if pair_of_name(k) == p}
            frames[p]["p4c_repeat_check"] = [list(r) for r in repeats if pair_of_name(r[0]) == p]
        save_frames(frames)


# ── ступень B, фаза 5 (журнал §4): проверка топ-4 комбо пары и кандидатов К2 ───────────────────────────────────────────────
#   объекты: топ-4 по рангу среди комбо (`t4p4c` / `t4p4cx`, ≥ 15 сделок/год) ∪ кандидаты К2 любой ML-фазы (экв. ≥ 300 И PF ср ≥ 1.5 И 2026 ≥ 0 И выше базы «чемпион»
#   по экв. И по PF мин); на объект: (1) база с теми же слоями (базовый движок: каркас, сайзинг, докупка, барьер, runner, фильтры; тейк-трейл / безубыток по барам /
#   выход на кресте / режим флэта в базе отсутствуют — пометка в блоке), `t4p5b_*`; (2) hold-out наборов: признаки голов отобраны на 2022–2024 (`t2_<пара>_<метка>_w24`),
#   ML-прогон той же конструкции (`t4p5h_*`) — смотреть 2025. Плацебо, лонг / шорт, концентрация, 2026 по месяцам, К4 — по zip (без прогонов).
P5_BASE_KEYS = ("sizing", "intra", "max_bars", "runner_mode", "runner_trail_atr", "vol_state", "regime", "dtrend_gate")
P5_ML_ONLY = ("tp_trail_atr", "be12_bars", "exit_cross", "regime_dcbb")


def head_labels(c: dict) -> dict[str, str]:
    """{колонка головы `&-h`: код метки лаборатории} по конфигу (горизонт головы: head_bars или label_bars)."""
    m, fq = c["macross"], c["freqai"]
    hb, lb = m.get("head_bars") or {}, int(m.get("label_bars") or m["max_bars"])
    code = {"mae": "mae", "sl": "slf", "r": "r", "tp": "tp", "mfe": "mfe", "to": "to"}
    return {f"&-{h}": f"{code[h]}{int(hb.get(h, lb))}" for h in fq["macross_heads"]}


def p5_objects(p: str, frames: dict) -> list[str]:
    import pandas as pd
    R = rank_pair(p, ["p4/t4p4c_eval.csv", "p4/t4p4cx_eval.csv"], MIN_N_CARRIER)
    objs = [r["cfg"] for r in R[:4]]
    # 19.10 10:05 (директор, сверка финального отчёта): + `t4ixm` — К2-точки сетки докупки на носителях — тоже «кандидаты К2 любой ML-фазы» (в эшелоне 3 оценка ixm сюда не входила)
    evals = [f"p3/{t}_eval.csv" for t in ("t4p3", "t4p3b", "t4p3c")] + [f"p4/{t}_eval.csv" for t in ("t4p4", "t4p4x", "t4ixm", "t4p4c", "t4p4cx")]
    E = pd.concat([pd.read_csv(OUT / e) for e in evals if (OUT / e).exists()], ignore_index=True)
    E = E[(E["status"] == "ok") & (E["pair"] == p) & ~E["cfg"].isin(defects())].drop_duplicates("cfg")
    E["eq"] = E["ret_IS"] * E["N_yr"]
    # эшелон 4 (бриф §1.1): ML-объект против базы «чемпион» — только на общем окне ML пары (OP 2024–2025, SUI 2025)
    b_eq, b_pfmin = eq_pfmin(frames[p]["ch_cfg"], is_years(p, True))
    k2 = E[(E["eq"] >= 300) & (E["PF_avg"] >= 1.5) & (E["S2026"] >= 0) & (E["eq"] > b_eq)
           & (E["PF_min"] > b_pfmin) & (E["N_yr"] >= MIN_N_CARRIER)]
    frames[p]["k2"] = list(k2["cfg"])
    return objs + [c for c in k2["cfg"] if c not in objs]


def mode_p5fl(pairs: list[str], write: bool, lst: str = "fl_t4p5") -> None:
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    frames, rows, seen = load_frames(), [], set()
    for p in pairs:
        f = frames[p]["ch"]
        for obj in p5_objects(p, frames):
            for lab in head_labels(json.loads((CDIR / f"{obj}.json").read_text())).values():
                name = set_name(p, lab) + "_w24"
                if name in seen:
                    continue
                seen.add(name)
                c = copy.deepcopy(tpl)
                c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
                c["timerange"], c["selection"]["final_top_n"] = HO_TR[p], 14
                if write:
                    (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
                rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
    if write:
        (OUT / "fl").mkdir(parents=True, exist_ok=True)
        (OUT / "fl" / f"{lst}.tsv").write_text("\n".join(rows) + "\n")
        save_frames(frames)
    print(f"FL {lst}: {len(rows)} наборов hold-out (2022–2024)")


def mode_p5(pairs: list[str], write: bool, tag: str = "t4p5", part: str = "base", skip_done: bool = False) -> None:
    """part base → очередь `<tag>b` (база с теми же слоями, базовый движок, WORKERS 7); part ho → `<tag>h` (hold-out наборов, ML, WORKERS 5) — бриф §12.1."""
    frames, items = load_frames(), []
    for p in pairs:
        for obj in p5_objects(p, frames):
            c0 = json.loads((CDIR / f"{obj}.json").read_text())
            m0, so = c0["macross"], short_src(obj)
            if skip_done and (CDIR / f"t4p5b_{so}.json").exists():    # добор (тег ≠ t4p5): объект уже прошёл фазу 5
                continue
            if part == "base":                                       # (1) база с теми же слоями
                c = base_cfg(p, frame_of(c0))
                for k in P5_BASE_KEYS:
                    if k in m0:
                        c["macross"][k] = copy.deepcopy(m0[k])
                if (m0.get("intra") or {}).get("enabled"):
                    c["position_adjustment_enable"] = True
                c["startup_candle_count"] = max(int(c.get("startup_candle_count", 0)), int(c0.get("startup_candle_count", 0)))
                dropped = [k for k in P5_ML_ONLY if m0.get(k)]
                items.append((p, f"{tag}b_{so}", c, frames[p]["ch_cfg"], "BL-" + ("без_" + "_".join(dropped) if dropped else "все_слои"), "base"))
                continue
            ch = copy.deepcopy(c0)                                   # (2) hold-out наборов
            cols = {k: latest_set(set_name(p, lab) + "_w24") for k, lab in head_labels(c0).items()}
            if any(v is None for v in cols.values()):
                print(f"{obj}: нет набора hold-out — пропуск ({cols})")
                continue
            ch["freqai"]["macross_head_cols"] = cols
            items.append((p, f"{tag}h_{so}", ch, obj, "HO-w24", "XGBoostMultiMACross"))
    write_batch(f"{tag}{'b' if part == 'base' else 'h'}", "p5", items, write)
    if write:
        save_frames(frames)


def mode_p5u(objs: list[str], write: bool, part: str, tag: str) -> None:
    """Фаза 5 для К2-объектов вне фаз 3–4 (09.10 17:48: ADA `t4u_ada_s2l2` попал в ноги П2 / П3 по правилу 17:40, но в `p5_objects` U2 не входил).
    part fl → YAML hold-out наборов (2022–2024) под головы объектов, список `fl/fl_<tag>.tsv`; part ho → очередь `<tag>` (hold-out, ML, WORKERS 5).
    Имена `<tag>_<short_src>`; база с теми же слоями для U2 уже есть (`t4ub_<пара>_l1/l2`). Очереди и конфиги `t4p5h` не трогает."""
    frames, rows, items, seen = load_frames(), [], [], set()
    tpl = yaml.safe_load((FL_DIR / f"{FL_TEMPLATE}.yaml").read_text())
    for obj in objs:
        c0 = json.loads((CDIR / f"{obj}.json").read_text())
        p = obj.split("_")[1].upper()
        f = frames[p]["ch"]
        if part == "fl":
            for lab in head_labels(c0).values():
                name = set_name(p, lab) + "_w24"
                if name in seen:
                    continue
                seen.add(name)
                c = copy.deepcopy(tpl)
                c["name"], c["pair"], c["target"], c["mask"] = name, f"{p}/USDT:USDT", target_of(lab, f), "ma_cross_any"
                c["timerange"], c["selection"]["final_top_n"] = HO_TR[p], 14
                if write and not (FL_DIR / f"{name}.yaml").exists():
                    (FL_DIR / f"{name}.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
                rows.append(f"{p}\tfeature_lab/configs/{name}.yaml\t{f['short']}/{f['long']}/{f['kind']}")
            continue
        ch = copy.deepcopy(c0)
        cols = {k: latest_set(set_name(p, lab) + "_w24") for k, lab in head_labels(c0).items()}
        if any(v is None for v in cols.values()):
            print(f"{obj}: нет набора hold-out — пропуск ({cols})")
            continue
        ch["freqai"]["macross_head_cols"] = cols
        items.append((p, f"{tag}_{short_src(obj)}", ch, obj, "HO-w24", "XGBoostMultiMACross"))
    if part == "fl":
        if write:
            (OUT / "fl").mkdir(parents=True, exist_ok=True)
            (OUT / "fl" / f"fl_{tag}.tsv").write_text("\n".join(rows) + "\n")
        print(f"FL fl_{tag}: {len(rows)} наборов hold-out (2022–2024)")
        return
    write_batch(tag, "p5", items, write)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["p1", "choose", "g1b", "g1c", "fl", "auc", "u2", "p3", "p3b", "p3c", "carriers", "p4", "p4c",
                                                      "p5fl", "p5b", "p5h", "p5ufl", "p5uh"])
    ap.add_argument("--objs", nargs="*", default=[], help="p5ufl / p5uh: К2-объекты вне фаз 3–4")
    ap.add_argument("--need", action="store_true", help="p3b: только YAML лаборатории под недостающие метки")
    ap.add_argument("--pairs", nargs="+", default=list(PAIRS))
    ap.add_argument("--list", default="fl_t4")
    ap.add_argument("--tag", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if a.mode == "p1":
        mode_p1(a.pairs, a.write, a.tag or "t4p1")
    elif a.mode == "choose":
        mode_choose(a.pairs, a.write)
    elif a.mode == "g1b":
        mode_g1b(a.pairs, a.write, a.tag or "t4g")
    elif a.mode == "g1c":
        mode_g1c(a.pairs, a.write, a.tag or "t4s")
    elif a.mode == "fl":
        mode_fl(a.pairs, a.write, a.list)
    elif a.mode == "auc":
        mode_auc(a.pairs, a.write)
    elif a.mode == "u2":
        mode_u2(a.pairs, a.write, a.tag or "t4u")
    elif a.mode == "p3":
        mode_p3(a.pairs, a.write, a.tag or "t4p3")
    elif a.mode == "p3b":
        mode_p3b(a.pairs, a.write, a.need, a.tag or "t4p3b")
    elif a.mode == "p3c":
        mode_p3c(a.pairs, a.write, a.tag or "t4p3c")
    elif a.mode == "carriers":
        mode_carriers(a.pairs, a.write)
    elif a.mode == "p4":
        mode_p4(a.pairs, a.write, a.tag or "t4p4")
    elif a.mode == "p4c":
        mode_p4c(a.pairs, a.write, a.tag or "t4p4c")
    elif a.mode == "p5fl":
        mode_p5fl(a.pairs, a.write)
    elif a.mode in ("p5b", "p5h"):                                  # фаза 5: база со слоями (WORKERS 7) / hold-out (ML, WORKERS 5)
        mode_p5(a.pairs, a.write, a.tag or "t4p5", "base" if a.mode == "p5b" else "ho", skip_done=bool(a.tag) and a.tag != "t4p5")
    elif a.mode in ("p5ufl", "p5uh"):                               # фаза 5 для К2-объектов вне фаз 3–4 (U2)
        mode_p5u(a.objs, a.write, "fl" if a.mode == "p5ufl" else "ho", a.tag or "t4p5uh")


if __name__ == "__main__":
    main()
