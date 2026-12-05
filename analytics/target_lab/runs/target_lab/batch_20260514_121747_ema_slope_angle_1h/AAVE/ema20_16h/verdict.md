# Target Lab Report: AAVE_ema20_16h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.642 | 1.5/2.5 | |
| default | Win Rate | 85.65% | 0.50/0.55 | |
| default | IC | 0.5004 | 0.02/0.04 | |
| default | Stability σ | 4.593 | 1.5/1.0 | |
| default | Tradability | 60.98% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.642 vs 1.5/2.5 → ✅
- Win Rate: 0.856 vs 0.5/0.55 → ✅
- IC: 0.500 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.593 vs 1.5/1.0 → ❌
- Tradability: 0.610 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json