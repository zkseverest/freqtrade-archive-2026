#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs §14 v6 (03.10.2026) — разбор блока X8 по оценкам и zip (без прогонов; директор).

Режимы:
  share — доля обратных крестов с сигналом модели у носителя: N выходов `xc_exit_ml` варианта `px8a_<пара>_er_mlk0` ÷ N выходов `xc_exit`
          варианта `px8a_<пара>_er_xexit` (по годам IS и суммарно 2022–2025); `--write` → `x8/placebo_share.json` {пара: доля IS} для `px8p`.
  tab   — таблица §12.1 + колонка «режим» по паре: контроль и варианты (`--group a|b|c|p` — X8a носитель / X8b комбо / X8c база / плацебо),
          экв. USDT/год при стейке 100, Δ к контролю, PF ср / мин, сделок / год, DD, 2026, годы; «выходов правилом N / Σ» (теги `xc_exit*`,
          Σ закрытых правилом сделок, IS) и «переворотов N / Σ» (выходы `xc_flip*` и Σ открытых переворотом обратных сделок, IS).
  decomp — разложение к контролю по ключу (время входа, сторона): общие сделки (Σ у контроля, Σ у варианта, Δ), новые (только у варианта —
          после освобождения слота / переворота), потерянные (только у контроля); IS 2022–2025 и 2026 отдельно.
Запуск (docker VPS-2, как `_m2h_pairs_block0.py`): python _m2h_pairs_x8tab.py share [--write] | tab --group a | decomp --group a
"""
from __future__ import annotations

import argparse
import json

import numpy as np
import pandas as pd

from _m2h_pairs_block0 import IS, OUT, PAIRS, lookup, money_row, pf, trades
from _m2h_pairs_gen import X8_CARRIERS, X8_COMBOS, X8_VARS, base_name, load_frames

MODE_WORDS = {"er_xexit": "xexit · k0", "er_mlk0": "xexit_ml · k0", "er_mlk3": "xexit_ml · k3", "er_flip": "flip", "er_flipn": "flip_next",
              "er_fcexit": "fc_exit", "er_fchold": "fc_hold", "ps_xexit": "px_slow xexit · k0", "pf_xexit": "px_fast xexit · k0",
              "k0": "xexit · k0, с тейком", "k0_nt": "xexit · k0, без тейка", "exit": "плацебо exit", "flip": "плацебо flip"}
FLIP_TAGS = ("xc_flip", "xc_flipn", "xc_flip_p")
TF_MS = 2 * 3600 * 1000


def variants(p: str, group: str) -> tuple[str, list[tuple[str, str, str]]]:
    """(контроль, [(конфиг, режим словами, на чём)]) для пары и группы."""
    pl = p.lower()
    if group == "a":
        return X8_CARRIERS[p], [(f"px8a_{pl}_{c}", MODE_WORDS[c], "на носителе") for c in X8_VARS]
    if group == "p":
        return X8_CARRIERS[p], [(f"px8a_{pl}_er_mlk0", MODE_WORDS["er_mlk0"], "на носителе")] + \
            [(f"px8p_{pl}_{m}", MODE_WORDS[m], "на носителе") for m in ("exit", "flip")]
    if group == "b":
        src = next(s for s in X8_COMBOS if s.startswith(f"pp4b_{pl}_"))
        return src, [(f"px8b_{src[len('pp4b_'):]}_{c}", MODE_WORDS[c], "на комбо, поверх выхода комбо") for c in ("er_mlk0", "er_mlk3")]
    bn = base_name(p, load_frames()[p]["ch"])
    return bn, [(f"px8c_{pl}_{c}", MODE_WORDS[c], "на базе") for c in ("k0", "k0_nt")]


def rule_cols(cfg: str) -> tuple[str, str]:
    """(выходов правилом N / Σ, переворотов N / Σ обратных сделок) за IS."""
    t = trades(cfg, IS)
    if t.empty:
        return "—", "—"
    r = t[t["exit"].str.startswith("xc_exit")]
    f = t[t["exit"].isin(FLIP_TAGS)]
    keys = set()
    for _, x in f.iterrows():
        when = int(x["close"]) + (TF_MS if x["exit"] == "xc_flipn" else 0)
        keys.add((when, not bool(x["short"])))
    rev = t[[(int(o), bool(s)) in keys for o, s in zip(t["open"], t["short"])]]
    fl = f"{len(f)} / {rev['p'].sum():+.0f}" if len(f) else "0"
    return f"{len(r)} / {r['p'].sum():+.0f}", fl


def metrics(cfg: str, U: pd.DataFrame, P1: pd.DataFrame) -> dict | None:
    if cfg in U.index:
        r = U.loc[cfg]
        return dict(r=r, ret=r["ret_IS"], n=r["N_yr"], dd=r["DD_st"], s=r["S_IS"], pfa=r["PF_avg"], pfm=r["PF_min"], s26=r["S2026"])
    if cfg in P1.index:
        r = P1.loc[cfg]
        return dict(r=r, ret=r["ret_cap_pct"], n=r["N_yr"], dd=r["DD_st"], s=r["S_IS"], pfa=np.mean([r[f"PF{y}"] for y in IS]),
                    pfm=r["PF_min"], s26=r["S2026"])
    return None


def mode_tab(group: str) -> None:
    U, P1 = lookup()
    print("| Пара | Вариант | Режим · на чём | Экв. USDT/год | Δ к контролю | PF ср | PF мин | Сделок/год | DD | 2026 Σ | 2022 | 2023 | 2024 | 2025 | "
          "Выходов правилом N / Σ (IS) | Переворотов N / Σ (IS) |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for p in PAIRS:
        ctl, vs = variants(p, group)
        mc = metrics(ctl, U, P1)
        base_flat = mc["ret"] * mc["n"] if mc else np.nan
        for cfg, words, on in [(ctl, "контроль", "—")] + vs:
            m = metrics(cfg, U, P1)
            if m is None:
                print(f"| {p} | `{cfg}` | {words} · {on} | нет оценки | | | | | | | | | | | | |")
                continue
            _, flat, ddu = money_row(m["r"], m["ret"], m["n"], m["dd"], m["s"])
            d = "—" if cfg == ctl else f"{m['ret'] * m['n'] - base_flat:+.0f}"
            ex, fl = ("—", "—") if cfg == ctl else rule_cols(cfg)
            print(f"| {p} | `{cfg}` | {words} · {on} | {flat} | {d} | {m['pfa']:.2f} | {m['pfm']:.2f} | {m['n']:.0f} | {ddu} | {m['s26']:+.0f} | "
                  + " | ".join(str(m["r"][y]) for y in IS) + f" | {ex} | {fl} |")


def mode_decomp(group: str) -> None:
    print("| Пара | Вариант | Режим | Период | Общие N | Общие Σ контроль | Общие Σ вариант | Δ общие | Новые N / Σ | Потерянные N / Σ | Итого Δ |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for p in PAIRS:
        ctl, vs = variants(p, group)
        for per, yrs in (("IS 2022–2025", IS), ("2026", ("2026",))):
            tc = trades(ctl, yrs)
            kc = dict(zip(zip(tc["open"].astype("int64"), tc["short"]), tc["p"]))
            for cfg, words, _ in vs:
                tv = trades(cfg, yrs)
                if tv.empty or tc.empty:
                    continue
                kv = dict(zip(zip(tv["open"].astype("int64"), tv["short"]), tv["p"]))
                com = set(kc) & set(kv)
                new, lost = set(kv) - set(kc), set(kc) - set(kv)
                sc, sv = sum(kc[k] for k in com), sum(kv[k] for k in com)
                sn, sl = sum(kv[k] for k in new), sum(kc[k] for k in lost)
                print(f"| {p} | `{cfg}` | {words} | {per} | {len(com)} | {sc:+.0f} | {sv:+.0f} | {sv - sc:+.0f} | {len(new)} / {sn:+.0f} | "
                      f"{len(lost)} / {sl:+.0f} | {tv['p'].sum() - tc['p'].sum():+.0f} |")


def mode_share(write: bool) -> None:
    out = {}
    print("| Пара | Носитель | " + " | ".join(IS) + " | IS 2022–2025 |")
    print("|---|---|" + "---|" * (len(IS) + 1))
    for p in PAIRS:
        pl = p.lower()
        ta, tm = trades(f"px8a_{pl}_er_xexit", IS), trades(f"px8a_{pl}_er_mlk0", IS)
        cells = []
        for y in IS:
            na = int((ta[ta["y"] == int(y)]["exit"] == "xc_exit").sum())
            nm = int((tm[tm["y"] == int(y)]["exit"] == "xc_exit_ml").sum())
            cells.append(f"{nm} / {na} = {nm / na:.2f}" if na else "—")
        na, nm = int((ta["exit"] == "xc_exit").sum()), int((tm["exit"] == "xc_exit_ml").sum())
        out[p] = nm / na if na else 0.0
        print(f"| {p} | `{X8_CARRIERS[p]}` | " + " | ".join(cells) + f" | {nm} / {na} = {out[p]:.3f} |")
    if write:
        (OUT / "x8" / "placebo_share.json").write_text(json.dumps(out, indent=2) + "\n")
        print(f"записано {OUT / 'x8' / 'placebo_share.json'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["share", "tab", "decomp"])
    ap.add_argument("--group", default="a", choices=["a", "b", "c", "p"])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.mode == "share":
        mode_share(a.write)
    elif a.mode == "tab":
        mode_tab(a.group)
    else:
        mode_decomp(a.group)


if __name__ == "__main__":
    main()
