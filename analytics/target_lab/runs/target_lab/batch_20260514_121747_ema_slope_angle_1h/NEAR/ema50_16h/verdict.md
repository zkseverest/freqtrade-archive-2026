# Target Lab Report: NEAR_ema50_16h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 40.714 | 1.5/2.5 | |
| default | Win Rate | 75.09% | 0.50/0.55 | |
| default | IC | 0.7296 | 0.02/0.04 | |
| default | Stability σ | 4.088 | 1.5/1.0 | |
| default | Tradability | 61.54% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 40.714 vs 1.5/2.5 → ✅
- Win Rate: 0.751 vs 0.5/0.55 → ✅
- IC: 0.730 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.088 vs 1.5/1.0 → ❌
- Tradability: 0.615 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json