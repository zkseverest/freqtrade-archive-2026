# Target Lab Report: ADA_sma20_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.031 | 1.5/2.5 | |
| default | Win Rate | 93.17% | 0.50/0.55 | |
| default | IC | 0.2804 | 0.02/0.04 | |
| default | Stability σ | 55.089 | 1.5/1.0 | |
| default | Tradability | 49.54% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.031 vs 1.5/2.5 → ✅
- Win Rate: 0.932 vs 0.5/0.55 → ✅
- IC: 0.280 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 55.089 vs 1.5/1.0 → ❌
- Tradability: 0.495 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json