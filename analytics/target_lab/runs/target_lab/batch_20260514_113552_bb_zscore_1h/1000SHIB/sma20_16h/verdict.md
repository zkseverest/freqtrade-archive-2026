# Target Lab Report: 1000SHIB_sma20_16h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 77.044 | 1.5/2.5 | |
| default | Win Rate | 95.57% | 0.50/0.55 | |
| default | IC | -0.0016 | 0.02/0.04 | |
| default | Stability σ | 3.063 | 1.5/1.0 | |
| default | Tradability | 35.07% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 77.044 vs 1.5/2.5 → ✅
- Win Rate: 0.956 vs 0.5/0.55 → ✅
- IC: 0.002 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 3.063 vs 1.5/1.0 → ❌
- Tradability: 0.351 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json