#!/bin/bash
# Grid 1h, часть 7, e·1 (в) (ВПС2): S3 скрин голов F1а-фин заново — окна прогноза только 2024–2025 (с 2024-01-01), «факт» каденцией 30 д (как бот), пол — 3 перемешивания каденцией 90 д
# (первый запуск e1b: окна с 2023-01, ≈ 4.5 с на модель при загрузке ВПС2 ≈ 7.7 — снят через 53 мин). Ждёт e3a.done. Копия на ВПС2 — runs/grid_1h4h_p7/e1c.sh; флаг e1c.done.
set -u
cd /root/freqtrade-ai || exit 1
D=runs/grid_1h4h_p7
log() { echo "[$(date -u +%F\ %T)] $*"; }
until [ -f $D/e3a.done ]; do sleep 20; done
[ -f $D/STOP ] && { log "STOP"; exit 0; }
H="st_p50 st_p80 st_hb tts mae150_p50 mae150_p80 mae150_x mae200_p50 mae200_p80 mae200_x mae250_p50 mae250_p80 mae250_x ax350 contx cont_p50 cont_p80 extw12 rg"
log "e1c: скрин f1a"
CPUS=4 MEM=2500m FL_N_JOBS=4 bash $D/run_py.sh analytics/runs/grid_range/ge_pool.py screen --car f1a --heads $H --set pool --start 2024-01-01 --end 2026-01-01 \
  --shuffles 3 --shuffle-cadence 90 --threads 4 --out analytics/runs/grid_range/out/e_1/screen_f1a.csv > $D/e_1scr_f1a.log 2>&1
log "e1c: скрин f1a rc=$?"
touch $D/e1c.done
