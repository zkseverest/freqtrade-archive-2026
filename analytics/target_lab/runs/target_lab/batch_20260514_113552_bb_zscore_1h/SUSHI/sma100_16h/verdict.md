# Target Lab Report: SUSHI_sma100_16h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.488 | 1.5/2.5 | |
| default | Win Rate | 78.44% | 0.50/0.55 | |
| default | IC | 0.6186 | 0.02/0.04 | |
| default | Stability σ | 5.066 | 1.5/1.0 | |
| default | Tradability | 76.24% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.488 vs 1.5/2.5 → ✅
- Win Rate: 0.784 vs 0.5/0.55 → ✅
- IC: 0.619 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.066 vs 1.5/1.0 → ❌
- Tradability: 0.762 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json