# Target Lab Report: ENJ_sma100_16h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.164 | 1.5/2.5 | |
| default | Win Rate | 78.97% | 0.50/0.55 | |
| default | IC | 0.6218 | 0.02/0.04 | |
| default | Stability σ | 6.603 | 1.5/1.0 | |
| default | Tradability | 76.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.164 vs 1.5/2.5 → ✅
- Win Rate: 0.790 vs 0.5/0.55 → ✅
- IC: 0.622 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.603 vs 1.5/1.0 → ❌
- Tradability: 0.763 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json