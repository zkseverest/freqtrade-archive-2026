# Target Lab Report: BAND_sma100_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.835 | 1.5/2.5 | |
| default | Win Rate | 69.74% | 0.50/0.55 | |
| default | IC | 0.8058 | 0.02/0.04 | |
| default | Stability σ | 37.992 | 1.5/1.0 | |
| default | Tradability | 119.08% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.835 vs 1.5/2.5 → ✅
- Win Rate: 0.697 vs 0.5/0.55 → ✅
- IC: 0.806 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 37.992 vs 1.5/1.0 → ❌
- Tradability: 1.191 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json