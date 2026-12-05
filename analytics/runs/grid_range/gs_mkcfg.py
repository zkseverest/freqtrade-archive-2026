"""
Grid 1h / 4h, часть 4, блок R: конфиг freqtrade движка GridRangeP4 из узла стенда (только stdlib — на хосте ВПС2 нет pandas).
Шаблон — готовый конфиг части 1 (издержки, стейк 100 × 3, isolated, позиционная корректировка); секция grid = шаблон + ключи узла; стороны — из узла (по умолчанию both);
перевод ключей стенда: mfilt «va_w:<мин>:» → va_w_min (другие фильтры — ошибка: движок их не знает); base_tp_atr / base_tp_atr_short / sl_short — как есть.
Пары: A / B / C — части по 12 пар (порядок части 1), ALL — 36; max_open_trades = число пар (лимит не связывает).
    python3 analytics/runs/grid_range/gs_mkcfg.py --base runs/grid_1h4h/bt/gh_F1a_A_src.json --node s_6ea1:10 --pairs A --out runs/grid_1h4h_p4/bt/gs_F1aW_A_src.json
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ("TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR "
         "FIL 1000SHIB SOL ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
PARTS = {"A": ORDER[:12], "B": ORDER[12:24], "C": ORDER[24:], "ALL": ORDER}
ENGINE_SKIP = ("mfilt", "mfilt_rnd", "xfilt", "sub_rnd", "ml", "combo", "combo_rnd", "pat", "pfa_rnd", "confirm_rnd_p")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--node", required=True, help="<тег nodes_*.json>:<номер>")
    ap.add_argument("--pairs", default="ALL", choices=list(PARTS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.load(open(a.base))
    tag, k = a.node.split(":")
    node = json.load(open(os.path.join(HERE, f"nodes_{tag}.json")))[int(k)]
    g = dict(cfg["grid"])
    for key, v in node.items():
        if key in ENGINE_SKIP:
            continue
        g[key] = v
    g["sides"] = node.get("sides", "both")
    mf = str(node.get("mfilt", "") or "")
    if mf:
        atoms = [x for x in mf.split("+") if x]
        if len(atoms) != 1 or not atoms[0].startswith("va_w:") or atoms[0].split(":")[2] != "":
            raise SystemExit(f"движок GridRangeP4 не знает фильтр {mf}")
        g["va_w_min"] = float(atoms[0].split(":")[1])
    for key in ("xfilt", "combo", "pat"):
        if str(node.get(key, "") or "") not in ("", "off"):
            raise SystemExit(f"движок GridRangeP4 не знает ключ {key}={node[key]}")
    cfg["grid"] = g
    pairs = PARTS[a.pairs]
    cfg["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in pairs]
    cfg["max_open_trades"] = len(pairs)
    cfg["_comment_p4"] = f"Grid 1h/4h ч.4: узел {a.node}, пары {a.pairs}, шаблон {os.path.basename(a.base)}"
    json.dump(cfg, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(f"{a.out}: {cfg['timeframe']}, {len(pairs)} пар, стороны {g['sides']}, va_w_min {g.get('va_w_min', 0)}, base_tp_atr {g.get('base_tp_atr', 0)}")


if __name__ == "__main__":
    main()
