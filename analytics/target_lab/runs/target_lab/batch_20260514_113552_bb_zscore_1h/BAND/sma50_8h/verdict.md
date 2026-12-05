# Target Lab Report: BAND_sma50_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.480 | 1.5/2.5 | |
| default | Win Rate | 79.22% | 0.50/0.55 | |
| default | IC | 0.6658 | 0.02/0.04 | |
| default | Stability σ | 32.607 | 1.5/1.0 | |
| default | Tradability | 79.87% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.480 vs 1.5/2.5 → ✅
- Win Rate: 0.792 vs 0.5/0.55 → ✅
- IC: 0.666 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.607 vs 1.5/1.0 → ❌
- Tradability: 0.799 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json