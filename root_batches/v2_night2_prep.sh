#!/bin/bash
# Фабрика MACross-2H v2 — подготовка ночи 2 (08.09.2026): E4 EmV + скрин времени + линейки L1–L5 для
# 12 пар расширения (каталог v2_lines_ext), L6 ML для всех 32 пар. Запуск:
#   cd /root/freqtrade-ai && (setsid nohup bash v2_night2_prep.sh > runs/v2_night2_prep.log 2>&1 &)
set -u
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
cd $B
log () { echo "[$(date -u +%F' '%T)] $*"; }
py () {
  docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/runs:/freqtrade/runs \
    -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG "$@" 2>&1 | grep -v Warning
}
for f in _m2h_emv_build.py _m2h_time_screen.py _m2h_v2_lines.py _m2h_v2_ml.py; do
  [ -f analytics/runs/$f ] || { log "нет analytics/runs/$f — стоп"; exit 1; }
done
EXT=LTC,SUSHI,ARPA,BAND,BCH,BTC,DOGE,ETH,FIL,TRX,XMR,XRP
CFGMAP=LTC=v2b_ltc_r2,SUSHI=v2b_sushi_prev,ARPA=v2b_arpa_r1,BAND=v2b_band_r2,BCH=v2b_bch_r1,BTC=v2b_btc_r1,DOGE=v2b_doge_r1,ETH=v2b_eth_r1,FIL=v2b_fil_r2,TRX=v2b_trx_r1,XMR=v2b_xmr_r1,XRP=v2b_xrp_r2
for c in ${CFGMAP//,/ }; do [ -f configs/pairs/m2h/${c#*=}.json ] || { log "нет конфига ${c#*=} — стоп"; exit 1; }; done
cp -n configs/regime2h/_emv2h_build_summary.csv configs/regime2h/_emv2h_build_summary_20pairs.csv

log "E4: детекторы EmV для 12 пар расширения"
mkdir -p user-data-ai/analysis/emv2h configs/regime2h && chmod -R 777 user-data-ai/analysis configs/regime2h
docker run --rm -e TRADE_ROOT=/freqtrade -v $B:/freqtrade --entrypoint python $IMG \
  /freqtrade/analytics/runs/_m2h_emv_build.py --cfg-map "$CFGMAP" 2>&1 | grep -v Warning > runs/v2_emv_build_ext.txt
tail -15 runs/v2_emv_build_ext.txt
n=0; for p in ${EXT//,/ }; do [ -f configs/regime2h/${p}_2h_A_d30_Em_volrank.csv ] && n=$((n+1)); done
log "детекторов EmV у пар расширения: $n/12"

log "скрин времени для 12 пар"
py /freqtrade/analytics/runs/_m2h_time_screen.py --cfg-map "$CFGMAP" \
  --out /freqtrade/analytics/runs/m2h/time_screen_ext > runs/v2_time_screen_ext.txt
sed -n '/СВОДКА/,$p' runs/v2_time_screen_ext.txt

log "линейки L1–L5 для 12 пар (запись конфигов)"
py /freqtrade/analytics/runs/_m2h_v2_lines.py --pairs $EXT --out /freqtrade/analytics/runs/m2h/v2_lines_ext \
  --time-summary /freqtrade/analytics/runs/m2h/time_screen_ext/time_screen_summary.csv --write > runs/v2_lines_ext.txt
tail -16 runs/v2_lines_ext.txt
cp analytics/runs/m2h/v2_lines_ext/run_queue_v2l.tsv run_queue_v2l2.tsv
nj=0; for c in $(cut -f2 run_queue_v2l2.tsv); do [ -f configs/pairs/$c.json ] && nj=$((nj+1)); done
log "очередь v2l2: $(wc -l < run_queue_v2l2.tsv) конфигов, json на месте: $nj"
[ -s run_queue_v2l2.tsv ] || { log "очередь v2l2 пуста — стоп"; exit 1; }

log "L6 ML: конфиги для 20 базовых + 12 расширения"
py /freqtrade/analytics/runs/_m2h_v2_ml.py --pairs all --write > runs/v2_ml_gen.txt
py /freqtrade/analytics/runs/_m2h_v2_ml.py --pairs all --champions /freqtrade/analytics/runs/m2h/v2_lines_ext/v2_champions.csv \
  --out /freqtrade/analytics/runs/m2h/v2_lines_ext --write >> runs/v2_ml_gen.txt
grep -h "ML-конфигов" runs/v2_ml_gen.txt
cat analytics/runs/m2h/v2_lines/run_queue_v2m.tsv analytics/runs/m2h/v2_lines_ext/run_queue_v2m.tsv > run_queue_v2m.tsv
nj=0; for c in $(cut -f2 run_queue_v2m.tsv); do [ -f configs/pairs/$c.json ] && nj=$((nj+1)); done
log "очередь v2m: $(wc -l < run_queue_v2m.tsv) конфигов, json на месте: $nj"
[ -s run_queue_v2m.tsv ] || { log "очередь v2m пуста — стоп"; exit 1; }
log "PREP DONE"
echo PREP_DONE > runs/v2_night2_prep.done
