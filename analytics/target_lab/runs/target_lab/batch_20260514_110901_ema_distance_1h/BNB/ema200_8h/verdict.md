# Target Lab Report: BNB_ema200_8h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 23.601 | 1.5/2.5 | |
| default | Win Rate | 64.96% | 0.50/0.55 | |
| default | IC | 0.8926 | 0.02/0.04 | |
| default | Stability σ | 4.579 | 1.5/1.0 | |
| default | Tradability | 123.28% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 23.601 vs 1.5/2.5 → ✅
- Win Rate: 0.650 vs 0.5/0.55 → ✅
- IC: 0.893 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.579 vs 1.5/1.0 → ❌
- Tradability: 1.233 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json