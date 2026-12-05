#!/bin/bash
# §24: полный свип SL/TP карты эджа — 4 группы пар параллельно, docker, setsid nohup
BARRIERS="0.75/1,0.75/1.5,0.75/2,0.75/3,0.75/4,0.75/6,1/1,1/1.5,1/2,1/3,1/4,1/6,1.5/1.5,1.5/2,1.5/3,1.5/4,1.5/6,2/2,2/3,2/4,2/6,3/3,3/4,3/6"
G1="1000SHIB,1INCH,AAVE,ADA,ARPA,ATOM,AVAX,BAND"
G2="BCH,BNB,BTC,DASH,DOGE,DOT,EGLD,ENJ"
G3="ETH,FIL,HBAR,IOTA,LINK,LTC,NEAR,OP"
G4="QTUM,SOL,SUSHI,TRX,XLM,XMR,XRP,ZEC"
cd /root/freqtrade-ai
for i in 1 2 3 4; do
  eval P=\$G$i
  docker run --rm -v /root/freqtrade-ai:/freqtrade --entrypoint python3 \
    freqtrade-ai-freqtrade-freqai:latest /freqtrade/analytics/runs/_stk_edge_map.py \
    --data-dir /freqtrade/data/binance/futures --pairs "$P" --tfs 2h,4h \
    --barriers "$BARRIERS" --horizon-days 4,8 \
    --out /freqtrade/runs/edge_sl/g$i > runs/edge_sl_g$i.log 2>&1 &
done
wait
touch runs/edge_sl_done.flag
