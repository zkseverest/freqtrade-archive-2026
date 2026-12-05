# Target Lab Report: NEAR_ema50_8h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.244 | 1.5/2.5 | |
| default | Win Rate | 81.75% | 0.50/0.55 | |
| default | IC | 0.7074 | 0.02/0.04 | |
| default | Stability σ | 30.956 | 1.5/1.0 | |
| default | Tradability | 71.55% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.244 vs 1.5/2.5 → ✅
- Win Rate: 0.818 vs 0.5/0.55 → ✅
- IC: 0.707 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 30.956 vs 1.5/1.0 → ❌
- Tradability: 0.716 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json