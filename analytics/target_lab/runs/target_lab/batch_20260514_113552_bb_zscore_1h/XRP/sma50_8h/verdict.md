# Target Lab Report: XRP_sma50_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 41.425 | 1.5/2.5 | |
| default | Win Rate | 77.60% | 0.50/0.55 | |
| default | IC | 0.6648 | 0.02/0.04 | |
| default | Stability σ | 7.423 | 1.5/1.0 | |
| default | Tradability | 74.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 41.425 vs 1.5/2.5 → ✅
- Win Rate: 0.776 vs 0.5/0.55 → ✅
- IC: 0.665 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.423 vs 1.5/1.0 → ❌
- Tradability: 0.745 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json