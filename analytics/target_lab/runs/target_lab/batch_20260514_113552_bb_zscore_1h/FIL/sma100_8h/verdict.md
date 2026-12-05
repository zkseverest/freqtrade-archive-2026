# Target Lab Report: FIL_sma100_8h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 27.320 | 1.5/2.5 | |
| default | Win Rate | 68.41% | 0.50/0.55 | |
| default | IC | 0.7994 | 0.02/0.04 | |
| default | Stability σ | 23.556 | 1.5/1.0 | |
| default | Tradability | 111.80% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 27.320 vs 1.5/2.5 → ✅
- Win Rate: 0.684 vs 0.5/0.55 → ✅
- IC: 0.799 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.556 vs 1.5/1.0 → ❌
- Tradability: 1.118 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json