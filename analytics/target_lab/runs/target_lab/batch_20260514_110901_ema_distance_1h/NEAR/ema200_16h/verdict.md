# Target Lab Report: NEAR_ema200_16h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.707 | 1.5/2.5 | |
| default | Win Rate | 71.64% | 0.50/0.55 | |
| default | IC | 0.7905 | 0.02/0.04 | |
| default | Stability σ | 4.576 | 1.5/1.0 | |
| default | Tradability | 101.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.707 vs 1.5/2.5 → ✅
- Win Rate: 0.716 vs 0.5/0.55 → ✅
- IC: 0.790 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.576 vs 1.5/1.0 → ❌
- Tradability: 1.013 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json