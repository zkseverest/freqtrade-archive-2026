# Target Lab Report: POL_sma20_8h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 69.441 | 1.5/2.5 | |
| default | Win Rate | 92.90% | 0.50/0.55 | |
| default | IC | 0.2952 | 0.02/0.04 | |
| default | Stability σ | 24.289 | 1.5/1.0 | |
| default | Tradability | 48.60% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 69.441 vs 1.5/2.5 → ✅
- Win Rate: 0.929 vs 0.5/0.55 → ✅
- IC: 0.295 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 24.289 vs 1.5/1.0 → ❌
- Tradability: 0.486 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json