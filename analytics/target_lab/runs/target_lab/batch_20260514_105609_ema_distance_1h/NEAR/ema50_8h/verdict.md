# Target Lab Report: NEAR_ema50_8h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.555 | 1.5/2.5 | |
| default | Win Rate | 81.95% | 0.50/0.55 | |
| default | IC | 0.6994 | 0.02/0.04 | |
| default | Stability σ | 30.064 | 1.5/1.0 | |
| default | Tradability | 4726.12% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.555 vs 1.5/2.5 → ✅
- Win Rate: 0.819 vs 0.5/0.55 → ✅
- IC: 0.699 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 30.064 vs 1.5/1.0 → ❌
- Tradability: 47.261 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json