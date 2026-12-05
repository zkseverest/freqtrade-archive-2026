# Target Lab Report: XMR_ema50_16h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.075 | 1.5/2.5 | |
| default | Win Rate | 93.28% | 0.50/0.55 | |
| default | IC | 0.4373 | 0.02/0.04 | |
| default | Stability σ | 4.617 | 1.5/1.0 | |
| default | Tradability | 3474.05% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.075 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.437 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.617 vs 1.5/1.0 → ❌
- Tradability: 34.741 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json