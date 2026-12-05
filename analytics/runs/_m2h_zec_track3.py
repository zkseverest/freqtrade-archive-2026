#!/usr/bin/env python3
"""Трек ZEC, шаг 3 — ВТОРАЯ ГОЛОВА со свипом порогов (задание пользователя 10.09.2026).

К стоп-голове `sl` (вето) добавляется голова `tp` — вероятность того, что тейк будет задет
раньше стопа. Движок поддерживает два способа их совместить (`macross.gate`):

  `and2`  — двумерный гейт: вход, если `&-tp` ВЫШЕ своего перцентиля `pred_quantile`
            И `&-sl` НИЖЕ своего перцентиля `pred_quantile_2`. Два независимых порога.
  `score` — комбинированный балл `&-tp − lam × &-sl`, один перцентильный порог
            `pred_quantile`, коэффициент `macross.score_lam`.
            **При lam = 0 балл вырождается в чистую tp-голову** — это контроль
            «одна голова tp» к контролю «одна голова sl» из §27.5.

Ячейки (задание: «без EMV / с EMV + признаки eth или пар-специфичный в соответствии
с набором slveto»). Уточнение пользователя 10.09: у голов РАЗНЫЕ наборы — совпадает только
ИСТОЧНИК отбора. В ячейке ETH голова `sl` берёт ETH-набор под стоп, голова `tp` — ETH-набор
под тейк; в пар-специфичной ячейке обе головы берут ZEC-наборы, каждая свой.

  n_eth  без EmV,           sl = ETH-14 (d2fx_ctrl)      tp = ETH-15 (d2fc_ctrl)
  n_own  без EmV,           sl = ZEC-22 (zec2h_e520_own) tp = ZEC-21 (zec2h_e520_tp)
  e_eth  EmV прежний p0.40, sl = ETH-14                  tp = ETH-15   (база точки A §27.5)
  e_own  EmV прежний p0.40, sl = ZEC-22                  tp = ZEC-21

sl-наборы — те же, что стояли у `slveto` в §27.4–§27.5 (не переотбирались).
tp-наборы: ETH — готовый из линии d2fc; ZEC — Feature Lab 10.09 `zec2h_e520_tp`
(метка MFE в ATR, тот же крест ema5/20 и горизонт 36 свечей, что у sl-набора;
общих признаков с sl-набором всего 6 из 22/21).

Свип порогов в КАЖДОЙ ячейке (18 конфигов на ячейку):
  and2:  q_tp {0.20, 0.35, 0.50} × q_sl {0.70, 0.85, 0.95}   = 9
  score: lam {0.0, 0.5, 1.0}     × q    {0.30, 0.50, 0.70}   = 9

База — `z1_zec_e520_s3_h36` (EMA 5/20, стоп 3 / тейк 6 ATR14, тайм-барьер 36 свечей = 72 ч),
метка головы 48 ч (`label_bars` = 24), сид 42. Всего 4 × 18 = 72 конфига × 5 лет = 360 прогонов.

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track3.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd
import yaml

MODEL = "XGBoostMultiMACross"
LABEL = 24                                   # свечей 2h = 48 ч (лучшая метка §27.3–§27.5)
EMV_O4 = (0.40, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv")
CELLS = [("n_eth", "eth", False), ("n_own", "own", False),
         ("e_eth", "eth", True), ("e_own", "own", True)]
AND2 = [(qt, qs) for qt in (0.20, 0.35, 0.50) for qs in (0.70, 0.85, 0.95)]
SCORE = [(lam, q) for lam in (0.0, 0.5, 1.0) for q in (0.30, 0.50, 0.70)]


def load_own(path: str) -> list[str]:
    """Ядро признаков из selected_features.yaml Feature Lab → колонки с префиксом `%-`."""
    return [f"%-{f}" for f in yaml.safe_load(Path(path).read_text())["features"]]


def qcode(x: float) -> str:
    """0.35 → '35', 0.7 → '70' (двузначный код порога для имени конфига)."""
    return f"{int(round(x * 100)):02d}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC, шаг 3: вторая голова + свип порогов")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--eth-sl", dest="eth_sl", default="/freqtrade/configs/pairs/d2fx_ctrl_s42.json")
    ap.add_argument("--eth-tp", dest="eth_tp", default="/freqtrade/configs/pairs/d2fc_ctrl_s42.json")
    ap.add_argument("--own-sl", dest="own_sl", default="/freqtrade/analytics/runs/feature_lab/"
                                                      "20260910_120445_zec2h_e520_own/selected_features.yaml")
    ap.add_argument("--own-tp", dest="own_tp", default="/freqtrade/analytics/runs/feature_lab/"
                                                      "20260910_144109_zec2h_e520_tp/selected_features.yaml")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    tpl = json.loads(Path(args.template).read_text())
    base = json.loads((cdir / "z1_zec_e520_s3_h36.json").read_text())

    def head_cols(path: str, head: str) -> list[str]:
        """Набор головы из готового конфига линии (ETH): `macross_head_cols[&-<head>]`."""
        return json.loads(Path(path).read_text())["freqai"]["macross_head_cols"][f"&-{head}"]

    # у каждой головы СВОЙ набор; совпадает только источник отбора (ETH или ZEC)
    sets = {"eth": {"sl": head_cols(args.eth_sl, "sl"), "tp": head_cols(args.eth_tp, "tp")},
            "own": {"sl": load_own(args.own_sl), "tp": load_own(args.own_tp)}}
    queue, rows = [], []

    def make(cell: str, fset: str, emv: bool, gate: str, code: str, extra: dict) -> None:
        """Один конфиг: две головы на общем наборе признаков + заданный гейт."""
        c = copy.deepcopy(tpl)
        c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
        c["macross"] = copy.deepcopy(base["macross"])
        c["macross"].update({"gate": gate, "pred_window": 100, "pred_min_events": 15,
                             "feature_bars_scale": 2, "features_use_pair_cross": True,
                             "cost_frac": 0.0012, "label_bars": LABEL})
        c["macross"].update(extra)
        vs: dict = {"enabled": True, "log_entries": False}
        if fset == "eth":
            # ETH-набор головы `tp` содержит `%-vol_rank` — он появляется в пуле признаков
            # только по флагу `vol_state.feature` (так он и стоял в линии d2fc, откуда взят
            # набор). Гейт при этом не включается: `gate_long`/`gate_short` не заданы →
            # `vol_state.entry_gate` возвращает «разрешено» на всех барах, входы бит-в-бит.
            vs.update({"feature": True, "feature_fill": 0.5, "gate_long": None, "gate_short": None})
        if emv or fset == "eth":
            c["macross"]["vol_state"] = vs
        if emv:
            p, csv = EMV_O4
            c["macross"]["regime"] = {"enabled": True, "gate_p": p}
            c["macross"]["regime"]["file"] = csv     # обучение на всех крестах (soft, как точка A)
        c["freqai"]["macross_heads"] = ["tp", "sl"]  # cols[0] = tp (выше порога), cols[1] = sl (ниже)
        c["freqai"]["macross_head_cols"] = {"&-tp": sets[fset]["tp"], "&-sl": sets[fset]["sl"]}
        c["freqai"]["label_period_candles"] = LABEL
        c["freqai"]["feature_parameters"]["label_period_candles"] = LABEL
        name = f"z5_zec_{cell}_{code}"
        c["freqai"]["identifier"] = name
        c["startup_candle_count"] = 2400
        c["bot_name"] = f"MACross-2H-{name}"
        if args.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
        rows.append({"cfg": name, "ячейка": cell,
                     "EmV": "прежний p0.40" if emv else "—",
                     "набор sl": f"{'ETH' if fset == 'eth' else 'ZEC'}-{len(sets[fset]['sl'])}",
                     "набор tp": f"{'ETH' if fset == 'eth' else 'ZEC'}-{len(sets[fset]['tp'])}",
                     "гейт": gate,
                     "порог tp": extra.get("pred_quantile") if gate == "and2" else "—",
                     "порог sl": extra.get("pred_quantile_2") if gate == "and2" else "—",
                     "lam": extra.get("score_lam") if gate == "score" else "—",
                     "порог балла": extra.get("pred_quantile") if gate == "score" else "—"})

    for cell, fset, emv in CELLS:
        for qt, qs in AND2:
            make(cell, fset, emv, "and2", f"a{qcode(qt)}s{qcode(qs)}",
                 {"pred_quantile": qt, "pred_quantile_2": qs})
        for lam, q in SCORE:
            make(cell, fset, emv, "score", f"L{qcode(lam)}q{qcode(q)}",
                 {"pred_quantile": q, "score_lam": lam})
    if args.write:
        (out / "run_queue_z5.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z5_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), "
          f"прогонов × 5 лет = {len(queue) * 5}")
    for src in ("eth", "own"):
        sl, tp = set(sets[src]["sl"]), set(sets[src]["tp"])
        print(f"наборы {src}: sl {len(sl)}, tp {len(tp)}, общих {len(sl & tp)}")
    print(pd.DataFrame(rows).head(20).to_string(index=False))


if __name__ == "__main__":
    main()
