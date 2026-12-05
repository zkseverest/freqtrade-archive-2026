"""
Ветка MACross-2H — отчёт «топ-3 варианта на каждую пару» (запрос пользователя 05.09.2026).

Для каждой из 32 пар берёт 3 лучших варианта по Σusdt IS 2022–2025 и печатает таблицу
по годам: профит / PF / число сделок / метка FreqUI (Filename), а над таблицей — полный
разбор параметров конструкции: крест, стоп и тейк в ATR, горизонт, тайм-стоп, брейк-ивен,
трейл, гейт dtrend, недельный сайзинг, интра, ML (модель, гейт, квантиль, набор признаков,
сид), прогрев.

Метка FreqUI читается ИЗ zip (`backtest-result-*.json` внутри) — публикация делается
отдельно скриптом `scripts/factory/publish_to_frequi.py`, метка от неё не зависит.

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_top3_report.py --runs /freqtrade/runs \
      --zips /freqtrade/backtest_results/m2h/m2h --out /freqtrade/analytics/runs/m2h/top3.md
"""
from __future__ import annotations

import argparse
import json
import re
import zipfile
from pathlib import Path

import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
YEARS: tuple[int, ...] = (2021, 2022, 2023, 2024, 2025, 2026)


def val(text: str, key: str) -> float | None:
    """Значение из рамочной таблицы freqtrade."""
    m = re.search(rf"│\s*{re.escape(key)}\s*│\s*([^│]+?)\s*│", text)
    if not m:
        return None
    raw = m.group(1).replace("USDT", "").replace("%", "").strip().split()[0]
    try:
        return float(raw)
    except ValueError:
        return None


def frequi_stem(zip_path: Path) -> str:
    """Имя, под которым прогон виден в FreqUI (Filename) — из содержимого zip."""
    try:
        with zipfile.ZipFile(zip_path) as zf:
            for n in zf.namelist():
                st = Path(n).stem
                if st.startswith("backtest-result-") and not n.endswith("_config.json"):
                    return st
    except Exception:  # noqa: BLE001 — отсутствующий/битый zip не должен ронять отчёт
        pass
    return "—"


def params(cfg: dict) -> tuple[str, str]:
    """(короткое имя конструкции, развёрнутый разбор параметров)."""
    m = cfg.get("macross", {}) or {}
    pair = (cfg.get("exchange", {}).get("pair_whitelist") or ["?"])[0].split("/")[0]
    hb = m.get("max_bars")
    short = f"e{m.get('short')}/{m.get('long')} SL {m.get('sl_mult')} / TP {m.get('tp_mult')} ATR, горизонт {hb} свечей"
    p = [f"**Вход:** крест EMA {m.get('short')}/{m.get('long')} на закрытой свече 2h, "
         f"исполнение на открытии следующей",
         f"**Барьеры:** стоп {m.get('sl_mult')} ATR14, тейк {m.get('tp_mult')} ATR14 "
         f"(RR {round(float(m.get('tp_mult', 0)) / float(m.get('sl_mult', 1)), 2)}), "
         f"тайм-барьер {hb} свечей = {round(int(hb) / 12, 1)} сут"]
    if m.get("runner_mode"):
        p.append(f"**Трейл:** режим `{m['runner_mode']}`, откат {m.get('runner_trail_atr')} ATR "
                 f"от закрытого пика, потолок {m.get('runner_cap_bars')} свечей")
    else:
        p.append("**Трейл:** нет (родные тейк + тайм-барьер)")
    if m.get("exit_ts_bars"):
        p.append(f"**Тайм-стоп:** {m['exit_ts_bars']} свечей без плюса → выход")
    if m.get("exit_be_r"):
        p.append(f"**Брейк-ивен:** пик ≥ {m['exit_be_r']}R → стоп на цену входа")
    if m.get("dtrend_gate"):
        p.append(f"**Гейт dtrend:** не входить при растянутости дневного тренда выше "
                 f"квантиля {m['dtrend_gate'].get('max_q')} (окно "
                 f"{m['dtrend_gate'].get('window_days', 365)} дн)")
    sz = (m.get("sizing") or {}).get("wtrend")
    if sz:
        p.append(f"**Сайзинг недельный:** растущая неделя ×{sz.get('up')}, падающая ×{sz.get('down')} "
                 f"(режим по EMA5/20 недельных закрытий предыдущей недели)")
    if (m.get("sizing") or {}).get("vol"):
        p.append(f"**Сайзинг по волатильности:** {m['sizing']['vol']}")
    intra = m.get("intra") or {}
    if intra.get("enabled"):
        p.append(f"**Интра:** доп. вход при откате {intra.get('pullback_atr')} ATR от первого входа, "
                 f"частичный выход по цели {intra.get('target_atr')} ATR от доп. входа")
    else:
        p.append("**Интра:** нет")
    if "freqai" in cfg:
        fa = cfg["freqai"]
        blocks = ", ".join(fa.get("macross_feature_blocks", []) or [])
        heads = ", ".join(fa.get("macross_heads", []) or [])
        p.append(f"**ML:** {'2 головы' if len(fa.get('macross_heads', []) or []) > 1 else '1 голова'} "
                 f"({heads}), гейт `{m.get('gate')}` q={m.get('pred_quantile')}"
                 + (f", λ={m['score_lam']}" if m.get("score_lam") else "")
                 + f"; признаки — ЕДИНЫЕ ETH-структурные наборы `fl_ma_*` [{blocks}]"
                 f" (не пар-специфичные), окно обучения {fa.get('train_period_days')} дн, "
                 f"переобучение каждые {fa.get('backtest_period_days')} дн, "
                 f"сид {fa.get('model_training_parameters', {}).get('seed')}")
    else:
        p.append("**ML:** нет (база без модели)")
    p.append(f"**Прогрев:** {cfg.get('startup_candle_count') or 250} свечей"
             + ("" if cfg.get("startup_candle_count") else " (дефолт — для конструкций с "
                "dtrend/сайзингом числа требуют пересчёта на 2400, §17)"))
    p.append(f"**Каркас:** одна позиция на пару, ставка {cfg.get('stake_amount')} USDT, "
             f"плечо 3, комиссия {cfg.get('fee')} на сторону, исполнение внутри свечи по 1h")
    return f"{pair} · {short}", "  \n".join(p)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: топ-3 варианта на пару")
    ap.add_argument("--runs", default="/freqtrade/runs")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/top3.md")
    ap.add_argument("--top", type=int, default=3)
    args = ap.parse_args()
    runs, cfgdir, zips = Path(args.runs), Path(args.configs), Path(args.zips)

    rows = []
    for f in runs.glob("m2*/**/*.txt"):
        m = re.match(r"(.+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        t = f.read_text(errors="ignore")
        if "Profit factor" not in t:
            continue
        rows.append({"cfg": m.group(1), "year": int(m.group(2)),
                     "n": val(t, "Total/Daily Avg Trades"), "usdt": val(t, "Absolute profit"),
                     "pf": val(t, "Profit factor"), "dd": val(t, "Absolute drawdown")})
    d = pd.DataFrame(rows).drop_duplicates(subset=["cfg", "year"], keep="last")

    cfgs: dict[str, dict] = {}
    for cfg in d.cfg.unique():
        hit = list(cfgdir.glob(f"**/{cfg}.json"))
        if hit:
            try:
                cfgs[cfg] = json.loads(hit[0].read_text())
            except Exception:  # noqa: BLE001
                pass
    d["pair"] = d.cfg.map(lambda c: (cfgs.get(c, {}).get("exchange", {})
                                     .get("pair_whitelist", ["?"])[0].split("/")[0]
                                     if c in cfgs else None))
    d = d[d.pair.notna()]

    is_ = d[d.year.isin(IS_YEARS)]
    rank = (is_.groupby(["pair", "cfg"])
            .agg(years=("year", "nunique"), usdt_is=("usdt", "sum"), pf_min=("pf", "min"))
            .reset_index())
    rank = rank[rank.years == 4].sort_values(["pair", "usdt_is"], ascending=[True, False])

    out_lines = [
        "# MACross-2H — топ-3 конструкции на каждую пару (стенд freqtrade)",
        "",
        "Отчёт по запросу пользователя 05.09.2026. Ранжирование внутри пары — по сумме USDT",
        "за IS-годы 2022–2025 среди вариантов, посчитанных во всех четырёх годах.",
        "В ячейках: **профит USDT** · профит-фактор · число сделок. Столбец Filename —",
        "метка для поиска в FreqUI (https://freq.kos2ai.ru, форма Backtest → Filename).",
        "2021 и 2026 в отборе не участвовали — честные годы.",
        "",
        f"Разобрано прогонов: {len(d)}; пар: {rank.pair.nunique()}.",
        "",
    ]
    for pair, grp in rank.groupby("pair", sort=True):
        out_lines.append(f"## {pair}")
        out_lines.append("")
        for i, rec in enumerate(grp.head(args.top).itertuples(index=False), 1):
            cfg = rec.cfg
            title, plist = params(cfgs[cfg])
            gate = "✅ money-гейт PF ≥ 1.5 во всех IS-годах" if rec.pf_min >= 1.5 else \
                   f"мин PF по IS = {rec.pf_min}"
            out_lines += [f"### {i}. {title}", "",
                          f"Σ IS 2022–2025 = **{rec.usdt_is:+.0f} USDT** · {gate} · конфиг `{cfg}`", "",
                          plist, "",
                          "| год | профит USDT | PF | сделок | Filename в FreqUI |",
                          "|---|---|---|---|---|"]
            sub = d[d.cfg == cfg].set_index("year")
            for y in YEARS:
                if y not in sub.index:
                    out_lines.append(f"| {y} | — | — | — | — |")
                    continue
                r = sub.loc[y]
                z = zips / f"{cfg}_{y}.zip"
                out_lines.append(
                    f"| {y} | {r.usdt:+.1f} | {r.pf:.2f} | {int(r.n)} | `{frequi_stem(z)}` |")
            out_lines.append("")
    Path(args.out).write_text("\n".join(out_lines), encoding="utf-8")
    print(f"отчёт: {args.out} ({len(out_lines)} строк, пар {rank.pair.nunique()})")

    # список zip для публикации в FreqUI
    pub = [f"{zips}/{rec.cfg}_{y}.zip" for grp in
           [g.head(args.top) for _, g in rank.groupby("pair")] for rec in grp.itertuples(index=False)
           for y in YEARS if (zips / f"{rec.cfg}_{y}.zip").exists()]
    Path(args.out).with_suffix(".publish.txt").write_text("\n".join(pub), encoding="utf-8")
    print(f"к публикации в FreqUI: {len(pub)} zip → {Path(args.out).with_suffix('.publish.txt')}")


if __name__ == "__main__":
    main()
