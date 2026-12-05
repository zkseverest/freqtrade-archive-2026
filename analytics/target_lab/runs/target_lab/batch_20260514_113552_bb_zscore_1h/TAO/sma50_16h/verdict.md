# Target Lab Report: TAO_sma50_16h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 69.508 | 1.5/2.5 | |
| default | Win Rate | 91.21% | 0.50/0.55 | |
| default | IC | 0.4241 | 0.02/0.04 | |
| default | Stability σ | 3.809 | 1.5/1.0 | |
| default | Tradability | 56.63% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 69.508 vs 1.5/2.5 → ✅
- Win Rate: 0.912 vs 0.5/0.55 → ✅
- IC: 0.424 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.809 vs 1.5/1.0 → ❌
- Tradability: 0.566 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json