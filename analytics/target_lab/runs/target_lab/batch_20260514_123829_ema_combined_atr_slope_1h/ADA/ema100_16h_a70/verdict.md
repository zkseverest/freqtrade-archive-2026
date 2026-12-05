# Target Lab Report: ADA_ema100_16h_a70

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 39.036 | 1.5/2.5 | |
| default | Win Rate | 73.77% | 0.50/0.55 | |
| default | IC | 0.6777 | 0.02/0.04 | |
| default | Stability σ | 9.043 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 39.036 vs 1.5/2.5 → ✅
- Win Rate: 0.738 vs 0.5/0.55 → ✅
- IC: 0.678 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.043 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json