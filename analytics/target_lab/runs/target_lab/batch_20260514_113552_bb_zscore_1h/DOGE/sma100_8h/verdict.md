# Target Lab Report: DOGE_sma100_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.414 | 1.5/2.5 | |
| default | Win Rate | 67.95% | 0.50/0.55 | |
| default | IC | 0.8165 | 0.02/0.04 | |
| default | Stability σ | 2.682 | 1.5/1.0 | |
| default | Tradability | 112.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.414 vs 1.5/2.5 → ✅
- Win Rate: 0.679 vs 0.5/0.55 → ✅
- IC: 0.816 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.682 vs 1.5/1.0 → ❌
- Tradability: 1.128 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json