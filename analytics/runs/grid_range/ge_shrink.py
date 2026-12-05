"""
Grid 1h, часть 7 (ВПС2, диск): сжатие дампов прогнозов части 7 `pred_h/e_*/<пара>.feather` — убрать колонки правил кэша части 1 (`ref_*`, кроме правил-контролей части 7 `ref_r*`;
гейты части 7 их не используют) и записать со сжатием zstd. Прогнозы (&-*), do_predict, date и ref_r* — без изменений (значения бит-в-бит; ключ файла событий порога — имя каталога —
не меняется). Проверка: после записи прогнозы и do_predict читаются и совпадают с исходными.
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_shrink.py --prefix e_
"""
from __future__ import annotations

import argparse
import glob
import os

import numpy as np
import pandas as pd

PRED = "/home/dev/trade/analytics/runs/grid_range/pred_h"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", default="e_")
    a = ap.parse_args()
    for d in sorted(glob.glob(os.path.join(PRED, a.prefix + "*"))):
        n = 0
        for path in sorted(glob.glob(os.path.join(d, "*.feather"))):
            df = pd.read_feather(path)
            drop = [c for c in df.columns if c.startswith("ref_") and not c.startswith("ref_r")]
            if not drop:
                continue
            keep = df.drop(columns=drop)
            tmp = path + ".tmp"
            keep.to_feather(tmp, compression="zstd")
            chk = pd.read_feather(tmp)
            for c in keep.columns:
                if c == "date":
                    continue
                if not np.array_equal(chk[c].to_numpy(), keep[c].to_numpy(), equal_nan=True):
                    raise RuntimeError(f"{path}: {c} не совпал после записи")
            os.replace(tmp, path)
            n += 1
        print(f"{os.path.basename(d)}: файлов пересохранено {n}", flush=True)
    print("SHRINK_OK")


if __name__ == "__main__":
    main()
