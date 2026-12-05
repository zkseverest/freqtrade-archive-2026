#!/bin/bash
# m5 it34 (бриф §13.4): ETH/BTC — носители без ML на споте (2022–2026) и перпе (2024–2026) + те же носители на 36 парах для места ETH/BTC
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
docker run --rm --cpus=1 --memory=1000m --network none -v $R/analytics:/home/dev/trade/analytics -v $R/data_ethbtc:/data -e PYTHONPATH=/home/dev/trade \
  --entrypoint python user-data-ai-freqtrade-freqai:latest /home/dev/trade/analytics/runs/grid_range/fetch_klines.py --out-dir /data/binance/futures --clean-only
python3 $A/gl_m5_nodes.py b --out out/m5/m5_B_nodes.json
DATA=$R/data_ethbtc CPUS=1 MEM=1300m bash runs/run_stand_m5.sh --tag m5_B_spot --years 2022-2026 --pairs ETHBTCSPOT --nodes $A/out/m5/m5_B_nodes.json > runs/m5_B_spot.log 2>&1
DATA=$R/data_ethbtc CPUS=1 MEM=1300m bash runs/run_stand_m5.sh --tag m5_B_perp --years 2024-2026 --pairs ETHBTCPERP --nodes $A/out/m5/m5_B_nodes.json > runs/m5_B_perp.log 2>&1
CPUS=1 MEM=1300m bash runs/run_stand_m5.sh --tag m5_B_36 --years 2022-2026 --nodes $A/out/m5/m5_B_nodes.json > runs/m5_B_36.log 2>&1
for T in m5_B_spot m5_B_perp m5_B_36; do grep -E "Traceback|Error|готово|⛔" runs/$T.log | tail -2; done
CPUS=1 MEM=1500m bash runs/run_py_m3.sh $A/gl_m5_b_table.py | tail -40
