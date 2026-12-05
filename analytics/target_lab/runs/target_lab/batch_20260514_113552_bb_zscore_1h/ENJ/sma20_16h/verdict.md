# Target Lab Report: ENJ_sma20_16h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 69.540 | 1.5/2.5 | |
| default | Win Rate | 95.58% | 0.50/0.55 | |
| default | IC | -0.0097 | 0.02/0.04 | |
| default | Stability σ | 9.396 | 1.5/1.0 | |
| default | Tradability | 35.14% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 69.540 vs 1.5/2.5 → ✅
- Win Rate: 0.956 vs 0.5/0.55 → ✅
- IC: 0.010 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 9.396 vs 1.5/1.0 → ❌
- Tradability: 0.351 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json