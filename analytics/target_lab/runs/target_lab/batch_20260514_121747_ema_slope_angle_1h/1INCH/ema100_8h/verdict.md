# Target Lab Report: 1INCH_ema100_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 19.961 | 1.5/2.5 | |
| default | Win Rate | 59.81% | 0.50/0.55 | |
| default | IC | 0.8434 | 0.02/0.04 | |
| default | Stability σ | 2.358 | 1.5/1.0 | |
| default | Tradability | 59.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 19.961 vs 1.5/2.5 → ✅
- Win Rate: 0.598 vs 0.5/0.55 → ✅
- IC: 0.843 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.358 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json