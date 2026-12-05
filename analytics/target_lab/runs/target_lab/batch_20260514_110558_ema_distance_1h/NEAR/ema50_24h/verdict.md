# Target Lab Report: NEAR_ema50_24h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.626 | 1.5/2.5 | |
| default | Win Rate | 96.05% | 0.50/0.55 | |
| default | IC | 0.3440 | 0.02/0.04 | |
| default | Stability σ | 8.254 | 1.5/1.0 | |
| default | Tradability | 40.11% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.626 vs 1.5/2.5 → ✅
- Win Rate: 0.961 vs 0.5/0.55 → ✅
- IC: 0.344 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.254 vs 1.5/1.0 → ❌
- Tradability: 0.401 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json