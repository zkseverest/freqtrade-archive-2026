# Target Lab Report: QTUM_sma50_8h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.363 | 1.5/2.5 | |
| default | Win Rate | 79.03% | 0.50/0.55 | |
| default | IC | 0.6489 | 0.02/0.04 | |
| default | Stability σ | 5.454 | 1.5/1.0 | |
| default | Tradability | 77.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.363 vs 1.5/2.5 → ✅
- Win Rate: 0.790 vs 0.5/0.55 → ✅
- IC: 0.649 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.454 vs 1.5/1.0 → ❌
- Tradability: 0.775 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json