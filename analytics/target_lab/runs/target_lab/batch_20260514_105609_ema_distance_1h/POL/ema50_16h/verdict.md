# Target Lab Report: POL_ema50_16h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.789 | 1.5/2.5 | |
| default | Win Rate | 92.38% | 0.50/0.55 | |
| default | IC | 0.4611 | 0.02/0.04 | |
| default | Stability σ | 5.228 | 1.5/1.0 | |
| default | Tradability | 3602.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.789 vs 1.5/2.5 → ✅
- Win Rate: 0.924 vs 0.5/0.55 → ✅
- IC: 0.461 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.228 vs 1.5/1.0 → ❌
- Tradability: 36.027 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json