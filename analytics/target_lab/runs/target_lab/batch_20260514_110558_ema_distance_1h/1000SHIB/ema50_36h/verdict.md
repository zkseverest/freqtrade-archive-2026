# Target Lab Report: 1000SHIB_ema50_36h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.849 | 1.5/2.5 | |
| default | Win Rate | 97.35% | 0.50/0.55 | |
| default | IC | 0.1551 | 0.02/0.04 | |
| default | Stability σ | 6.037 | 1.5/1.0 | |
| default | Tradability | 29.39% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.849 vs 1.5/2.5 → ✅
- Win Rate: 0.973 vs 0.5/0.55 → ✅
- IC: 0.155 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.037 vs 1.5/1.0 → ❌
- Tradability: 0.294 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json