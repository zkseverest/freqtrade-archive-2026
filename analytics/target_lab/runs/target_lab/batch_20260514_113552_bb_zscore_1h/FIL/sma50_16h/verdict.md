# Target Lab Report: FIL_sma50_16h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.970 | 1.5/2.5 | |
| default | Win Rate | 90.64% | 0.50/0.55 | |
| default | IC | 0.3858 | 0.02/0.04 | |
| default | Stability σ | 14.188 | 1.5/1.0 | |
| default | Tradability | 55.05% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.970 vs 1.5/2.5 → ✅
- Win Rate: 0.906 vs 0.5/0.55 → ✅
- IC: 0.386 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.188 vs 1.5/1.0 → ❌
- Tradability: 0.551 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json