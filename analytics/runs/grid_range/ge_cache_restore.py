"""
Grid 1h, часть 7, цикл 2 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6, «кэш ml_ws 1h удалён — восстановить только нужное из S3, оценив объём»): потоковое
восстановление 1h-части кэша признаков части 1 из архива S3 без промежуточной распаковки на диск — tar читается из stdin (`rclone cat … | zstd -dc`), члены с префиксом
--prefix пишутся под --root; файлы пар cache_1h/<пара>.feather пересохраняются компактно: колонки float64 → float32 (модель XGBoost бота всё равно учится на float32;
даты, маски и строки — без изменений), сжатие zstd. Все колонки сохраняются. Отчёт: файлов, МБ в архиве / на диске, колонок, NaN до / после приведения (контроль: равны).
    rclone cat <s3>/ml_ws_part1_2026-10-26.tar.zst | zstd -dc -q | docker run -i … python analytics/runs/grid_range/ge_cache_restore.py \
        --prefix ml_ws/analytics/runs/grid_range/out/ml_h/1h/ --root /home/dev/trade/runs/grid_1h4h
"""
from __future__ import annotations

import argparse
import io
import os
import sys
import tarfile

import numpy as np
import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    n_files = n_cache = 0
    mb_in = mb_out = 0.0
    bad = 0
    with tarfile.open(fileobj=sys.stdin.buffer, mode="r|") as tf:
        for m in tf:
            if not m.isfile() or not m.name.startswith(a.prefix):
                continue
            dst = os.path.join(a.root, m.name)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            data = tf.extractfile(m).read()
            mb_in += len(data) / 1e6
            n_files += 1
            if "/cache_1h/" in m.name and m.name.endswith(".feather"):
                df = pd.read_feather(io.BytesIO(data))
                nan0 = int(df.select_dtypes("number").isna().sum().sum())
                f64 = [c for c in df.columns if df[c].dtype == np.float64]
                df[f64] = df[f64].astype(np.float32)
                nan1 = int(df.select_dtypes("number").isna().sum().sum())
                bad += int(nan0 != nan1)
                df.to_feather(dst, compression="zstd")
                n_cache += 1
                print(f"  {os.path.basename(dst)}: {len(df)} строк × {df.shape[1]} колонок (float64 → float32: {len(f64)}), "
                      f"{len(data) / 1e6:.1f} → {os.path.getsize(dst) / 1e6:.1f} МБ, NaN {nan0} / {nan1}", flush=True)
            else:
                with open(dst, "wb") as f:
                    f.write(data)
            mb_out += os.path.getsize(dst) / 1e6
    print(f"RESTORE {'OK' if bad == 0 and n_cache > 0 else 'CHECK'}: файлов {n_files} (пар cache_1h {n_cache}), {mb_in:.0f} МБ в архиве → {mb_out:.0f} МБ на диске; "
          f"расхождений NaN {bad}")


if __name__ == "__main__":
    main()
