# Target Lab Report: TAO_sma100_8h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.601 | 1.5/2.5 | |
| default | Win Rate | 70.78% | 0.50/0.55 | |
| default | IC | 0.8146 | 0.02/0.04 | |
| default | Stability σ | 32.058 | 1.5/1.0 | |
| default | Tradability | 108.86% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.601 vs 1.5/2.5 → ✅
- Win Rate: 0.708 vs 0.5/0.55 → ✅
- IC: 0.815 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.058 vs 1.5/1.0 → ❌
- Tradability: 1.089 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json