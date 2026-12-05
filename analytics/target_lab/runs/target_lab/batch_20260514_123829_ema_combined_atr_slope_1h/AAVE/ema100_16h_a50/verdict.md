# Target Lab Report: AAVE_ema100_16h_a50

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.052 | 1.5/2.5 | |
| default | Win Rate | 73.83% | 0.50/0.55 | |
| default | IC | 0.6861 | 0.02/0.04 | |
| default | Stability σ | 2.976 | 1.5/1.0 | |
| default | Tradability | 60.98% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.052 vs 1.5/2.5 → ✅
- Win Rate: 0.738 vs 0.5/0.55 → ✅
- IC: 0.686 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.976 vs 1.5/1.0 → ❌
- Tradability: 0.610 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json