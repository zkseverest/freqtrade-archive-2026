# Target Lab Report: LINK_sma100_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.721 | 1.5/2.5 | |
| default | Win Rate | 69.62% | 0.50/0.55 | |
| default | IC | 0.8053 | 0.02/0.04 | |
| default | Stability σ | 2.185 | 1.5/1.0 | |
| default | Tradability | 110.22% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.721 vs 1.5/2.5 → ✅
- Win Rate: 0.696 vs 0.5/0.55 → ✅
- IC: 0.805 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.185 vs 1.5/1.0 → ❌
- Tradability: 1.102 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json