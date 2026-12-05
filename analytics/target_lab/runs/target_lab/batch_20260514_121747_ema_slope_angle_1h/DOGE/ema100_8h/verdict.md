# Target Lab Report: DOGE_ema100_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 21.148 | 1.5/2.5 | |
| default | Win Rate | 60.07% | 0.50/0.55 | |
| default | IC | 0.8456 | 0.02/0.04 | |
| default | Stability σ | 7.430 | 1.5/1.0 | |
| default | Tradability | 58.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 21.148 vs 1.5/2.5 → ✅
- Win Rate: 0.601 vs 0.5/0.55 → ✅
- IC: 0.846 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.430 vs 1.5/1.0 → ❌
- Tradability: 0.584 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json