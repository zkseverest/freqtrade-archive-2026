# Target Lab Report: AVAX_ema100_8h_a30

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.139 | 1.5/2.5 | |
| default | Win Rate | 65.61% | 0.50/0.55 | |
| default | IC | 0.8544 | 0.02/0.04 | |
| default | Stability σ | 14.660 | 1.5/1.0 | |
| default | Tradability | 59.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.139 vs 1.5/2.5 → ✅
- Win Rate: 0.656 vs 0.5/0.55 → ✅
- IC: 0.854 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.660 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json