"""
Генератор конфигов программы «EmV на парах пула» (бриф `agent/factory/briefs/EmV_pool_2026-08.md`).

Шаблоны — XLM-эталоны (лайт-референс `xlm_fc/xfc0_ref_v_q80_tc1_s42.json`, база `xlm_fc/xfc0_base_trailc1.json`):
лайт-конструкция у всех пар одинакова (sl-голова weights-14, вето q80, обучение 365/7, вес ×30), различаются
только пара и параметры креста/метки/выхода (`macross`). Паспорт пар — PAIRS (из MultiPair §2/§5.0r); любые
параметры можно переопределить ключами CLI (после свипа метки/выходов директор задаёт выбранные значения).

Использование: python3 analytics/runs/_gen_emv_pair.py <PAIR> <команда> <батч> [опции]
  base   <батч> [--sl --tp --h]        база MACrossBaseline: родные выходы + trailc ⅓/⅔/1 × tp (4 конфига, модель "base")
  labels <батч>                         свип метки на базе (родные выходы): sl ∈ {1.0,1.5,2.0} × tp = 2·sl × h ∈ {12,24,36} (9, "base")
  ref    <батч> [--sl --tp --h --runner none|trailc --trail X]   лайт-референс q80, сиды 42/44/46 (3, ML)
  gate   <батч> <regime_tag> [--p 0.5 0.6 0.7] [те же опции]     референс с42 + гейт детектора p (3, ML); файл
                                        `<REGIME_DIR_VPS>/<regime_tag>.csv` — CSV детектора пары
  seeds  <батч> <исходный батч> <узел,...>   копии узлов на сидах 44/46
Выход: user-data-ai/configs/pairs/emv_pool/<PAIR>/<батч>_<узел>[_s<сид>].json + run_queue_<батч>.tsv
(очередь: группа \\t конфиг \\t env \\t модель). На VPS-2 конфиги кладутся плоско в configs/pairs/.
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

ROOT = Path("/home/dev/trade")
TPL_ML = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc" / "xfc0_ref_v_q80_tc1_s42.json"
TPL_BASE = ROOT / "user-data-ai" / "configs" / "pairs" / "xlm_fc" / "xfc0_base_trailc1.json"
OUT_ROOT = ROOT / "user-data-ai" / "configs" / "pairs" / "emv_pool"
MODEL = "XGBoostMultiMACross"
REGIME_DIR_VPS = "/freqtrade/user_data/configs/regime"
SEEDS = (42, 44, 46)
SEEDS_CONFIRM = (44, 46)
STARTUP_BASE_VS = 2300           # база с флагом vol_state: окно ранга 365 д (как в VolState)

# Паспорт пар: крест / метка V2 (MultiPair §2 таблица; None = метки нет → свип `labels`) / выход по C1 §5.0r
# (runner "none" = родные тейк+тайм-барьер; "trailc" + trail в ATR). tag — короткое имя в конфигах.
PAIRS: dict[str, dict] = {
    "AVAX":  dict(pair="AVAX/USDT:USDT",  tag="avax520",   kind="ema", short=5,  long=20,  sl=1.5, tp=3.0, h=12, runner="none",   trail=None),
    "OP":    dict(pair="OP/USDT:USDT",    tag="op520",     kind="ema", short=5,  long=20,  sl=2.0, tp=6.0, h=24, runner=None,     trail=None),
    "ATOM":  dict(pair="ATOM/USDT:USDT",  tag="atom1050",  kind="ema", short=10, long=50,  sl=1.5, tp=3.0, h=36, runner="none",   trail=None),
    "BAND":  dict(pair="BAND/USDT:USDT",  tag="band1050",  kind="ema", short=10, long=50,  sl=1.0, tp=2.0, h=24, runner=None,     trail=None),
    "DOGE":  dict(pair="DOGE/USDT:USDT",  tag="doge1050",  kind="ema", short=10, long=50,  sl=1.5, tp=3.0, h=36, runner=None,     trail=None),
    "FIL":   dict(pair="FIL/USDT:USDT",   tag="fil1050",   kind="ema", short=10, long=50,  sl=2.0, tp=6.0, h=12, runner=None,     trail=None),
    "XRP":   dict(pair="XRP/USDT:USDT",   tag="xrp1050",   kind="ema", short=10, long=50,  sl=1.0, tp=2.0, h=36, runner="none",   trail=None),
    "XRP520": dict(pair="XRP/USDT:USDT",  tag="xrp520",    kind="ema", short=5,  long=20,  sl=None, tp=None, h=None, runner=None, trail=None),
    "1INCH": dict(pair="1INCH/USDT:USDT", tag="inch20100", kind="ema", short=20, long=100, sl=None, tp=None, h=None, runner=None, trail=None),
    "XLM":   dict(pair="XLM/USDT:USDT",   tag="xlm520",    kind="ema", short=5,  long=20,  sl=1.5, tp=3.0, h=24, runner="trailc", trail=1.0),
}


def spec_of(key: str, args: argparse.Namespace) -> dict:
    """Паспорт пары с переопределениями из CLI; проверка полноты метки/выхода."""
    s = dict(PAIRS[key])
    for k in ("sl", "tp", "h", "runner", "trail", "short", "long", "kind"):
        v = getattr(args, k, None)
        if v is not None:
            s[k] = v
    return s


def _need(s: dict, keys: tuple[str, ...], what: str) -> None:
    missing = [k for k in keys if s.get(k) is None]
    if missing:
        raise SystemExit(f"{what}: у пары не заданы {missing} — задай ключами CLI (после свипа `labels`/`base`)")


def macross_ml(s: dict) -> dict:
    """Секция macross лайт-конструкции: крест/метка/выход пары + вето q80 как у XLM-эталона."""
    m = {"kind": s["kind"], "short": s["short"], "long": s["long"], "sl_mult": s["sl"], "tp_mult": s["tp"],
         "max_bars": s["h"], "cost_frac": 0.0012, "pred_window": 50, "pred_min_events": 15,
         "gate": "slveto", "pred_quantile": 0.8}
    if s.get("runner") == "trailc":
        m.update({"runner_mode": "trailc", "runner_trail_atr": float(s["trail"]), "runner_cap_bars": 90})
    return m


def macross_base(s: dict) -> dict:
    """Секция macross базы без ML."""
    m = {"kind": s["kind"], "short": s["short"], "long": s["long"], "sl_mult": s["sl"], "tp_mult": s["tp"], "max_bars": s["h"]}
    if s.get("runner") == "trailc":
        m.update({"runner_mode": "trailc", "runner_trail_atr": float(s["trail"]), "runner_cap_bars": 90})
    return m


def out_dir(key: str) -> Path:
    d = OUT_ROOT / key
    d.mkdir(parents=True, exist_ok=True)
    return d


def write_cfg(key: str, cfg: dict, name: str) -> str:
    (out_dir(key) / f"{name}.json").write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return name


def write_queue(key: str, batch: str, rows: list[tuple[str, str, str]]) -> None:
    lines = [f"{g}\t{c}\t-\t{m}" for g, c, m in rows]
    (out_dir(key) / f"run_queue_{batch}.tsv").write_text("\n".join(lines) + "\n")
    print(f"{key}: run_queue_{batch}.tsv — {len(rows)} конфигов → {out_dir(key)}")


def base_cfg(key: str, s: dict, name: str, vs: bool = False) -> str:
    cfg = copy.deepcopy(json.loads(TPL_BASE.read_text()))
    cfg["exchange"]["pair_whitelist"] = [s["pair"]]
    cfg["bot_name"] = f"MACross-{name}"
    cfg["macross"] = macross_base(s)
    if vs:
        cfg["macross"]["vol_state"] = {"enabled": True, "gate_long": None, "gate_short": None, "log_entries": True}
        cfg["startup_candle_count"] = STARTUP_BASE_VS
    return write_cfg(key, cfg, name)


def ml_cfg(key: str, s: dict, name: str, seed: int, regime_tag: str | None = None, gate_p: float | None = None) -> str:
    cfg = copy.deepcopy(json.loads(TPL_ML.read_text()))
    cfg["exchange"]["pair_whitelist"] = [s["pair"]]
    cfg["bot_name"] = f"MACross-{name}"
    cfg["freqai"]["identifier"] = name
    cfg["freqai"]["model_training_parameters"]["seed"] = seed
    cfg["macross"] = macross_ml(s)
    if regime_tag is not None:
        cfg["macross"]["vol_state"] = {"enabled": True, "gate_long": None, "gate_short": None, "log_entries": True}
        cfg["macross"]["regime"] = {"enabled": True, "file": f"{REGIME_DIR_VPS}/{regime_tag}.csv", "gate_p": gate_p,
                                    "feature": False, "feature_fill": 0.5, "weight_mode": "", "weight_floor": 0.1, "weight_bw": 0.5}
    return write_cfg(key, cfg, name)


def cmd_base(key: str, s: dict, batch: str) -> None:
    _need(s, ("sl", "tp", "h"), "base")
    rows = []
    s0 = dict(s, runner="none", trail=None)
    rows.append(("base", base_cfg(key, s0, f"{batch}_{s['tag']}_base"), "base"))
    for frac, lab in ((1 / 3, "t13"), (2 / 3, "t23"), (1.0, "t1")):
        st = dict(s, runner="trailc", trail=round(frac * s["tp"], 3))
        rows.append(("trailc", base_cfg(key, st, f"{batch}_{s['tag']}_{lab}"), "base"))
    write_queue(key, batch, rows)


def cmd_labels(key: str, s: dict, batch: str) -> None:
    rows = []
    for sl in (1.0, 1.5, 2.0):
        for h in (12, 24, 36):
            st = dict(s, sl=sl, tp=2 * sl, h=h, runner="none", trail=None)
            rows.append(("labels", base_cfg(key, st, f"{batch}_{s['tag']}_sl{sl:g}tp{2 * sl:g}h{h}"), "base"))
    write_queue(key, batch, rows)


def cmd_ref(key: str, s: dict, batch: str) -> None:
    _need(s, ("sl", "tp", "h", "runner"), "ref")
    rows = [("ref", ml_cfg(key, s, f"{batch}_{s['tag']}ref_s{seed}", seed), MODEL) for seed in SEEDS]
    write_queue(key, batch, rows)


def cmd_gate(key: str, s: dict, batch: str, regime_tag: str, ps: list[float]) -> None:
    _need(s, ("sl", "tp", "h", "runner"), "gate")
    rows = [("gate", ml_cfg(key, s, f"{batch}_{s['tag']}p{int(round(p * 100))}_s42", 42, regime_tag, p), MODEL) for p in ps]
    write_queue(key, batch, rows)


def cmd_seeds(key: str, batch: str, src_batch: str, nodes: list[str]) -> None:
    rows = []
    for node in nodes:
        src = out_dir(key) / f"{src_batch}_{node}_s42.json"
        cfg0 = json.loads(src.read_text())
        for seed in SEEDS_CONFIRM:
            cfg = copy.deepcopy(cfg0)
            name = f"{batch}_{node}_s{seed}"
            cfg["bot_name"] = f"MACross-{name}"
            cfg["freqai"]["identifier"] = name
            cfg["freqai"]["model_training_parameters"]["seed"] = seed
            rows.append((node, write_cfg(key, cfg, name), MODEL))
    write_queue(key, batch, rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("key", choices=sorted(PAIRS))
    ap.add_argument("cmd", choices=["base", "labels", "ref", "gate", "seeds"])
    ap.add_argument("batch")
    ap.add_argument("rest", nargs="*")
    for k in ("sl", "tp", "trail"):
        ap.add_argument(f"--{k}", type=float)
    ap.add_argument("--h", type=int)
    ap.add_argument("--short", type=int)
    ap.add_argument("--long", type=int)
    ap.add_argument("--kind")
    ap.add_argument("--runner", choices=["none", "trailc"])
    ap.add_argument("--p", type=float, nargs="+", default=[0.5, 0.6, 0.7])
    args = ap.parse_args()
    s = spec_of(args.key, args)
    if args.cmd == "base":
        cmd_base(args.key, s, args.batch)
    elif args.cmd == "labels":
        cmd_labels(args.key, s, args.batch)
    elif args.cmd == "ref":
        cmd_ref(args.key, s, args.batch)
    elif args.cmd == "gate":
        if not args.rest:
            raise SystemExit("gate: нужен <regime_tag>")
        cmd_gate(args.key, s, args.batch, args.rest[0], args.p)
    elif args.cmd == "seeds":
        if len(args.rest) < 2:
            raise SystemExit("seeds: нужны <исходный батч> <узел,...>")
        cmd_seeds(args.key, args.batch, args.rest[0], args.rest[1].split(","))


if __name__ == "__main__":
    main()
