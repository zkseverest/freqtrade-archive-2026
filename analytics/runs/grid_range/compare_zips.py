"""
Grid-Range: регрессия движка — сравнение двух результатов freqtrade (zip) по сделкам: пара, сторона, открытие, закрытие, причина, P&L,
ордера (сторона, цена, время). Бит-в-бит = 0 расхождений. Запуск в контейнере:

    bash runs/run_py.sh analytics/runs/grid_range/compare_zips.py backtest_results/grid/smoke3.zip backtest_results/grid/smoke4.zip
"""
from __future__ import annotations

import json
import sys
import zipfile

import pandas as pd


def load(path: str) -> pd.DataFrame:
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        main = next(n for n in names if n.endswith(".json") and not n.endswith("_config.json") and not n.endswith(".meta.json"))
        stats = json.loads(zf.read(main))
        s = stats["strategy"][next(iter(stats["strategy"]))]
    tr = pd.DataFrame(s["trades"])
    if tr.empty:
        return tr
    tr["orders_sig"] = tr["orders"].apply(lambda os_: "|".join(f"{o['ft_order_side']}:{o['safe_price']}:{o.get('order_filled_timestamp')}" for o in os_))
    tr["key"] = tr["pair"] + ":" + tr["is_short"].astype(str) + ":" + tr["open_timestamp"].astype(str)
    return tr.set_index("key")[["close_timestamp", "exit_reason", "profit_abs", "orders_sig"]]


def main() -> None:
    a, b = load(sys.argv[1]), load(sys.argv[2])
    if len(sys.argv) > 3 and sys.argv[3] == "--pairs-of-first":        # регрессия части (12 пар) против полного прогона (36 пар)
        pairs = set(k.split(":")[0] for k in a.index)
        b = b[[k.split(":")[0] in pairs for k in b.index]]
    only_a, only_b = a.index.difference(b.index), b.index.difference(a.index)
    common = a.index.intersection(b.index)
    diff = 0
    for k in common:
        ra, rb = a.loc[k], b.loc[k]
        if (ra["close_timestamp"] != rb["close_timestamp"] or ra["exit_reason"] != rb["exit_reason"]
                or abs(float(ra["profit_abs"]) - float(rb["profit_abs"])) > 1e-9 or ra["orders_sig"] != rb["orders_sig"]):
            diff += 1
            if diff <= 5:
                print("Δ", k, ra.to_dict(), rb.to_dict())
    print(f"сделок {len(a)} / {len(b)}; только в первом {len(only_a)}, только во втором {len(only_b)}, расхождений в общих {diff}; "
          f"Σ {a['profit_abs'].sum():.4f} / {b['profit_abs'].sum():.4f}")
    print("БИТ-В-БИТ" if not len(only_a) and not len(only_b) and diff == 0 else "РАСХОЖДЕНИЕ")


if __name__ == "__main__":
    main()
