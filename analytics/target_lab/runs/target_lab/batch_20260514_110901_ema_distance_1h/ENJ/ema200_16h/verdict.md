# Target Lab Report: ENJ_ema200_16h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.746 | 1.5/2.5 | |
| default | Win Rate | 69.06% | 0.50/0.55 | |
| default | IC | 0.7771 | 0.02/0.04 | |
| default | Stability σ | 5.998 | 1.5/1.0 | |
| default | Tradability | 99.80% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.746 vs 1.5/2.5 → ✅
- Win Rate: 0.691 vs 0.5/0.55 → ✅
- IC: 0.777 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.998 vs 1.5/1.0 → ❌
- Tradability: 0.998 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json