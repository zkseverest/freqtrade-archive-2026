# Target Lab Report: AAVE_ema100_16h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.979 | 1.5/2.5 | |
| default | Win Rate | 81.41% | 0.50/0.55 | |
| default | IC | 0.6483 | 0.02/0.04 | |
| default | Stability σ | 3.140 | 1.5/1.0 | |
| default | Tradability | 66.02% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.979 vs 1.5/2.5 → ✅
- Win Rate: 0.814 vs 0.5/0.55 → ✅
- IC: 0.648 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.140 vs 1.5/1.0 → ❌
- Tradability: 0.660 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json