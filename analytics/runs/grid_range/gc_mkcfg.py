"""
Grid 1h / 4h, часть 5, блоки G / K4: конфиг freqtrade движка GridRangeP5 из узла стенда (только stdlib — на хосте ВПС2 нет pandas). Копия `gs_mkcfg.py` части 4 +
ключи части 5 (gk_short_min / gk_n — как есть из узла) и слои капитала: --leverage (фикс), --lev-mode atr --lev-cap N (пол 3, запас 1 %), --max-open (лимит позиций;
по умолчанию = числу пар — лимит не связывает).
Шаблон — готовый конфиг части 1 (издержки, стейк 100 × 3, isolated, позиционная корректировка); секция grid = шаблон + ключи узла; стороны — из узла (по умолчанию both);
перевод ключей стенда: mfilt «va_w:<мин>:» → va_w_min (другие фильтры — ошибка: движок их не знает); base_tp_atr / base_tp_atr_short / sl_short — как есть.
Пары: A / B / C — части по 12 пар (порядок части 1), ALL — 36.
    python3 analytics/runs/grid_range/gc_mkcfg.py --base runs/grid_1h4h/bt/gh_F1a_A_src.json --node c_0a:1 --pairs A --out runs/grid_1h4h_p5/bt/gc_F1aGK_A_src.json
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ("TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR "
         "FIL 1000SHIB SOL ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
PARTS = {"A": ORDER[:12], "B": ORDER[12:24], "C": ORDER[24:], "ALL": ORDER}
ENGINE_SKIP = ("mfilt", "mfilt_rnd", "xfilt", "sub_rnd", "ml", "combo", "combo_rnd", "pat", "pfa_rnd", "confirm_rnd_p", "lev", "liq", "mfilt2", "mfilt2_rnd")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True)
    ap.add_argument("--node", required=True, help="<тег nodes_*.json>:<номер>")
    ap.add_argument("--pairs", default="ALL", choices=list(PARTS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--leverage", type=int, default=0, help="фикс. плечо (0 — как в шаблоне, 3)")
    ap.add_argument("--lev-mode", default="fixed", choices=["fixed", "atr"])
    ap.add_argument("--lev-cap", type=int, default=10)
    ap.add_argument("--max-open", type=int, default=0, help="лимит позиций (0 — число пар)")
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
            raise SystemExit(f"движок GridRangeP5 не знает фильтр {mf}")
        g["va_w_min"] = float(atoms[0].split(":")[1])
    xf = str(node.get("xfilt", "") or "")
    if xf:                                                       # блок H: правило шорта на признаках кэша → нативный ключ движка h_short (vhf28 / htf_age)
        names = {"S.grid_geometry__vhf28": "vhf28", "S.mr_geometry__htf_age": "htf_age"}
        atoms = []
        for atom in [x for x in xf.split("+") if x]:
            nm, rest = atom.split(":", 1)
            if nm not in names:
                raise SystemExit(f"движок GridRangeP5 не знает признак {nm} (xfilt {xf})")
            atoms.append(f"{names[nm]}:{rest}")
        g["h_short"] = "+".join(atoms)
    for key in ("combo", "pat"):
        if str(node.get(key, "") or "") not in ("", "off"):
            raise SystemExit(f"движок GridRangeP5 не знает ключ {key}={node[key]}")
    if a.leverage:
        g["leverage"] = a.leverage
    g["lev_mode"] = a.lev_mode
    if a.lev_mode == "atr":
        g["lev_cap"], g["lev_min"], g["lev_reserve"] = a.lev_cap, 3, 1.0
    cfg["grid"] = g
    pairs = PARTS[a.pairs]
    cfg["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in pairs]
    cfg["max_open_trades"] = a.max_open if a.max_open > 0 else len(pairs)
    cfg["_comment_p5"] = (f"Grid 1h/4h ч.5: узел {a.node}, пары {a.pairs}, плечо {a.lev_mode} {a.lev_cap if a.lev_mode == 'atr' else g.get('leverage')}, "
                          f"лимит {cfg['max_open_trades']}, шаблон {os.path.basename(a.base)}")
    json.dump(cfg, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(f"{a.out}: {cfg['timeframe']}, {len(pairs)} пар, стороны {g['sides']}, va_w_min {g.get('va_w_min', 0)}, base_tp_atr {g.get('base_tp_atr', 0)}, "
          f"gk_short_min {g.get('gk_short_min', 0)}, плечо {g['lev_mode']} {g.get('lev_cap') if g['lev_mode'] == 'atr' else g.get('leverage')}, лимит {cfg['max_open_trades']}")


if __name__ == "__main__":
    main()
