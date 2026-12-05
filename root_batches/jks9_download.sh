#!/bin/bash
# Серия jks9, шаг 0 (НЕ запускать без решения пользователя): докачка 15m futures
# для 23 пар списка (28 минус BTC ETH SOL XLM XRP, уже покрытые с 2021) с 2021-01-01 по
# 2023-12-01 (--prepend: существующие файлы с 2023-12-01 дополняются назад), затем QC покрытия.
set -u
B=/root/freqtrade-ai
PAIRS="BNB/USDT:USDT ADA/USDT:USDT DOGE/USDT:USDT DOT/USDT:USDT AVAX/USDT:USDT LINK/USDT:USDT LTC/USDT:USDT BCH/USDT:USDT ATOM/USDT:USDT NEAR/USDT:USDT UNI/USDT:USDT AAVE/USDT:USDT FIL/USDT:USDT TRX/USDT:USDT ETC/USDT:USDT ALGO/USDT:USDT SAND/USDT:USDT MANA/USDT:USDT THETA/USDT:USDT XTZ/USDT:USDT VET/USDT:USDT ZEC/USDT:USDT HBAR/USDT:USDT"
LOG=$B/runs/jks9_download.log
echo "[$(date -u +%T)] старт докачки 15m 20210101-20231201 --prepend" >> $LOG
docker run --rm --cpus=2 --memory=2g \
  -v $B/data:/freqtrade/user_data/data \
  -v $B/configs/jks:/freqtrade/user_data/configs/jks \
  freqtrade-ai-freqtrade-freqai:latest download-data \
  --config /freqtrade/user_data/configs/jks/ETH_15m.json \
  --pairs $PAIRS --timeframes 15m --timerange 20210101-20231201 --prepend >> $LOG 2>&1
echo "[$(date -u +%T)] докачка завершена, exit=$?" >> $LOG
# QC покрытия (таблица по парам → runs/jks9_dataqc.txt)
docker run --rm -i --cpus=2 --memory=3g --entrypoint python3 \
  -v $B:/freqtrade/x freqtrade-ai-freqtrade-freqai:latest \
  /freqtrade/x/runs/jks9_dataqc.py > $B/runs/jks9_dataqc.txt 2>&1
echo "[$(date -u +%T)] QC записан в runs/jks9_dataqc.txt" >> $LOG
