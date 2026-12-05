# Target Lab Report: NEAR_ema100_8h_a30

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.932 | 1.5/2.5 | |
| default | Win Rate | 66.57% | 0.50/0.55 | |
| default | IC | 0.8425 | 0.02/0.04 | |
| default | Stability σ | 35.567 | 1.5/1.0 | |
| default | Tradability | 60.11% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.932 vs 1.5/2.5 → ✅
- Win Rate: 0.666 vs 0.5/0.55 → ✅
- IC: 0.843 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 35.567 vs 1.5/1.0 → ❌
- Tradability: 0.601 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json