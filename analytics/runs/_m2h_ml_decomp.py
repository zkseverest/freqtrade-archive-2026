"""
Ветка MACross-2H — разложение ML-точек на чистом стенде по группам сделок (журнал §21.3).

Плацебо задания (§4, `_m2h_ml_placebo.py`) считало долю оставленных сделок как
N_точки / N_контроля. Но точка содержит сделки, которых в контроле нет вовсе («новые»:
вход на кресте, который в контроле был заблокирован открытой позицией — после вето слот
свободен). Случайный отсев по сделкам контроля таких сделок породить не может, поэтому доля
оставленных завышена, ожидание плацебо смещено вверх, а вклад новых сделок скрыт внутри Σ.

Здесь для каждой точки (пара × узел):
  контроль = kept ∪ veto ∪ slot;   точка = kept ∪ new.
  1. Σ / средний профит / доля стопов по каждой из четырёх групп.
  2. Плацебо РАНЖИРОВАНИЯ: случайный отсев контроля до доли n_kept / n_ctrl по годам
     (500 розыгрышей) против Σ_kept — отвечает «отбирает ли модель лучшие сделки контроля»
     без эффекта заполнения слотов.
  3. Новые сделки: доля входов внутри открытой сделки контроля (механизм освобождённого
     слота), средний профит и доля стопов против групп контроля.
  4. Таблица по годам: N / Σ / PF контроля, точки и группы kept (для журнала §21.3).

ЗАПУСК (VPS-2, docker; аналитика и результаты примонтированы в /freqtrade)
  python3 analytics/runs/_m2h_ml_decomp.py --zips /freqtrade/backtest_results/m2h/m2h \
      --ctrl m2mlp_{pair} --points m2ret_{pair}_{node} --out /freqtrade/analytics/runs/m2h/ml_retest
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
PAIRS: tuple[str, ...] = ("dash", "sol", "xlm", "avax")
NODES: tuple[str, ...] = ("slv06", "slv08", "slv09", "sc10q25", "sc10q40")
N_DRAWS: int = 500


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade (json внутри)."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open"] = pd.to_datetime(t["open_date"])
    t["close"] = pd.to_datetime(t["close_date"])
    return t


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def load_years(zips: Path, cfg: str) -> dict[int, pd.DataFrame]:
    """Сделки по IS-годам; отсутствующий год — пустой df."""
    out: dict[int, pd.DataFrame] = {}
    for y in IS_YEARS:
        z = zips / f"{cfg}_{y}.zip"
        out[y] = trades(z) if z.exists() else pd.DataFrame()
    return out


def placebo(ctrl: dict[int, pd.DataFrame], keep_frac: dict[int, float], rng: np.random.Generator) -> np.ndarray:
    """500 случайных отсевов: по каждому году оставляем долю keep_frac[y] сделок контроля; Σ IS."""
    sums: list[float] = []
    for _ in range(N_DRAWS):
        s = 0.0
        for y in IS_YEARS:
            c = ctrl[y]
            if c.empty:
                continue
            k = int(round(len(c) * keep_frac[y]))
            idx = rng.choice(len(c), size=k, replace=False) if k < len(c) else np.arange(len(c))
            s += float(c.profit_abs.to_numpy(float)[idx].sum())
        sums.append(s)
    return np.asarray(sums)


def inside_open(t0: pd.Timestamp, ref: pd.DataFrame) -> bool:
    """Попадает ли момент t0 внутрь какой-либо открытой сделки ref."""
    return bool(((ref.open < t0) & (ref.close > t0)).any())


def split_groups(c: pd.DataFrame, m: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Группы: kept / veto / slot (сделки контроля) и new (сделки точки, отсутствующие в контроле)."""
    empty = c.iloc[0:0] if not c.empty else m.iloc[0:0]
    if c.empty:
        return {"kept": empty, "veto": empty, "slot": empty, "new": m}
    in_ml = c.open.isin(set(m.open)) if not m.empty else pd.Series(False, index=c.index)
    kept, miss = c[in_ml], c[~in_ml]
    if m.empty:
        return {"kept": kept, "veto": miss, "slot": miss.iloc[0:0], "new": m}
    blocked = miss.open.apply(lambda t0: inside_open(t0, m))
    new = m[~m.open.isin(set(c.open))]
    return {"kept": kept, "veto": miss[~blocked], "slot": miss[blocked], "new": new}


def stat(g: pd.DataFrame) -> tuple[int, float, float, float]:
    """(N, Σ, средний, доля стопов) группы."""
    if g.empty:
        return 0, 0.0, float("nan"), float("nan")
    v = g.profit_abs.to_numpy(float)
    return len(g), float(v.sum()), float(v.mean()), float((g.exit_reason == "stop_loss").mean())


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: разложение ML-точек kept/veto/slot/new")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--ctrl", default="m2mlp_{pair}")
    ap.add_argument("--points", default="m2ret_{pair}_{node}")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/ml_retest")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--pairs", default=",".join(PAIRS), help="пары через запятую (нижний регистр в именах конфигов)")
    ap.add_argument("--nodes", default=",".join(NODES), help="узлы через запятую (подставляются в --points)")
    ap.add_argument("--name", default="ml_retest", help="префикс CSV-результатов (<name>_decomp.csv, <name>_years.csv)")
    args = ap.parse_args()
    pairs = [p.strip().lower() for p in args.pairs.split(",") if p.strip()]
    nodes = tuple(n.strip() for n in args.nodes.split(",") if n.strip())
    zips, out = Path(args.zips), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    rows: list[dict] = []
    yrows: list[dict] = []
    for pair in pairs:
        ctrl = load_years(zips, args.ctrl.format(pair=pair))
        if all(ctrl[y].empty for y in IS_YEARS):
            print(f"{pair.upper()}: нет контроля {args.ctrl.format(pair=pair)} — пропуск")
            continue
        for y in IS_YEARS:
            n, s, a, sl = stat(ctrl[y])
            yrows.append({"pair": pair.upper(), "node": "ctrl", "year": y, "n": n, "usdt": round(s, 1),
                          "pf": round(pf(ctrl[y].profit_abs.to_numpy(float)), 2) if n else np.nan,
                          "n_kept": n, "usdt_kept": round(s, 1), "pf_kept": np.nan, "n_new": 0, "usdt_new": 0.0})
        for node in nodes:
            ml = load_years(zips, args.points.format(pair=pair, node=node))
            if all(ml[y].empty for y in IS_YEARS):
                continue
            groups: dict[str, list[pd.DataFrame]] = {k: [] for k in ("kept", "veto", "slot", "new")}
            keep_true: dict[int, float] = {}
            new_inside: list[bool] = []
            for y in IS_YEARS:
                g = split_groups(ctrl[y], ml[y])
                for k in groups:
                    groups[k].append(g[k])
                keep_true[y] = len(g["kept"]) / len(ctrl[y]) if len(ctrl[y]) else 1.0
                if len(g["new"]) and not ctrl[y].empty:
                    new_inside += [inside_open(t0, ctrl[y]) for t0 in g["new"].open]
                n_m, s_m, _, _ = stat(ml[y])
                n_k, s_k, _, _ = stat(g["kept"])
                n_w, s_w, _, _ = stat(g["new"])
                yrows.append({"pair": pair.upper(), "node": node, "year": y, "n": n_m, "usdt": round(s_m, 1),
                              "pf": round(pf(ml[y].profit_abs.to_numpy(float)), 2) if n_m else np.nan,
                              "n_kept": n_k, "usdt_kept": round(s_k, 1),
                              "pf_kept": round(pf(g["kept"].profit_abs.to_numpy(float)), 2) if n_k else np.nan,
                              "n_new": n_w, "usdt_new": round(s_w, 1)})
            G = {k: pd.concat(v) for k, v in groups.items()}
            n_c = sum(len(ctrl[y]) for y in IS_YEARS)
            s_c = sum(float(ctrl[y].profit_abs.sum()) for y in IS_YEARS if not ctrl[y].empty)
            st = {k: stat(G[k]) for k in G}
            sums = placebo(ctrl, keep_true, rng)
            s_kept = st["kept"][1]
            rows.append({
                "pair": pair.upper(), "node": node,
                "n_ctrl": n_c, "usdt_ctrl": round(s_c), "avg_ctrl": round(s_c / n_c, 2) if n_c else np.nan,
                "n_kept": st["kept"][0], "usdt_kept": round(s_kept), "avg_kept": round(st["kept"][2], 2),
                "sl_kept": round(st["kept"][3], 2),
                "n_veto": st["veto"][0], "usdt_veto": round(st["veto"][1]), "avg_veto": round(st["veto"][2], 2),
                "sl_veto": round(st["veto"][3], 2),
                "n_slot": st["slot"][0], "usdt_slot": round(st["slot"][1]),
                "n_new": st["new"][0], "usdt_new": round(st["new"][1]), "avg_new": round(st["new"][2], 2),
                "sl_new": round(st["new"][3], 2),
                "new_inside_ctrl": round(float(np.mean(new_inside)), 2) if new_inside else np.nan,
                "keep_true": round(st["kept"][0] / n_c, 2) if n_c else np.nan,
                "exp_kept": round(s_c * st["kept"][0] / n_c) if n_c else np.nan,
                "plcK_p50": round(float(np.median(sums))), "plcK_p95": round(float(np.quantile(sums, 0.95))),
                "p_kept": round(float((sums >= s_kept).mean()), 3),
                "usdt_ml": round(s_kept + st["new"][1]),
            })
    r = pd.DataFrame(rows)
    if r.empty:
        print("нет готовых ML-точек")
        return
    r["kept_beats_p95"] = r.usdt_kept > r.plcK_p95
    r.to_csv(out / f"{args.name}_decomp.csv", index=False)
    yr = pd.DataFrame(yrows)
    yr.to_csv(out / f"{args.name}_years.csv", index=False)

    pd.set_option("display.width", 250)
    cols = ["pair", "node", "n_ctrl", "usdt_ctrl", "avg_ctrl", "n_kept", "usdt_kept", "avg_kept", "sl_kept",
            "n_veto", "usdt_veto", "avg_veto", "sl_veto", "n_slot", "usdt_slot",
            "n_new", "usdt_new", "avg_new", "sl_new", "new_inside_ctrl",
            "keep_true", "exp_kept", "plcK_p95", "p_kept", "kept_beats_p95"]
    print("=== Разложение: контроль = kept+veto+slot; точка = kept+new; плацебо ранжирования по доле kept ===")
    print(r[cols].to_string(index=False))
    print(f"\nkept выше p95 плацебо ранжирования: {int(r.kept_beats_p95.sum())} из {len(r)}; "
          f"ниже p50: {int((r.p_kept > 0.5).sum())} из {len(r)}")
    print(f"новые сделки: медиана доли входов внутри открытой сделки контроля {r.new_inside_ctrl.median():.2f}; "
          f"медиана среднего профита new {r.avg_new.median():.2f} против ctrl {r.avg_ctrl.median():.2f}")
    print("\n=== По годам: N / Σ / PF (контроль и точки), для kept — N / Σ / PF ===")
    for pair in pairs:
        sub = yr[yr.pair == pair.upper()]
        if sub.empty:
            continue
        print(f"-- {pair.upper()}")
        for y in IS_YEARS:
            parts = []
            for node in ("ctrl",) + nodes:
                q = sub[(sub.node == node) & (sub.year == y)]
                if q.empty:
                    continue
                q = q.iloc[0]
                cell = f"{node} {int(q.n)}/{q.usdt:.0f}/{q.pf:.2f}"
                if node != "ctrl":
                    cell += f" [kept {int(q.n_kept)}/{q.usdt_kept:.0f}/{q.pf_kept:.2f} new {int(q.n_new)}/{q.usdt_new:.0f}]"
                parts.append(cell)
            print(f"  {y} | " + " | ".join(parts))
    print(f"\nCSV: {out}/{args.name}_decomp.csv, {out}/{args.name}_years.csv")


if __name__ == "__main__":
    main()
