# Target Lab Report: QTUM_sma50_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 58.342 | 1.5/2.5 | |
| default | Win Rate | 90.67% | 0.50/0.55 | |
| default | IC | 0.3834 | 0.02/0.04 | |
| default | Stability σ | 7.559 | 1.5/1.0 | |
| default | Tradability | 55.63% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 58.342 vs 1.5/2.5 → ✅
- Win Rate: 0.907 vs 0.5/0.55 → ✅
- IC: 0.383 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.559 vs 1.5/1.0 → ❌
- Tradability: 0.556 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json