"""
Grid 1h / 2h / 4h, часть 3, блок F: конфиг freqtrade прототипа `GridRangeMultiTF` (один бот, сигналы 1h / 2h / 4h). Только stdlib (на хосте ВПС2 нет pandas).
Узел ТФ — секция grid готового конфига одиночного движка («cfg:<путь>») или узел стенда («node:<тег nodes_*.json>:<номер>»); плечо ТФ — «fixed:<L>» | «atr:<cap>».

    python3 analytics/runs/grid_range/gv_mkcfg.py --tf 1h=cfg:runs/grid_1h4h/bt/gh_F1a_A_src.json --tf 4h=cfg:runs/grid_1h4h/bt/gh_F4v_src.json \
        --lev 1h=atr:10 --lev 4h=fixed:3 --pairs TRX LTC … --max-open-trades 10 [--pause 1h:3:24:24] [--first-year] --out runs/grid_1h4h_p3/bt/gv_x_src.json
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
P10 = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26 = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()


def node_of(spec: str) -> dict:
    """Секция grid узла ТФ: cfg:<конфиг одиночного движка> | node:<тег>:<номер>."""
    kind, rest = spec.split(":", 1)
    if kind == "cfg":
        p = rest if os.path.isabs(rest) else os.path.join(ROOT, rest)
        return dict(json.load(open(p))["grid"])
    if kind == "node":
        tag, k = rest.rsplit(":", 1)
        return dict(json.load(open(os.path.join(HERE, f"nodes_{tag}.json")))[int(k)])
    raise SystemExit(f"узел {spec}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tf", action="append", required=True, help="<ТФ>=<узел>")
    ap.add_argument("--lev", action="append", default=[], help="<ТФ>=fixed:<L> | atr:<cap>")
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--max-open-trades", type=int, default=None)
    ap.add_argument("--pause", default="", help="<ТФ>:<limit>:<lookback>:<stop> — пауза входов ТФ после стопов этого ТФ (как StoplossGuard)")
    ap.add_argument("--first-year", action="store_true")
    ap.add_argument("--base", default=os.path.join(HERE, "grid_base_config.json"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.load(open(a.base))
    cfg["timeframe"] = "1h"
    base_grid = dict(cfg["grid"])
    gtf = {}
    for s in a.tf:
        tf, spec = s.split("=", 1)
        node = node_of(spec)
        node.pop("trade_from", None)                     # окно — общий grid.trade_from (gh_cfg_from.py)
        gtf[tf] = node
    for s in a.lev:
        tf, spec = s.split("=", 1)
        mode, v = spec.split(":")
        if mode == "fixed":
            gtf[tf].update({"lev_mode": "fixed", "leverage": float(v)})
        elif mode == "atr":
            gtf[tf].update({"lev_mode": "atr", "lev_cap": int(v), "lev_min": 3, "lev_reserve": 1.0})
        else:
            raise SystemExit(f"плечо {s}")
    cfg["grid"] = base_grid
    cfg["grid_tf"] = gtf
    mt = {"first_year": 1 if a.first_year else 0}
    if a.pause:
        tf, lim, lb, st = a.pause.split(":")
        mt["pause"] = {"tf": tf, "limit": int(lim), "lookback": int(lb), "stop": int(st)}
    cfg["grid_mt"] = mt
    pairs = a.pairs or (P10 + P26)
    cfg["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in pairs]
    cfg["max_open_trades"] = a.max_open_trades if a.max_open_trades is not None else len(pairs)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(cfg, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(a.out, json.dumps({"grid_tf": {k: {x: v[x] for x in ("sl", "step", "lev_mode", "leverage", "lev_cap") if x in v} for k, v in gtf.items()},
                             "grid_mt": mt, "pairs": len(pairs), "max_open_trades": cfg["max_open_trades"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
