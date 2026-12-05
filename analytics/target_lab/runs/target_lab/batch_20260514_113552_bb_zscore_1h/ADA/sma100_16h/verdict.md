# Target Lab Report: ADA_sma100_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 39.676 | 1.5/2.5 | |
| default | Win Rate | 78.51% | 0.50/0.55 | |
| default | IC | 0.6442 | 0.02/0.04 | |
| default | Stability σ | 8.730 | 1.5/1.0 | |
| default | Tradability | 80.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 39.676 vs 1.5/2.5 → ✅
- Win Rate: 0.785 vs 0.5/0.55 → ✅
- IC: 0.644 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.730 vs 1.5/1.0 → ❌
- Tradability: 0.801 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json