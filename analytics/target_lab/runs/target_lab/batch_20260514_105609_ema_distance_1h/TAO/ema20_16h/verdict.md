# Target Lab Report: TAO_ema20_16h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.952 | 1.5/2.5 | |
| default | Win Rate | 96.97% | 0.50/0.55 | |
| default | IC | 0.2049 | 0.02/0.04 | |
| default | Stability σ | 3.438 | 1.5/1.0 | |
| default | Tradability | 1655.46% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.952 vs 1.5/2.5 → ✅
- Win Rate: 0.970 vs 0.5/0.55 → ✅
- IC: 0.205 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.438 vs 1.5/1.0 → ❌
- Tradability: 16.555 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json