# Target Lab Report: POL_sma50_16h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.706 | 1.5/2.5 | |
| default | Win Rate | 90.60% | 0.50/0.55 | |
| default | IC | 0.4036 | 0.02/0.04 | |
| default | Stability σ | 4.915 | 1.5/1.0 | |
| default | Tradability | 53.17% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.706 vs 1.5/2.5 → ✅
- Win Rate: 0.906 vs 0.5/0.55 → ✅
- IC: 0.404 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.915 vs 1.5/1.0 → ❌
- Tradability: 0.532 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json