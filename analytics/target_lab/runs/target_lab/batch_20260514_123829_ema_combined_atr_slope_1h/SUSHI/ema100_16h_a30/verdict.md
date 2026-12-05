# Target Lab Report: SUSHI_ema100_16h_a30

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.870 | 1.5/2.5 | |
| default | Win Rate | 72.94% | 0.50/0.55 | |
| default | IC | 0.6842 | 0.02/0.04 | |
| default | Stability σ | 5.307 | 1.5/1.0 | |
| default | Tradability | 60.68% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.870 vs 1.5/2.5 → ✅
- Win Rate: 0.729 vs 0.5/0.55 → ✅
- IC: 0.684 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.307 vs 1.5/1.0 → ❌
- Tradability: 0.607 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json