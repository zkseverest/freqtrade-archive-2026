# Target Lab Report: btc_1h_N24_TP2_SL1

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 40.228 | 1.5/2.5 | |
| default | Win Rate | 76.93% | 0.50/0.55 | |
| default | IC | 0.0559 | 0.02/0.04 | |
| default | Stability σ | 3.290 | 1.5/1.0 | |
| default | Tradability | 2185.14% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 40.228 vs 1.5/2.5 → ✅
- Win Rate: 0.769 vs 0.5/0.55 → ✅
- IC: 0.056 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.290 vs 1.5/1.0 → ❌
- Tradability: 21.851 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json