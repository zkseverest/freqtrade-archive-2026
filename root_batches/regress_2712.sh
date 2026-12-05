#!/bin/bash
# Регрессия §27.12 (14.09.2026): движки с thr_mask_do_predict / trade_from.
# T1 ML flags off  → = runs/z6 e_sv_q60 2023 (+58/1.37/31)      T2 база flags off → = z1 2023 (−268/0.60/94)
# T3 база WARMUP 6м + trade_from → = T2                          T4 ML gate none (EmV-only) WARMUP 6м + trade_from → = z3 2023 (−65/0.82/48)
set -u
B=/root/freqtrade-ai; IMG=freqtrade-ai-freqtrade-freqai:latest; R=$B/runs/regress_2712
rm -rf $R; mkdir -p $R/m $R/r1 $R/r2 $R/r3 $R/r4; chmod -R 777 $R
run () {  # name strat cfg timerange models_dir extra-env...
  local n=$1 s=$2 c=$3 tr=$4 md=$5; shift 5
  local fm=(); [ "$s" = "MACrossFreqAI_2h" ] && fm=(--freqaimodel-path /freqtrade/user_data/freqai_models_macross2h --freqaimodel XGBoostMultiMACross)
  timeout 3000 docker run --rm --cpus=2 --memory=2g "$@" \
    -v $B/strategies_macross2h:/freqtrade/user_data/strategies_macross2h \
    -v $B/freqai_models_macross2h:/freqtrade/user_data/freqai_models_macross2h \
    -v $B/configs:/freqtrade/user_data/configs -v $B/data:/freqtrade/user_data/data \
    -v $md:/freqtrade/user_data/models -v $R/$n:/freqtrade/user_data/backtest_results \
    $IMG backtesting --strategy $s --strategy-path /freqtrade/user_data/strategies_macross2h "${fm[@]}" \
    --config /freqtrade/user_data/configs/pairs/m2h/$c.json --timeframe-detail 1h --timerange $tr --cache none > $R/$n.txt 2>&1
  echo "[$(date -u +%T)] $n done" >> $R/log
}
run r1 MACrossFreqAI_2h   z6_zec_e_sv_q60   20230101-20240101 $B/models &
run r2 MACrossBaseline_2h z1_zec_e520_s3_h36 20230101-20240101 $B/models &
run r3 MACrossBaseline_2h z1_zec_e520_s3_h36 20220701-20240101 $R/m -e MACROSS_TRADE_FROM=2023-01-01 &
run r4 MACrossFreqAI_2h   z3_zec_emvo4_none  20220701-20240101 $R/m -e MACROSS_TRADE_FROM=2023-01-01 &
wait
for n in r1 r2 r3 r4; do
  echo "== $n: $(grep -E 'Total/Daily Avg Trades|Absolute profit|Profit factor' $R/$n.txt | sed 's/│//g;s/  */ /g' | tr '\n' ';')"
  grep -E "MACross стенд|ERROR|Traceback" $R/$n.txt | head -2
done
echo "== эталоны: r1 = $(grep -E 'Total/Daily Avg Trades|Absolute profit|Profit factor' $B/runs/z6/m2h/z6_zec_e_sv_q60_2023.txt | sed 's/│//g;s/  */ /g' | tr '\n' ';')"
echo "==          r2/r3 = $(grep -E 'Total/Daily Avg Trades|Absolute profit|Profit factor' $B/runs/z1/m2h/z1_zec_e520_s3_h36_2023.txt | sed 's/│//g;s/  */ /g' | tr '\n' ';')"
echo "==          r4 = $(grep -E 'Total/Daily Avg Trades|Absolute profit|Profit factor' $B/runs/z3/m2h/z3_zec_emvo4_none_2023.txt | sed 's/│//g;s/  */ /g' | tr '\n' ';')"
echo REGRESS_DONE
