# Target Lab Report: DOT_sma50_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.084 | 1.5/2.5 | |
| default | Win Rate | 78.76% | 0.50/0.55 | |
| default | IC | 0.6598 | 0.02/0.04 | |
| default | Stability σ | 27.352 | 1.5/1.0 | |
| default | Tradability | 79.50% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.084 vs 1.5/2.5 → ✅
- Win Rate: 0.788 vs 0.5/0.55 → ✅
- IC: 0.660 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.352 vs 1.5/1.0 → ❌
- Tradability: 0.795 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json