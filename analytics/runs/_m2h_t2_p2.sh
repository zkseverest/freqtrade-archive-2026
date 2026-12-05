#!/bin/bash
# Бриф MACross2h_Pairs_Tier2 (08.10.2026), ступень A — фаза 2 (метки и наборы) + AUC голов фазы 0 на каркасе «чемпион».
#  1. YAML Feature Lab под метки пары (`_m2h_t2_gen.py --mode fl`: AUC mae6 / mae12 / slf24 / r24 ∪ фаза 2 mae p50 / p80, slf p80,
#     r24 / r36 / r max_bars, tp24, mfe12) → лаборатория (3 параллельно, готовые пропускаются);
#  2. паритет меток движок ↔ Target Lab (#47) на каркасе «чемпион» для всех горизонтов пары: ≥ 14 меток «= бит-в-бит» на горизонт;
#  3. ML-конфиги AUC `t2a_<пара>_{m6s24,m12r24}` (gate none, каденция 30) + паритет признаков (#43) по `t2a_<пара>_m12r24` — «ИТОГ: OK»;
#     ≠ → «СТОП: паритет» (эскалация, бриф §5), ML не запускается;
#  4. по конфигу AUC — ОДИН непрерывный walk-forward 2021-07-01 … 2026-09-01 (входы с 2022-01-01), 5 параллельно → `_m2h_pairs_head_auc.py`
#     → analytics/runs/m2h/t2/p0/auc.csv (+ число обучений в логе) → модели удаляются после AUC.
# Флаг runs/t2p2.done, лог runs/t2p2.log. Запуск: cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_p2.sh > runs/t2p2.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
B=/root/freqtrade-ai
IMG=freqtrade-ai-freqtrade-freqai:latest
LOG=runs/t2p2.log
log() { echo "[$(date -u +%d.%m\ %H:%M:%S)] $*" | tee -a "$LOG"; }
mkdir -p analytics/runs/m2h/t2/p0 analytics/runs/m2h/t2/fl analytics/runs/m2h/t2/parity runs/t2p2 runs/t2par
chmod -R a+rwX analytics/runs/m2h/t2 analytics/feature_lab/configs analytics/runs/feature_lab configs/pairs/m2h runs/t2p2 2>/dev/null
mkdir -p $B/models && chmod -R 777 $B/models
GEN="docker run --rm -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs -v $B/backtest_results:/freqtrade/backtest_results --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_t2_gen.py"
LAB="docker run --rm --cpus=2 -v $B/analytics:/home/dev/trade/analytics -v $B/data:/home/dev/trade/user-data-ai/data -v $B/configs:/home/dev/trade/user-data-ai/configs -e PYTHONPATH=/home/dev/trade/analytics:/home/dev/trade:/home/dev/trade/analytics/runs -w /home/dev/trade/analytics"
LPAR="docker run --rm --cpus=1 -v $B:/w -e PYTHONPATH=/w/analytics:/w --entrypoint python $IMG /w/analytics/target_lab/check_label_parity.py"
FPAR="docker run --rm --cpus=1 -v $B/analytics:/freqtrade/analytics -v $B/strategies_macross2h:/freqtrade/user_data/strategies_macross2h -v $B/data:/freqtrade/data -v $B/configs:/freqtrade/configs -e PYTHONPATH=/freqtrade/analytics --entrypoint python $IMG /freqtrade/analytics/feature_lab/check_lab_engine_parity.py"
AUC="docker run --rm --cpus=1 -v $B/analytics:/freqtrade/analytics -v $B/strategies_macross2h:/freqtrade/user_data/strategies_macross2h -v $B/data:/freqtrade/data -v $B/models:/freqtrade/models -v $B/configs:/freqtrade/configs -e PYTHONPATH=/freqtrade/analytics --entrypoint python $IMG /freqtrade/analytics/runs/_m2h_pairs_head_auc.py"

log "=== t2p2: старт (фаза 2 — наборы; паритет; AUC голов на каркасе «чемпион») ==="
log "диск: свободно $(df -BG /root | tail -1 | awk '{print $4}')"
# 1. лаборатория
$GEN --mode fl --list fl_t2 --write 2>&1 | grep -v Warning | tee -a "$LOG"
fl_one () {
  local yaml="$1" cross="$2" nm; nm=$(basename "$yaml" .yaml)
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 && return
  $LAB -e MA_CROSS_PRIMARY="$cross" --entrypoint bash $IMG -c "pip install --user -q seaborn >/dev/null 2>&1; python -m feature_lab.cli run --config $yaml" \
    > "runs/t2p2/fl_${nm}.log" 2>&1 || log "FL $nm ОШИБКА"
  ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 || log "FL $nm: НЕТ набора"
}
while IFS=$'\t' read -r pair yaml cross; do
  [ -z "$pair" ] && continue
  while [ "$(jobs -rp | wc -l)" -ge ${FLPAR:-3} ]; do sleep 5; done
  fl_one "$yaml" "$cross" &
done < analytics/runs/m2h/t2/fl/fl_t2.tsv
wait
nset=$(while IFS=$'\t' read -r pair yaml cross; do nm=$(basename "$yaml" .yaml); ls analytics/runs/feature_lab/*_${nm}/selected_features.yaml >/dev/null 2>&1 && echo x; done < analytics/runs/m2h/t2/fl/fl_t2.tsv | wc -l)
log "FL: наборов готово $nset из $(wc -l < analytics/runs/m2h/t2/fl/fl_t2.tsv)"
# FL_ONLY=1 — только лаборатории (параллельно с базовыми фазами 1b / 1c, бриф §11.3): флаг runs/t2p2fl.done
if [ "${FL_ONLY:-0}" = "1" ]; then log "=== t2p2: FL_ONLY — лаборатории завершены ==="; touch runs/t2p2fl.done; exit 0; fi

# 2. паритет меток: горизонты пары = метки её наборов (числа после кода) ∪ 6 / 12 / 24 / 36
python3 - > analytics/runs/m2h/t2/parity/parity.tsv <<'PY'
import json, re
fr = json.load(open("analytics/runs/m2h/t2/frames.json"))
rows = {}
for line in open("analytics/runs/m2h/t2/fl/fl_t2.tsv"):
    if not line.strip():
        continue
    p, yaml, cross = line.rstrip("\n").split("\t")
    h = int(re.search(r"_[a-z]+(\d+)\.yaml$", yaml).group(1))
    rows.setdefault(p, {6, 12, 24, 36}).add(h)
for p, hs in rows.items():
    f = fr[p]["ch"]
    print(f"{p}\t{f['short']}/{f['long']}/{f['kind']}\t{f['sl']:g}\t{f['tp']:g}\t{f['mb']}\t{' '.join(str(x) for x in sorted(hs))}")
PY
bad=0
: > analytics/runs/m2h/t2/parity/parity_fail.tsv
while IFS=$'\t' read -r pair cross sl tp mb hs; do
  [ -z "$pair" ] && continue
  for lb in $hs; do
    k=$(grep "= бит-в-бит" runs/t2par/${pair}_lp_h$lb.txt 2>/dev/null | awk '{print $1}' | sort -u | wc -l)
    [ "$k" -ge 14 ] && continue                                   # уже проверено (PARITY_ONLY раньше)
    $LPAR --family macross2h --pair $pair/USDT:USDT --tf 2h --cross $cross --sl $sl --tp $tp --max-bars $mb --label-bars $lb \
      > runs/t2par/${pair}_lp_h$lb.txt 2>&1
    k=$(grep "= бит-в-бит" runs/t2par/${pair}_lp_h$lb.txt | awk '{print $1}' | sort -u | wc -l)
    if [ "$k" -lt 14 ]; then
      log "⛔ паритет меток $pair H=$lb: $k/14"
      # метки с горизонтом, нужным ступени A (AUC mae6 / mae12 / slf24 / r24, U2 r24 / r36 / mae12), обязаны быть бит-в-бит — иначе стоп;
      # прочие горизонты (наборы фазы 2) исключаются из ML до решения пользователя (прецедент эшелона 1, 02.10 16:40) — список parity_fail.tsv
      case " 6 12 24 36 " in *" $lb "*) bad=1 ;; *) printf '%s\t%s\n' "$pair" "$lb" >> analytics/runs/m2h/t2/parity/parity_fail.tsv ;; esac
    fi
  done
  log "паритет меток $pair ($cross $sl/$tp hb$mb; H $hs): проверено"
done < analytics/runs/m2h/t2/parity/parity.tsv

# 3. конфиги AUC + паритет признаков
$GEN --mode auc --write 2>&1 | grep -v Warning | tee -a "$LOG"
while IFS=$'\t' read -r pair cross sl tp mb hs; do
  [ -z "$pair" ] && continue
  pl=$(echo $pair | tr 'A-Z' 'a-z')
  grep -q "ИТОГ: OK" runs/t2par/${pair}_fp.txt 2>/dev/null || \
  $FPAR --pair $pair/USDT:USDT --tf 2h --cross $cross --scale 1 --config /freqtrade/configs/pairs/m2h/t2a_${pl}_m12r24.json \
    --out /freqtrade/analytics/runs/m2h/t2/parity > runs/t2par/${pair}_fp.txt 2>&1
  grep -q "ИТОГ: OK" runs/t2par/${pair}_fp.txt || { log "⛔ паритет признаков $pair: $(grep -m1 ИТОГ runs/t2par/${pair}_fp.txt)"; bad=1; }
  log "паритет признаков $pair: $(grep -m1 'ПАРИТЕТ\|паритет лаборатория' runs/t2par/${pair}_fp.txt | cut -c1-160)"
done < analytics/runs/m2h/t2/parity/parity.tsv
[ "$bad" = "0" ] || { log "СТОП: паритет ≠ бит-в-бит — эскалация (бриф §5)"; touch runs/t2p2.done; [ "${PARITY_ONLY:-0}" = "1" ] && touch runs/t2par.done; exit 1; }
log "ПАРИТЕТ: метки и признаки — бит-в-бит у всех пар"
# PARITY_ONLY=1 — только паритет (лёгкий, параллельно с базовой фазой 1c): флаг runs/t2par.done
if [ "${PARITY_ONLY:-0}" = "1" ]; then log "=== t2p2: PARITY_ONLY — паритет завершён ==="; touch runs/t2par.done; exit 0; fi

# 4. AUC: непрерывный walk-forward
run_one () {
  local cfg="$1" out=runs/t2p2/$1.txt rdir=$B/backtest_results/m2h/_tmp_t2p2_$1
  if ! grep -q "Profit factor" "$out" 2>/dev/null; then
    rm -rf "$rdir" "$B/models/$cfg" analytics/runs/m2h/t2/p0/auc_${cfg}.csv; mkdir -p "$rdir"; chmod 777 "$rdir"
    timeout 7200 docker run --rm --dns 1.1.1.1 --dns 8.8.8.8 --cpus=2 --memory=2g -e MACROSS_TRADE_FROM=2022-01-01 \
      -v $B/strategies_macross2h:/freqtrade/user_data/strategies_macross2h \
      -v $B/freqai_models_macross2h:/freqtrade/user_data/freqai_models_macross2h \
      -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
      -v $B/models:/freqtrade/user_data/models -v $rdir:/freqtrade/user_data/backtest_results \
      $IMG backtesting --strategy MACrossFreqAI_2h --strategy-path /freqtrade/user_data/strategies_macross2h \
        --freqaimodel-path /freqtrade/user_data/freqai_models_macross2h --freqaimodel XGBoostMultiMACross \
        --config /freqtrade/user_data/configs/pairs/m2h/${cfg}.json --timerange 20210701-20260901 --cache none > "$out" 2>&1
    rm -rf "$rdir"
  fi
  grep -q "trade_from=2022-01-01" "$out" || log "⚠️ ПРОГРЕВ НЕ ПРИМЕНЁН: $cfg"
  grep -q Traceback "$out" && log "⚠️ Traceback: $cfg"
  if [ ! -s analytics/runs/m2h/t2/p0/auc_${cfg}.csv ]; then
    $AUC --identifier "$cfg" --config /freqtrade/configs/pairs/m2h/${cfg}.json --csv /freqtrade/analytics/runs/m2h/t2/p0/auc_${cfg}.csv \
      --tag ch > runs/t2p2/${cfg}_auc.txt 2>&1 || log "AUC $cfg ОШИБКА"
  fi
  [ -s analytics/runs/m2h/t2/p0/auc_${cfg}.csv ] && rm -rf "$B/models/$cfg"
  log "AUC $cfg: обучений $(grep -c 'Starting training' $out), строк AUC $(($(wc -l < analytics/runs/m2h/t2/p0/auc_${cfg}.csv 2>/dev/null || echo 1) - 1))"
}
T0=$(date +%s)
while read -r cfg; do
  [ -z "$cfg" ] && continue
  while [ "$(jobs -rp | wc -l)" -ge 5 ]; do sleep 5; done
  run_one "$cfg" &
done < analytics/runs/m2h/t2/p0/auc.list
wait
log "AUC: $(wc -l < analytics/runs/m2h/t2/p0/auc.list) прогонов за $(( ($(date +%s) - T0) / 60 )) мин"
f0=$(ls analytics/runs/m2h/t2/p0/auc_t2a_*.csv | head -1)
{ head -1 "$f0"; for f in analytics/runs/m2h/t2/p0/auc_t2a_*.csv; do tail -n +2 "$f"; done; } > analytics/runs/m2h/t2/p0/auc.csv
log "auc.csv: $(($(wc -l < analytics/runs/m2h/t2/p0/auc.csv) - 1)) строк"
log "=== t2p2: завершено ==="
touch runs/t2p2.done
