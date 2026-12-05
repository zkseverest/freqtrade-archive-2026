# Target Lab Report: AAVE_sma100_8h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.859 | 1.5/2.5 | |
| default | Win Rate | 68.52% | 0.50/0.55 | |
| default | IC | 0.7925 | 0.02/0.04 | |
| default | Stability σ | 28.159 | 1.5/1.0 | |
| default | Tradability | 109.34% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.859 vs 1.5/2.5 → ✅
- Win Rate: 0.685 vs 0.5/0.55 → ✅
- IC: 0.792 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 28.159 vs 1.5/1.0 → ❌
- Tradability: 1.093 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json