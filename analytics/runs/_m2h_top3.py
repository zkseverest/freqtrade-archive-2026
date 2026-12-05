"""
Ветка MACross-2H — сводка ТОП-3 конструкций на каждую пару (запрос пользователя 05.09.2026).

ЧТО ДЕЛАЕТ. Обходит все батчи ветки (`runs/m2*/`), собирает годовые метрики каждого прогона
(профит USDT, PF, число сделок), читает конфиг прогона и расшифровывает конструкцию:
крест EMA, стоп/тейк в ATR, горизонт в свечах, гейт dtrend, недельный сайзинг, интра,
трейл (runner), ML (гейт, квантиль, набор признаков), — и выбирает на каждую пару три
лучшие конструкции по Σ USDT за IS 2022–2025.

ВЫХОД: `top3_cells.csv` (все ячейки), `top3_summary.csv` (по конструкциям) и markdown
`top3_report.md` — по таблице на пару, ячейка = профит / PF / сделок.

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_top3.py --runs-root /freqtrade/runs \
      --configs /freqtrade/user_data/configs/pairs --out /freqtrade/analytics/runs/m2h/top3
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
ALL_YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)


def val(text: str, key: str) -> float | None:
    """Значение из рамочной таблицы freqtrade: `│ <key> │ <value> │`."""
    m = re.search(rf"│\s*{re.escape(key)}\s*│\s*([^│]+?)\s*│", text)
    if not m:
        return None
    raw = m.group(1).replace("USDT", "").replace("%", "").strip().split()[0]
    try:
        return float(raw)
    except ValueError:
        return None


def describe(cfg: dict) -> dict:
    """Расшифровка конструкции из конфига — человекочитаемые поля."""
    m = cfg.get("macross", {}) or {}
    fa = cfg.get("freqai", {}) or {}
    d = {
        "pair": (cfg.get("exchange", {}).get("pair_whitelist") or ["?"])[0].split("/")[0],
        "крест": f"e{m.get('short')}/{m.get('long')}",
        "стоп_ATR": m.get("sl_mult"),
        "тейк_ATR": m.get("tp_mult"),
        "горизонт_свечей": m.get("max_bars"),
        "dtrend": "",
        "сайзинг": "",
        "интра": "",
        "трейл": "",
        "ML": "нет",
        "признаки": "",
        "startup": cfg.get("startup_candle_count"),
    }
    dt = m.get("dtrend_gate") or {}
    if dt.get("max_q") is not None:
        d["dtrend"] = f"q{dt['max_q']}"
    sz = (m.get("sizing") or {}).get("wtrend") or {}
    if sz:
        d["сайзинг"] = f"нед. up×{sz.get('up')} / down×{sz.get('down')}"
    intra = m.get("intra") or {}
    if intra.get("enabled"):
        d["интра"] = f"k{intra.get('pullback_atr')} m{intra.get('target_atr')}"
    if m.get("runner_mode"):
        d["трейл"] = f"{m['runner_mode']} {m.get('runner_trail_atr')}ATR"
    if fa.get("enabled"):
        gate = m.get("gate", "")
        q = m.get("pred_quantile")
        lam = m.get("score_lam")
        d["ML"] = (f"{gate} q{q}" + (f" λ{lam}" if lam is not None else ""))
        blocks = fa.get("macross_feature_blocks") or []
        fset = fa.get("macross_feature_set")
        # ETH-набор = структурные fl_ma_* блоки из ETH-ветки; свой = именованный feature_set пары
        d["признаки"] = (f"ETH-структурные ({'+'.join(blocks)})" if blocks and not fset
                         else (f"свой: {fset}" if fset else "—"))
        d["seed"] = (fa.get("model_training_parameters") or {}).get("seed")
    return d


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: топ-3 конструкции на пару")
    ap.add_argument("--runs-root", dest="runs_root", default="/freqtrade/runs")
    ap.add_argument("--configs", default="/freqtrade/user_data/configs/pairs")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/top3")
    ap.add_argument("--top", type=int, default=3)
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    cfg_root = Path(args.configs)

    rows = []
    for f in sorted(Path(args.runs_root).glob("m2*/**/*.txt")):
        m = re.match(r"(.+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        cfg_name, year = m.group(1), int(m.group(2))
        text = f.read_text(errors="ignore")
        if "Profit factor" not in text:
            continue
        # конфиг: сначала в подкаталоге батча (runs/<b>/m2h/x.txt → configs/pairs/m2h/x.json)
        sub = f.parent.name
        cand = [cfg_root / sub / f"{cfg_name}.json", cfg_root / f"{cfg_name}.json",
                cfg_root / "m2h" / f"{cfg_name}.json"]
        cfg_path = next((c for c in cand if c.exists()), None)
        if cfg_path is None:
            continue
        cfg = json.loads(cfg_path.read_text())
        rec = describe(cfg)
        rec.update({"batch": f.parts[-3] if sub != f.parts[-2] else f.parts[-2],
                    "cfg": cfg_name, "year": year,
                    "usdt": val(text, "Absolute profit"),
                    "pf": val(text, "Profit factor"),
                    "n": val(text, "Total/Daily Avg Trades"),
                    "dd": val(text, "Absolute drawdown")})
        rows.append(rec)

    cells = pd.DataFrame(rows)
    cells.to_csv(out / "top3_cells.csv", index=False)

    meta_cols = ["pair", "крест", "стоп_ATR", "тейк_ATR", "горизонт_свечей", "dtrend",
                 "сайзинг", "интра", "трейл", "ML", "признаки"]
    is_ = cells[cells.year.isin(IS_YEARS)]
    agg = (is_.groupby(["cfg"] + meta_cols, dropna=False)
           .agg(years=("year", "nunique"), usdt_is=("usdt", "sum"), pf_min=("pf", "min"),
                n_is=("n", "sum"), dd_max=("dd", "max"))
           .reset_index())
    agg = agg[agg.years == len(IS_YEARS)]
    agg["n_per_year"] = (agg.n_is / len(IS_YEARS)).round(0)
    agg["гейт PF≥1.5"] = agg.pf_min >= 1.5
    agg["rank"] = agg.groupby("pair")["usdt_is"].rank(ascending=False, method="first")
    top = agg[agg["rank"] <= args.top].sort_values(["pair", "rank"])
    top.to_csv(out / "top3_summary.csv", index=False)

    # ── markdown-отчёт: таблица на пару, ячейка = профит / PF / сделок
    lines: list[str] = []
    for pair, grp in top.groupby("pair"):
        lines.append(f"\n### {pair}\n")
        lines.append("| # | конструкция | " + " | ".join(str(y) for y in ALL_YEARS)
                     + " | Σ IS | мин PF | сд/год |")
        lines.append("|---|---|" + "---|" * (len(ALL_YEARS) + 3))
        for _, r in grp.iterrows():
            cellrow = []
            for y in ALL_YEARS:
                c = cells[(cells.cfg == r.cfg) & (cells.year == y)]
                if c.empty or pd.isna(c.iloc[0].usdt):
                    cellrow.append("—")
                else:
                    x = c.iloc[0]
                    cellrow.append(f"{x.usdt:+.0f} / {x.pf:.2f} / {int(x.n)}")
            parts = [f"e{r['крест'][1:]}", f"SL {r['стоп_ATR']} / TP {r['тейк_ATR']} ATR",
                     f"гор. {int(r['горизонт_свечей'])} свечей"]
            for k, lbl in (("dtrend", "dtrend"), ("сайзинг", "сайзинг"), ("интра", "интра"),
                           ("трейл", "трейл")):
                if r[k]:
                    parts.append(f"{lbl}: {r[k]}")
            parts.append(f"ML: {r['ML']}" + (f" · признаки {r['признаки']}" if r["признаки"] else ""))
            gate = " ⭐ГЕЙТ" if r["гейт PF≥1.5"] else ""
            lines.append(f"| {int(r['rank'])} | {' · '.join(parts)}{gate} | "
                         + " | ".join(cellrow)
                         + f" | {r.usdt_is:+.0f} | {r.pf_min:.2f} | {int(r.n_per_year)} |")
    (out / "top3_report.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"прогонов разобрано: {len(cells)}; конструкций с полным IS: {len(agg)}; "
          f"пар: {agg.pair.nunique()}; в топ-{args.top}: {len(top)}")
    print(f"гейт PF≥1.5 берут: {int(agg['гейт PF≥1.5'].sum())} конструкций "
          f"({', '.join(sorted(agg[agg['гейт PF≥1.5']].pair.unique()))})")
    print(f"CSV/MD: {out}")


if __name__ == "__main__":
    main()
