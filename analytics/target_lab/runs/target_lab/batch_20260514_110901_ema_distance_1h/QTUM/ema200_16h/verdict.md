# Target Lab Report: QTUM_ema200_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.011 | 1.5/2.5 | |
| default | Win Rate | 72.34% | 0.50/0.55 | |
| default | IC | 0.7582 | 0.02/0.04 | |
| default | Stability σ | 2.669 | 1.5/1.0 | |
| default | Tradability | 90.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.011 vs 1.5/2.5 → ✅
- Win Rate: 0.723 vs 0.5/0.55 → ✅
- IC: 0.758 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.669 vs 1.5/1.0 → ❌
- Tradability: 0.906 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json