"""
Grid 1h, часть 7, цикл 3, X1 (бриф §2.5, §2.7 п. 5): метки «MAE за 17 ч» на ВСЕХ барах из кэша части 1 (y_mae_17 — лонг, y_maes_17 — шорт; `grid_labels.head_label`) в формате
меток всех баров (`out/e_lab/<id>/<пара>.feather`: date, y_mae17_l, y_mae17_s; `_meta.json` purge_bars 17 + 1) — для отбора признаков на всех барах `ge_select --any-id … --pool3`;
после отбора — наборы A<N> для `ge_pool mdump` под имена голов кэша (`out/e_2/sets_mk17.json`: <набор>x → mae_17 / maes_17).
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_lab_mk17.py labels
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_lab_mk17.py sets
"""
from __future__ import annotations

import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402

ID = "mae17_any"


def labels() -> None:
    """Кэш ml_ws на ВПС2 урезан в цикле 2 (ge_cache_trim: без колонок y_*) — метки пересчитываются той же функцией, что строила кэш (`gh_fl_select.build_pair` →
    `grid_labels_h.head_label` → для mae_H / maes_H — `mr_labels.mae_fwd` / `maes_fwd`; grid_labels_h на ВПС2 нет, mr_labels = локальный, md5 6d1a7083), на сетке дат кэша."""
    sys.path.insert(0, "/home/dev/trade/analytics")
    from analytics.signals import mr_labels as mrl
    from target_lab.core.data import load_feather
    od = os.path.join(gp.BASE, "out", "e_lab", ID)
    os.makedirs(od, exist_ok=True)
    pairs = sorted(x[:-8] for x in os.listdir(os.path.join(gp.BASE, "out", "e_lab", "f1a")) if x.endswith(".feather"))
    for p in pairs:
        cd = pd.DatetimeIndex(pd.to_datetime(pd.read_feather(os.path.join(gp.CACHE, f"{p}.feather"), columns=["date"])["date"], utc=True))
        df = load_feather("/home/dev/trade/user-data-ai", "binance", f"{p}/USDT:USDT", "1h", "futures")
        yl = mrl.mae_fwd(df, 17).reindex(cd).to_numpy(dtype="float32")
        ys = mrl.maes_fwd(df, 17).reindex(cd).to_numpy(dtype="float32")
        out = pd.DataFrame({"date": cd, "y_mae17_l": yl, "y_mae17_s": ys})
        out.to_feather(os.path.join(od, f"{p}.feather"), compression="zstd")
    json.dump({"id": ID, "purge_bars": {"mae17_l": 18, "mae17_s": 18}, "source": "cache_1h y_mae_17 / y_maes_17", "pairs": len(pairs)},
              open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(f"LABELS_OK {len(pairs)} пар → {od}")


def sets() -> None:
    s = json.load(open(os.path.join(gp.BASE, "out", "e_2", "sets_f1a.json")))
    out = {f"{k}x": {"mae_17": list(s[k]["mae17_l"]), "maes_17": list(s[k]["mae17_s"])} for k in ("A10", "A15") if "mae17_l" in s.get(k, {})}
    json.dump(out, open(os.path.join(gp.BASE, "out", "e_2", "sets_mk17.json"), "w"), ensure_ascii=False, indent=1)
    print("SETS_OK", {k: {h: len(v) for h, v in d.items()} for k, d in out.items()})
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    {"labels": labels, "sets": sets}[sys.argv[1]]()
