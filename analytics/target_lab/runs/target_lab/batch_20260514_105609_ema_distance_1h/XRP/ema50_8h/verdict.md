# Target Lab Report: XRP_ema50_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 41.081 | 1.5/2.5 | |
| default | Win Rate | 81.75% | 0.50/0.55 | |
| default | IC | 0.6881 | 0.02/0.04 | |
| default | Stability σ | 14.647 | 1.5/1.0 | |
| default | Tradability | 5681.92% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 41.081 vs 1.5/2.5 → ✅
- Win Rate: 0.818 vs 0.5/0.55 → ✅
- IC: 0.688 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.647 vs 1.5/1.0 → ❌
- Tradability: 56.819 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json