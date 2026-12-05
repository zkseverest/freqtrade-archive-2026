# Target Lab Report: DOT_ema20_16h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.731 | 1.5/2.5 | |
| default | Win Rate | 97.32% | 0.50/0.55 | |
| default | IC | 0.1922 | 0.02/0.04 | |
| default | Stability σ | 6.730 | 1.5/1.0 | |
| default | Tradability | 2191.66% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.731 vs 1.5/2.5 → ✅
- Win Rate: 0.973 vs 0.5/0.55 → ✅
- IC: 0.192 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.730 vs 1.5/1.0 → ❌
- Tradability: 21.917 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json