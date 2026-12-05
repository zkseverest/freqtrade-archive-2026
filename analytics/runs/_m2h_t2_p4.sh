#!/bin/bash
# Бриф MACross2h_Pairs_Tier2, ступень B, фаза 4 — оси над носителями A / B: сначала основной движок (`t2p4`: S / I / M / X), затем расширенный (`t2p4x`: XC / RF,
# оркестратор orchestrator_m2h_t2x.sh; регрессия 3 / 3 бит-в-бит 08.10 21:05). Флаг runs/t2p4all.done. Запуск (VPS-2):
#   cd /root/freqtrade-ai; setsid nohup bash runs/_m2h_t2_p4.sh AAVE ADA … > runs/t2p4all.nohup 2>&1 < /dev/null &
set -u
cd /root/freqtrade-ai || exit 1
PAIRS="$*"
GEN_ARGS="--pairs $PAIRS" bash runs/_m2h_t2_batch2.sh t2p4 p4 p4
ORCH=orchestrator_m2h_t2x.sh bash runs/_m2h_t2_batch2.sh t2p4x - p4
touch runs/t2p4all.done
