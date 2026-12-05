# Target Lab Report: LINK_ema100_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 20.896 | 1.5/2.5 | |
| default | Win Rate | 61.25% | 0.50/0.55 | |
| default | IC | 0.8521 | 0.02/0.04 | |
| default | Stability σ | 3.603 | 1.5/1.0 | |
| default | Tradability | 60.16% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 20.896 vs 1.5/2.5 → ✅
- Win Rate: 0.613 vs 0.5/0.55 → ✅
- IC: 0.852 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.603 vs 1.5/1.0 → ❌
- Tradability: 0.602 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json