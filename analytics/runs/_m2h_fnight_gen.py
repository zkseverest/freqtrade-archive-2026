#!/usr/bin/env python3
"""MACross-2H — НОЧНАЯ ФАБРИКА по 31 паре (решение пользователя 15.09.2026: «по всем остальным парам подготовь
фабрику на ночь»). Перенос КОНВЕЙЕРА трека ZEC (не наборов признаков: наборы подбираются на каждой паре заново)
на исправленный ML-стенд (`thr_mask_do_predict` + WARMUP=6).

База пары = чемпион v2 (`v2_champions.csv`: крест, SL/TP, барьер) — линейки без ML на ней уже считались
корректно (v2l1/v2l2, дефект нулей прогрева касался только FreqAI).

Режимы:
  --mode fl     конфиги Feature Lab `fn_<pair>_sl14.yaml`: набор под голову «стоп» (`ma_cross_stop_survival`
                margin, горизонт 24, стоп пары), маска `ma_cross_any` + MA_CROSS_PRIMARY пары, ёмкость 14 —
                протокол §27.7 / z6; список `fn_fl_list.tsv` (pair, yaml, cross) для ночного сценария;
  --mode ml     6 ML-конфигов на пару (батч fn1): sv50, sv70 (вето стоп-головой на своём наборе, q 0.5 / 0.7),
                eth80 (контроль — набор ETH-14, q 0.8), sv50i и eth80i (+ интра 0.35/2.0), sv50t25 (+ трейл 2.5 ATR);
                метка 24 свечи, окно порога 100, сид 42;
  --mode state  фаза 2 (после детекторов состояния S для пар списка): гейт под 35 % крестов пары → конфиги fn2:
                base_S35, base_S35i (v2l интра 0.35/2.0 + гейт), sv50i_S35.
Приоритет пар (очередь fn1): сначала «болезнь ZEC» (единственный минус — 2023), затем пары с гейтом и слабым
годом 1.15–1.3, затем пары с гейтом, затем глубокий 2023.
Запуск в docker: python3 /freqtrade/analytics/runs/_m2h_fnight_gen.py --mode fl|ml|state --write
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

ROOT = Path("/freqtrade")
ORDER = ["SUSHI", "QTUM", "XRP", "1000SHIB", "BCH", "BTC", "DOT", "1INCH", "EGLD", "ETH", "BAND", "XMR", "HBAR", "ATOM",
         "IOTA", "SOL", "BNB", "LTC", "XLM", "AVAX", "DASH", "NEAR", "ENJ", "AAVE", "LINK", "OP", "TRX", "ARPA", "DOGE",
         "ADA", "FIL"]
STATE_PAIRS = ["SUSHI", "QTUM", "XRP", "1000SHIB", "BCH", "BTC"]
LABEL = 24
CONT_STATE = "/freqtrade/user_data/configs/regime2h_state"


def champions() -> dict[str, str]:
    """pair → конфиг базы-чемпиона v2 (без ZEC)."""
    out = {}
    for f in ("v2_lines/v2_champions.csv", "v2_lines_ext/v2_champions.csv"):
        d = pd.read_csv(ROOT / "analytics/runs/m2h" / f)
        out.update(dict(zip(d["pair"], d["champion"])))
    out.pop("ZEC", None)
    return out


def base_cfg(cdir: Path, name: str) -> dict:
    return json.loads((cdir / f"{name}.json").read_text())


def cross_str(m: dict) -> str:
    return f"{m['short']}/{m['long']}/{m['kind']}"


def mode_fl(a: argparse.Namespace, ch: dict[str, str], cdir: Path) -> None:
    tpl = yaml.safe_load((ROOT / "analytics/feature_lab/configs/zec2h_e520_sl14_h24.yaml").read_text())
    fl_dir = ROOT / "analytics/feature_lab/configs"
    rows = []
    for pair in ORDER:
        if pair not in ch:
            continue
        m = base_cfg(cdir, ch[pair])["macross"]
        c = copy.deepcopy(tpl)
        c["name"] = f"fn_{pair}_sl14"
        c["pair"] = f"{pair}/USDT:USDT"
        c["target"]["params"] = {"horizon": LABEL, "sl_mult": float(m["sl_mult"]), "mode": "margin",
                                 "short": int(m["short"]), "long": int(m["long"]), "kind": m["kind"]}
        c["mask"] = "ma_cross_any"
        c.pop("mask_diagnostic", None)
        if a.write:
            (fl_dir / f"fn_{pair}_sl14.yaml").write_text(yaml.safe_dump(c, allow_unicode=True, sort_keys=False))
        rows.append(f"{pair}\tfeature_lab/configs/fn_{pair}_sl14.yaml\t{cross_str(m)}")
    if a.write:
        (a.out / "fn_fl_list.tsv").write_text("\n".join(rows) + "\n")
    print(f"FL-конфигов: {len(rows)}")


def latest_set(pair: str) -> list[str] | None:
    runs = sorted((ROOT / "analytics/runs/feature_lab").glob(f"*_fn_{pair}_sl14"))
    for r in reversed(runs):
        p = r / "selected_features.yaml"
        if p.exists():
            feats = yaml.safe_load(p.read_text()).get("features") or []
            if feats:
                return [f"%-{f}" for f in feats]
    return None


def ml_config(tpl: dict, base: dict, pair: str, head_set: list[str], q: float, name: str, extra: dict) -> dict:
    c = copy.deepcopy(tpl)
    c["exchange"]["pair_whitelist"] = [f"{pair}/USDT:USDT"]
    m = base["macross"]
    c["macross"] = {"kind": m["kind"], "short": int(m["short"]), "long": int(m["long"]), "sl_mult": float(m["sl_mult"]),
                    "tp_mult": float(m["tp_mult"]), "max_bars": int(m["max_bars"]),
                    "gate": "slveto", "pred_quantile": q, "pred_window": 100, "pred_min_events": 15,
                    "feature_bars_scale": 2, "features_use_pair_cross": True, "cost_frac": 0.0012,
                    "label_bars": LABEL, "thr_mask_do_predict": True}
    c["macross"].update(extra.get("macross", {}))
    for k, v in extra.items():
        if k != "macross":
            c[k] = v
    c["freqai"]["macross_heads"] = ["sl"]
    c["freqai"]["macross_head_cols"] = {"&-sl": head_set}
    c["freqai"]["label_period_candles"] = LABEL
    c["freqai"]["feature_parameters"]["label_period_candles"] = LABEL
    c["freqai"]["identifier"] = name
    c["freqai"]["model_training_parameters"]["seed"] = 42
    c["startup_candle_count"] = 2400
    c["bot_name"] = f"MACross-2H-{name}"
    return c


def mode_ml(a: argparse.Namespace, ch: dict[str, str], cdir: Path) -> None:
    tpl = base_cfg(cdir, "m2ret_dash_slv08")
    eth14 = base_cfg(cdir, "z9_cmp_eth14_n_q80")["freqai"]["macross_head_cols"]["&-sl"]
    intra = {"macross": {"intra": {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0}}, "position_adjustment_enable": True}
    trail = {"macross": {"runner_mode": "trailc", "runner_trail_atr": 2.5}}
    queue, grid, missing = [], ["cfg;pair;variant;set;q;overlay"], []
    for pair in ORDER:
        if pair not in ch:
            continue
        base = base_cfg(cdir, ch[pair])
        own = latest_set(pair)
        if own is None:
            missing.append(pair)
        plan = []
        if own:
            plan += [("sv50", own, 0.5, {}, "own"), ("sv70", own, 0.7, {}, "own"),
                     ("sv50i", own, 0.5, intra, "own"), ("sv50t25", own, 0.5, trail, "own")]
        plan += [("eth80", eth14, 0.8, {}, "eth14"), ("eth80i", eth14, 0.8, intra, "eth14")]
        for code, hs, q, extra, setname in plan:
            name = f"fn1_{pair.lower()}_{code}"
            c = ml_config(tpl, base, pair, hs, q, name, extra)
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"{pair}\tm2h/{name}\t-\tXGBoostMultiMACross")
            ov = "intra" if "intra" in extra.get("macross", {}) else ("trail25" if "runner_mode" in extra.get("macross", {}) else "—")
            grid.append(f"{name};{pair};{code};{setname};{q};{ov}")
    if a.write:
        (a.out / "run_queue_fn1.tsv").write_text("\n".join(queue) + "\n")
        (a.out / "fn1_grid.csv").write_text("\n".join(grid) + "\n")
    print(f"ML-конфигов fn1: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов {len(queue) * 5}; "
          f"пар без своего набора (только ETH-14): {missing or 'нет'}")


def mode_state(a: argparse.Namespace, ch: dict[str, str], cdir: Path) -> None:
    sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "analytics"))
    from analytics.signals._ma_cross_core import cross_dir
    queue, grid = [], ["cfg;pair;variant;csv"]
    for pair in STATE_PAIRS:
        if pair not in ch:
            continue
        det = sorted((ROOT / f"analytics/runs/m2h/zec_state_{pair}/detector").glob(f"{pair}_2h_S36_k*_ac.csv"))
        if not det:
            print(f"  {pair}: детектора нет — пропуск"); continue
        base = base_cfg(cdir, ch[pair]); m = base["macross"]
        c = pd.read_csv(det[-1]); c["date"] = pd.to_datetime(c["date"], utc=True).astype("datetime64[ns, UTC]")
        df = pd.read_feather(ROOT / f"data/binance/futures/{pair}_USDT_USDT-2h-futures.feather")
        df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
        df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
        cm = pd.DataFrame({"date": df["date"], "cross": cross_dir(df, int(m["short"]), int(m["long"]), m["kind"]).to_numpy(float) != 0})
        is_cross = c[["date"]].merge(cm, on="date", how="left")["cross"].fillna(False).to_numpy(bool)
        p = c["regime_bad_prob"].to_numpy(float)
        msk = np.isin(c["date"].dt.year.to_numpy(), (2022, 2023, 2024, 2025)) & np.isfinite(p) & is_cross
        thr = float(np.quantile(p[msk], 0.65))
        gate = f"gate_{pair.lower()}_ac35.csv"
        if a.write:
            pd.DataFrame({"date": c["date"], "regime_bad_prob": np.where(np.isfinite(p), (p > thr).astype(float), np.nan)}).to_csv(
                ROOT / "configs/regime2h_state" / gate, index=False)
        reg = {"enabled": True, "gate_p": 0.5, "file": f"{CONT_STATE}/{gate}"}
        srcs = [("base_S35", base, "base"), ("base_S35i", base_cfg(cdir, f"v2l_{pair.lower()}_i035m20"), "base")]
        sv = cdir / f"fn1_{pair.lower()}_sv50i.json"
        if sv.exists():
            srcs.append(("sv50i_S35", json.loads(sv.read_text()), "XGBoostMultiMACross"))
        for code, src, model in srcs:
            cc = copy.deepcopy(src); cc.setdefault("macross", {})["regime"] = reg
            name = f"fn2_{pair.lower()}_{code}"
            if "freqai" in cc:
                cc["freqai"]["identifier"] = name
            cc["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(cc, indent=2, ensure_ascii=False))
            queue.append(f"{pair}\tm2h/{name}\t-\t{model}")
            grid.append(f"{name};{pair};{code};{gate}")
        print(f"  {pair}: порог p>{thr:.3f}, крестов флаговано по годам "
              + "/".join(str(int(np.nansum(p[(c['date'].dt.year.to_numpy() == y) & is_cross] > thr))) for y in (2022, 2023, 2024, 2025, 2026)))
    if a.write:
        (a.out / "run_queue_fn2.tsv").write_text("\n".join(queue) + "\n")
        (a.out / "fn2_grid.csv").write_text("\n".join(grid) + "\n")
    print(f"конфигов fn2: {len(queue)}, прогонов {len(queue) * 5}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("fl", "ml", "state"), required=True)
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/fnight")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    a.out = Path(a.out); a.out.mkdir(parents=True, exist_ok=True)
    ch = champions(); cdir = Path(a.configs)
    {"fl": mode_fl, "ml": mode_ml, "state": mode_state}[a.mode](a, ch, cdir)


if __name__ == "__main__":
    main()
