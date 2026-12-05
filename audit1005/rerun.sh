#!/bin/bash
# Повтор bot34/35 с окном от момента запуска live (15.09 12:00 UTC): в первом прогоне bt открыл ETH/SOL S до старта live.
set -u; cd /root/freqtrade-ai/audit1005
source <(sed -n '/^B=/p;/^log()/p;/^run_bot()/,/^}/p' run.sh)
CUST=freqtrade-ai-freqtrade-freqai:latest; STAB=freqtradeorg/freqtrade:stable_freqai; A=/root/freqtrade-ai/audit1005
for n in 34 35; do run_bot $n; done
touch rerun.done
