# Target Lab Report: multi_trajectory_btc_1h_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 73.009 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0369 | 0.02/0.04 | |
| default | Stability σ | 6.645 | 1.5/1.0 | |
| default | Tradability | 56.63% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 73.009 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.037 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 6.645 vs 1.5/1.0 → ❌
- Tradability: 0.566 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json