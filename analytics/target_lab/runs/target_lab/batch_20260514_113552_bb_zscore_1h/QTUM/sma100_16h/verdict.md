# Target Lab Report: QTUM_sma100_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.833 | 1.5/2.5 | |
| default | Win Rate | 78.85% | 0.50/0.55 | |
| default | IC | 0.6097 | 0.02/0.04 | |
| default | Stability σ | 4.844 | 1.5/1.0 | |
| default | Tradability | 74.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.833 vs 1.5/2.5 → ✅
- Win Rate: 0.789 vs 0.5/0.55 → ✅
- IC: 0.610 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.844 vs 1.5/1.0 → ❌
- Tradability: 0.747 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json