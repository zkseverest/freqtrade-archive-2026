# Target Lab Report: ADA_ema20_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.219 | 1.5/2.5 | |
| default | Win Rate | 94.28% | 0.50/0.55 | |
| default | IC | 0.4111 | 0.02/0.04 | |
| default | Stability σ | 27.604 | 1.5/1.0 | |
| default | Tradability | 41.29% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.219 vs 1.5/2.5 → ✅
- Win Rate: 0.943 vs 0.5/0.55 → ✅
- IC: 0.411 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.604 vs 1.5/1.0 → ❌
- Tradability: 0.413 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json