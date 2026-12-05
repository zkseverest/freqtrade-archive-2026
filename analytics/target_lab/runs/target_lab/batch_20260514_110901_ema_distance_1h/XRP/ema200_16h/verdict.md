# Target Lab Report: XRP_ema200_16h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.679 | 1.5/2.5 | |
| default | Win Rate | 73.30% | 0.50/0.55 | |
| default | IC | 0.7729 | 0.02/0.04 | |
| default | Stability σ | 3.258 | 1.5/1.0 | |
| default | Tradability | 87.51% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.679 vs 1.5/2.5 → ✅
- Win Rate: 0.733 vs 0.5/0.55 → ✅
- IC: 0.773 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.258 vs 1.5/1.0 → ❌
- Tradability: 0.875 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json