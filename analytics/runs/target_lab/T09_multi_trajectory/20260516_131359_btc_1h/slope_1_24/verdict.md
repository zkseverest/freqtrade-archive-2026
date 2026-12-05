# Target Lab Report: multi_trajectory_btc_1h_slope_1_24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 70.810 | 1.5/2.5 | |
| default | Win Rate | 99.42% | 0.50/0.55 | |
| default | IC | -0.0326 | 0.02/0.04 | |
| default | Stability σ | 6.204 | 1.5/1.0 | |
| default | Tradability | 13.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 70.810 vs 1.5/2.5 → ✅
- Win Rate: 0.994 vs 0.5/0.55 → ✅
- IC: 0.033 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 6.204 vs 1.5/1.0 → ❌
- Tradability: 0.137 vs 0.25/0.4 → ❌

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json