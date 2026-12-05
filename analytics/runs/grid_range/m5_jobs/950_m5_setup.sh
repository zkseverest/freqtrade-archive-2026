#!/bin/bash
# m5 it30 (бриф §13): движок m5 (sl_mode off) вместо m4 — md5 до замены 53530a28 (иначе остановка); свечи ETH/BTC и ставки mmr (контейнер с сетью, лёгкий)
set -u
cd /home/dev/research/grid_range
export R=$PWD
A=analytics/runs/grid_range
CUR=$(md5sum strategies_grid/GridRangePredFile.py | cut -c1-8)
[ "$CUR" = "53530a28" ] || { echo "движок не m4: $CUR — остановка"; touch runs/m4_chain.stop; exit 2; }
cp strategies_grid/GridRangePredFile.py strategies_grid/GridRangePredFile.py.m4
cp strategies_grid/GridRangePredFile.py.m5 strategies_grid/GridRangePredFile.py
md5sum strategies_grid/GridRangePredFile.py
mkdir -p data_ethbtc/binance/futures out/m5 && chmod -R a+rwX data_ethbtc out/m5
cp $A/out/m5_n_spec.json out/m5/n_spec.json 2>/dev/null; ls -la out/m5/
docker run --rm --cpus=1 --memory=1000m -v $R/analytics:/home/dev/trade/analytics -v $R/data_ethbtc:/data -v $R/out:/out -e PYTHONPATH=/home/dev/trade \
  --entrypoint python user-data-ai-freqtrade-freqai:latest /home/dev/trade/analytics/runs/grid_range/fetch_klines.py --out-dir /data/binance/futures \
  --mmr-out /out/m5/mmr.json 2>&1 | tee runs/m5_fetch.txt
grep -q FETCH_OK runs/m5_fetch.txt || echo "FETCH_FAIL — блок B без данных, разбор"
