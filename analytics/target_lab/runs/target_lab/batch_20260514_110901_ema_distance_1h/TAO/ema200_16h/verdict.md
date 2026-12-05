# Target Lab Report: TAO_ema200_16h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.194 | 1.5/2.5 | |
| default | Win Rate | 71.46% | 0.50/0.55 | |
| default | IC | 0.8120 | 0.02/0.04 | |
| default | Stability σ | 2.661 | 1.5/1.0 | |
| default | Tradability | 98.82% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.194 vs 1.5/2.5 → ✅
- Win Rate: 0.715 vs 0.5/0.55 → ✅
- IC: 0.812 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.661 vs 1.5/1.0 → ❌
- Tradability: 0.988 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json