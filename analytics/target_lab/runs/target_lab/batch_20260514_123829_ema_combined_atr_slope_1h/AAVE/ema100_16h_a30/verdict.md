# Target Lab Report: AAVE_ema100_16h_a30

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.202 | 1.5/2.5 | |
| default | Win Rate | 73.50% | 0.50/0.55 | |
| default | IC | 0.7061 | 0.02/0.04 | |
| default | Stability σ | 3.030 | 1.5/1.0 | |
| default | Tradability | 60.98% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.202 vs 1.5/2.5 → ✅
- Win Rate: 0.735 vs 0.5/0.55 → ✅
- IC: 0.706 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.030 vs 1.5/1.0 → ❌
- Tradability: 0.610 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json