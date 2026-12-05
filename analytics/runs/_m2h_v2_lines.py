"""
Фабрика MACross-2H v2 — этап 2: выбор базы-чемпиона пары по сводке этапа 1 и генерация конфигов
линеек L1–L5 (базовый движок) + L2b EmV (если детектор пары есть) + L2e время (если скрин дал структуру).

Чемпион пары (бриф v2 §5): среди v2b_<пара>_{r1,r2,prev} с полными 4 IS-годами — макс мин PF среди
взявших гейт 1.15; если никто не взял — макс Σ IS (аннотация «без гейта»).

Линейки (имена конфигов `v2l_<пара>_<код>`):
  L1  tc33/tc50/tc100 — трейл runner trailc с отступом ⅓/½/1 × TP (ATR); atr10/atr20 — период ATR барьеров
  L2a dq50/dq67/dq75 — dtrend_gate max_q
  L2b em30/em40/em50 — EmV gate_p 0.3/0.4/0.5 (нужен CSV configs/regime2h/<PAIR>_2h_A_d30_Em_volrank.csv)
  L2c dwa/dwc/dda   — направление старшего тренда: неделя along / неделя against / день along
  L2d long/short    — только лонги / только шорты
  L2e time          — фильтр дней/часов из time_screen_summary.csv (только при «предложении»)
  L3  wd/wu/w1/w2/wa — недельный сайзинг (1.0/0.5, 1.75/1.0, 1.5/0.67, 1.75/0.5, 2.0/0.5)
  L4  i035m15 … i075m20 — интра k×m
  L5  rev           — выход по обратному кресту

ЗАПУСК (VPS-2, docker; analytics, configs примонтированы; runs — для сводки этапа 1)
  python3 analytics/runs/_m2h_v2_lines.py --pairs <список через запятую или all> --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

GATE: float = 1.15
SIZING: dict[str, tuple[float, float]] = {"wd": (1.0, 0.5), "wu": (1.75, 1.0), "w1": (1.5, 0.67), "w2": (1.75, 0.5), "wa": (2.0, 0.5)}
INTRA: tuple[tuple[float, float], ...] = ((0.35, 1.5), (0.35, 2.0), (0.5, 1.5), (0.5, 2.0), (0.75, 1.5), (0.75, 2.0))
REGIME_DIR = "/freqtrade/user_data/configs/regime2h"


def champion(report: pd.DataFrame, pair: str) -> tuple[str, str]:
    """(cfg чемпиона, аннотация) по правилу брифа v2 §5."""
    r = report[(report.pair == pair) & (report.is_years == 4)]
    if r.empty:
        return "", "нет полных IS-лет"
    g = r[r.years_ge_gate == 4]
    if not g.empty:
        best = g.sort_values(["pf_min", "usdt_is"], ascending=False).iloc[0]
        return best.cfg, f"гейт 1.15, мин PF {best.pf_min}, Σ {best.usdt_is:.0f}"
    best = r.sort_values("usdt_is", ascending=False).iloc[0]
    return best.cfg, f"БЕЗ гейта (мин PF {best.pf_min}), Σ {best.usdt_is:.0f}"


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: генератор линеек этапа 2")
    ap.add_argument("--report", default="/freqtrade/analytics/runs/m2h/batch_reports/v2b_report.csv")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--regime-dir", dest="regime_dir", default="/freqtrade/configs/regime2h",
                    help="где лежат CSV детекторов EmV на хосте (для проверки наличия)")
    ap.add_argument("--time-summary", dest="time_summary", default="/freqtrade/analytics/runs/m2h/time_screen/time_screen_summary.csv")
    ap.add_argument("--pairs", default="all")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    out, cdir = Path(args.out), Path(args.configs)
    out.mkdir(parents=True, exist_ok=True)
    rep = pd.read_csv(args.report)
    pairs = sorted(rep.pair.dropna().unique()) if args.pairs == "all" else [p.strip().upper() for p in args.pairs.split(",")]
    tsum = pd.read_csv(args.time_summary).set_index("pair") if Path(args.time_summary).exists() else pd.DataFrame()

    rows, queue = [], []
    for pair in pairs:
        cfg_name, note = champion(rep, pair)
        if not cfg_name:
            rows.append({"pair": pair, "champion": "—", "note": note, "configs": 0})
            continue
        base = json.loads((cdir / f"{cfg_name}.json").read_text())
        m = base["macross"]
        variants: dict[str, dict] = {}

        def add(code: str, patch: dict, top: dict | None = None) -> None:
            c = copy.deepcopy(base)
            c["macross"].update(copy.deepcopy(patch))
            if top:
                c.update(top)
            name = f"v2l_{pair.lower()}_{code}"
            c["bot_name"] = f"MACross-2H-{name}"
            variants[name] = c

        tp = float(m["tp_mult"])
        for code, frac in (("tc33", 1 / 3), ("tc50", 0.5), ("tc100", 1.0)):        # L1 трейл
            add(code, {"runner_mode": "trailc", "runner_trail_atr": round(tp * frac, 2)})
        for p_ in (10, 20):                                                          # L1 период ATR
            add(f"atr{p_}", {"atr_period": p_})
        for q in (0.5, 0.67, 0.75):                                                  # L2a dtrend
            add(f"dq{int(q * 100)}", {"dtrend_gate": {"max_q": q}})
        csv_host = Path(args.regime_dir) / f"{pair}_2h_A_d30_Em_volrank.csv"
        if csv_host.exists():                                                        # L2b EmV
            for p_ in (0.3, 0.4, 0.5):
                add(f"em{int(p_ * 100)}", {"vol_state": {"enabled": True, "log_entries": False},
                                            "regime": {"enabled": True, "gate_p": p_,
                                                       "file": f"{REGIME_DIR}/{pair}_2h_A_d30_Em_volrank.csv"}})
        add("dwa", {"dir_filter": {"tf": "w", "mode": "along"}})                    # L2c направление
        add("dwc", {"dir_filter": {"tf": "w", "mode": "against"}})
        add("dda", {"dir_filter": {"tf": "d", "mode": "along"}})
        add("long", {"sides": "long"})                                               # L2d стороны
        add("short", {"sides": "short"})
        if not tsum.empty and pair in tsum.index and str(tsum.loc[pair, "предложение"]) not in ("нет структуры", "nan"):
            prop = str(tsum.loc[pair, "предложение"])                                # L2e время
            tf: dict = {}
            for part in prop.split(";"):
                part = part.strip()
                if part.startswith("weekdays≠"):
                    bad = part.split("≠")[1].split("/")
                    wd_map = {"пн": 0, "вт": 1, "ср": 2, "чт": 3, "пт": 4, "сб": 5, "вс": 6}
                    tf["weekdays"] = [d for d in range(7) if d not in {wd_map[b] for b in bad}]
                elif part.startswith("hours≠"):
                    bad = {int(h) for h in part.split("≠")[1].split("/")}
                    tf["hours"] = [h for h in range(0, 24, 2) if h not in bad]
            if tf:
                add("time", {"time_filter": tf})
        for code, (up, dn) in SIZING.items():                                        # L3 сайзинг
            add(code, {"sizing": {"wtrend": {"up": up, "down": dn}}})
        for k, mm in INTRA:                                                          # L4 интра
            add(f"i{int(k * 100):03d}m{int(mm * 10)}", {"intra": {"enabled": True, "pullback_atr": k, "target_atr": mm}},
                top={"position_adjustment_enable": True})
        add("rev", {"exit_on_reverse_cross": True})                                  # L5 обратный крест

        for name, c in variants.items():
            if args.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"{pair}\tm2h/{name}\t-\tbase")
        rows.append({"pair": pair, "champion": cfg_name, "version": f"{m.get('kind','ema')[0]}{m['short']}/{m['long']} {m['sl_mult']}/{m['tp_mult']} hb{m['max_bars']}",
                     "note": note, "configs": len(variants), "emv": csv_host.exists()})
    r = pd.DataFrame(rows)
    r.to_csv(out / "v2_champions.csv", index=False)
    (out / "run_queue_v2l.tsv").write_text("\n".join(queue) + "\n")
    pd.set_option("display.width", 250)
    print("=== чемпионы пар (этап 1) и число конфигов линеек ===")
    print(r.to_string(index=False))
    print(f"\nконфигов линеек: {len(queue)} ({'записаны' if args.write else 'НЕ записаны, без --write'}); очередь {out}/run_queue_v2l.tsv (группа = пара)")


if __name__ == "__main__":
    main()
