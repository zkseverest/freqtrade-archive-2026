#!/bin/bash
# Бриф MACross2h_Pairs_Tier2 (08.10.2026), Итерация 0 — стенд и калибровка каденции перед эшелоном 2.
#  1. ML-шаблон эшелона 2 `configs/pairs/m2h/t2_ml_template.json` = копия `r2_z9_cmp_sl14_n_q50.json`
#     с `freqai.backtest_period_days 30` и `live_retrain_hours 720` (решение пользователя 08.10);
#  2. регрессия основного движка при каденции 7: `pp1_iota_w20_100_s3t4_h48` (база) + `pp4b_iota_A_c1` (ML) за 2024,
#     WARMUP 6, DETAIL 1h, SUFFIX _t2reg → посделочно против zip эшелона 1 (`_m2h_zip_equal.py`, код 0 = идентичны);
#     расхождение → «СТОП: регрессия ≠» (эскалация, бриф §5);
#  3. калибровка каденции Т0: 6 ML-конфигов эшелона 1 → копии `t2c_<имя>` с каденцией 30, 2022–2026 (30 прогонов),
#     время батча → скорость ML-прогонов/ч; приёмка: «Starting training» на прогон-год ≈ 18–19 (при 7 дн — 79).
# Флаг runs/t2i0.done, лог runs/t2i0.log. Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_it0.sh > runs/t2i0.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
LOG=runs/t2i0.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
REP="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG"
CAL="pp4b_iota_A_c1 pp4b_hbar_B_c2 pp3c_pp3b_near_ch_D_r24c25_m12c50_dq67 pp4a_band_B_be24p1 pp3_iota_sl24_c30 pp3b_hbar_ch_D_r36c50_m12c25"

log "=== t2i0: старт (Итерация 0 эшелона 2) ==="
log "диск: свободно $(df -h /root | tail -1 | awk '{print $4}'); md5 движка $(md5sum strategies_macross2h/MACrossFreqAI_2h.py | cut -c1-8), базы $(md5sum strategies_macross2h/MACrossBaseline_2h.py | cut -c1-8), модели $(md5sum freqai_models_macross2h/XGBoostMultiMACross.py | cut -c1-8), оркестратора $(md5sum orchestrator_m2h.sh | cut -c1-8)"

# 1–3 (конфиги): шаблон и копии с каденцией 30; identifier = имя конфига
python3 - "$CAL" <<'PY' 2>&1 | tee -a "$LOG"
import json, sys
from pathlib import Path
d = Path("configs/pairs/m2h")
def cad30(src: Path, name: str) -> None:
    c = json.loads(src.read_text())
    c["freqai"]["backtest_period_days"] = 30
    c["freqai"]["live_retrain_hours"] = 720
    c["freqai"]["identifier"] = name
    (d / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
    print(f"конфиг {name}: backtest_period_days 30, live_retrain_hours 720 (из {src.name})")
cad30(d / "r2_z9_cmp_sl14_n_q50.json", "t2_ml_template")
for nm in sys.argv[1].split():
    cad30(d / f"{nm}.json", f"t2c_{nm}")
PY
chmod a+rw configs/pairs/m2h/t2*.json

# 2. регрессия при каденции 7
printf 'T2R\tm2h/pp1_iota_w20_100_s3t4_h48\t-\tbase\nT2R\tm2h/pp4b_iota_A_c1\t-\tXGBoostMultiMACross\n' > run_queue_t2r.tsv
log "регрессия: 2 эталона × 2024, WARMUP 6, DETAIL 1h, SUFFIX _t2reg"
WARMUP=6 DETAIL=1h WORKERS=2 YEARS="2024" SUFFIX=_t2reg bash orchestrator_m2h.sh t2r run_queue_t2r.tsv > runs/t2r_batch.nohup 2>&1
log "регрессия: $(tail -1 runs/t2r/_progress.log); без прогрева: $(grep -c 'ПРОГРЕВ НЕ ПРИМЕНЁН' runs/t2r/_progress.log); нет zip: $(grep -c 'нет zip' runs/t2r/_progress.log)"
bad=0
for c in pp1_iota_w20_100_s3t4_h48 pp4b_iota_A_c1; do
  out=$($REP /freqtrade/analytics/runs/_m2h_zip_equal.py /freqtrade/backtest_results/m2h/m2h/${c}_2024.zip /freqtrade/backtest_results/m2h/m2h/${c}_2024_t2reg.zip 2>&1)
  rc=$?
  log "zip $c 2024 эталон↔регрессия: rc=$rc | $(echo "$out" | tail -2 | tr '\n' ' ' | cut -c1-220)"
  [ $rc -eq 0 ] || bad=1
done
log "обучений в логе ML-регрессии (ожидание 79): $(grep -c 'Starting training' runs/t2r/m2h/pp4b_iota_A_c1_2024_t2reg.txt)"
if [ "$bad" != "0" ]; then log "СТОП: регрессия ≠ (эскалация, бриф §5)"; touch runs/t2i0.done; exit 1; fi
log "РЕГРЕССИЯ: 2 / 2 ИДЕНТИЧНЫ"

# 3. калибровка каденции 30
: > run_queue_t2c.tsv
for c in $CAL; do printf 'T2C\tm2h/t2c_%s\t-\tXGBoostMultiMACross\n' "$c" >> run_queue_t2c.tsv; done
NQ=$(wc -l < run_queue_t2c.tsv)
T0=$(date +%s)
log "калибровка: $NQ конфигов × 2022–2026, WARMUP 6, DETAIL 1h, 5 воркеров"
WARMUP=6 DETAIL=1h WORKERS=5 YEARS="2022 2023 2024 2025 2026" bash orchestrator_m2h.sh t2c run_queue_t2c.tsv > runs/t2c_batch.nohup 2>&1
T1=$(date +%s)
for pass in 1 2 3; do
  done_n=$(grep -l "Profit factor" runs/t2c/m2h/*.txt 2>/dev/null | wc -l)
  [ "$done_n" -ge $(( NQ * 5 )) ] && break
  log "t2c: добор $pass (готово $done_n из $(( NQ * 5 )))"
  WARMUP=6 DETAIL=1h WORKERS=5 YEARS="2022 2023 2024 2025 2026" bash orchestrator_m2h.sh t2c run_queue_t2c.tsv > runs/t2c_resume$pass.nohup 2>&1
done
ok=$(grep -l 'Profit factor' runs/t2c/m2h/*.txt | wc -l)
log "t2c: $ok из $(( NQ * 5 )) с PF; основной проход $(( (T1 - T0) / 60 )) мин → скорость ≈ $(( ok * 3600 / (T1 - T0 + 1) )) ML-прогонов/ч при 5 воркерах"
log "t2c: без trade_from: $(grep -L 'trade_from=' runs/t2c/m2h/*.txt | wc -l); без zip: $(for f in runs/t2c/m2h/*.txt; do b=$(basename $f .txt); [ -f backtest_results/m2h/m2h/$b.zip ] || echo x; done | wc -l); Traceback: $(grep -l Traceback runs/t2c/m2h/*.txt 2>/dev/null | wc -l)"
log "t2c: обучений на прогон-год (Starting training):"
for f in runs/t2c/m2h/*.txt; do printf '  %s %s\n' "$(basename $f .txt)" "$(grep -c 'Starting training' $f)"; done | tee -a "$LOG"
python3 analytics/runs/_m2h_t2_t0.py $CAL > runs/t2c_t0.txt 2>&1
log "Т0 → runs/t2c_t0.txt ($(wc -l < runs/t2c_t0.txt) строк)"
log "=== t2i0: завершено ==="
touch runs/t2i0.done
