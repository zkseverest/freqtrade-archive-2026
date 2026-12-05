# Target Lab Report: BAND_ema200_16h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.565 | 1.5/2.5 | |
| default | Win Rate | 70.06% | 0.50/0.55 | |
| default | IC | 0.7762 | 0.02/0.04 | |
| default | Stability σ | 4.366 | 1.5/1.0 | |
| default | Tradability | 102.68% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.565 vs 1.5/2.5 → ✅
- Win Rate: 0.701 vs 0.5/0.55 → ✅
- IC: 0.776 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.366 vs 1.5/1.0 → ❌
- Tradability: 1.027 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json