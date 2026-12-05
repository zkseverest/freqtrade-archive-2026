# Target Lab Report: BAND_sma100_16h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.355 | 1.5/2.5 | |
| default | Win Rate | 79.61% | 0.50/0.55 | |
| default | IC | 0.6360 | 0.02/0.04 | |
| default | Stability σ | 6.407 | 1.5/1.0 | |
| default | Tradability | 82.34% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.355 vs 1.5/2.5 → ✅
- Win Rate: 0.796 vs 0.5/0.55 → ✅
- IC: 0.636 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.407 vs 1.5/1.0 → ❌
- Tradability: 0.823 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json