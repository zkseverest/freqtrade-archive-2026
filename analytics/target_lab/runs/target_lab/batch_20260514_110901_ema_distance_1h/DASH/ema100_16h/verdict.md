# Target Lab Report: DASH_ema100_16h

**Pair:** DASH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.702 | 1.5/2.5 | |
| default | Win Rate | 81.88% | 0.50/0.55 | |
| default | IC | 0.6709 | 0.02/0.04 | |
| default | Stability σ | 5.775 | 1.5/1.0 | |
| default | Tradability | 66.72% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.702 vs 1.5/2.5 → ✅
- Win Rate: 0.819 vs 0.5/0.55 → ✅
- IC: 0.671 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.775 vs 1.5/1.0 → ❌
- Tradability: 0.667 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json