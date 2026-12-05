# Target Lab Report: LINK_ema100_8h_a50

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.637 | 1.5/2.5 | |
| default | Win Rate | 66.01% | 0.50/0.55 | |
| default | IC | 0.8270 | 0.02/0.04 | |
| default | Stability σ | 8.898 | 1.5/1.0 | |
| default | Tradability | 60.16% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.637 vs 1.5/2.5 → ✅
- Win Rate: 0.660 vs 0.5/0.55 → ✅
- IC: 0.827 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.898 vs 1.5/1.0 → ❌
- Tradability: 0.602 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json