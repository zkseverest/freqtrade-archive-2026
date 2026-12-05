# Target Lab Report: TAO_sma50_8h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.478 | 1.5/2.5 | |
| default | Win Rate | 79.73% | 0.50/0.55 | |
| default | IC | 0.6746 | 0.02/0.04 | |
| default | Stability σ | 83.348 | 1.5/1.0 | |
| default | Tradability | 80.29% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.478 vs 1.5/2.5 → ✅
- Win Rate: 0.797 vs 0.5/0.55 → ✅
- IC: 0.675 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 83.348 vs 1.5/1.0 → ❌
- Tradability: 0.803 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json