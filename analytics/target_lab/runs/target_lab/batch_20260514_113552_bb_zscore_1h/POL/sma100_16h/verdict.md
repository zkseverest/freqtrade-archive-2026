# Target Lab Report: POL_sma100_16h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.981 | 1.5/2.5 | |
| default | Win Rate | 79.29% | 0.50/0.55 | |
| default | IC | 0.6309 | 0.02/0.04 | |
| default | Stability σ | 5.743 | 1.5/1.0 | |
| default | Tradability | 75.26% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.981 vs 1.5/2.5 → ✅
- Win Rate: 0.793 vs 0.5/0.55 → ✅
- IC: 0.631 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.743 vs 1.5/1.0 → ❌
- Tradability: 0.753 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json