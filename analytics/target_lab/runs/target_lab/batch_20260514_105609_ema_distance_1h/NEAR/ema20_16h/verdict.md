# Target Lab Report: NEAR_ema20_16h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 67.080 | 1.5/2.5 | |
| default | Win Rate | 96.98% | 0.50/0.55 | |
| default | IC | 0.2091 | 0.02/0.04 | |
| default | Stability σ | 6.988 | 1.5/1.0 | |
| default | Tradability | 1916.83% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 67.080 vs 1.5/2.5 → ✅
- Win Rate: 0.970 vs 0.5/0.55 → ✅
- IC: 0.209 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.988 vs 1.5/1.0 → ❌
- Tradability: 19.168 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json