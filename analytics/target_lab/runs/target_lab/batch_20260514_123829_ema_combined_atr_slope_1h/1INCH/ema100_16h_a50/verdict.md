# Target Lab Report: 1INCH_ema100_16h_a50

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.006 | 1.5/2.5 | |
| default | Win Rate | 72.55% | 0.50/0.55 | |
| default | IC | 0.6802 | 0.02/0.04 | |
| default | Stability σ | 6.336 | 1.5/1.0 | |
| default | Tradability | 59.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.006 vs 1.5/2.5 → ✅
- Win Rate: 0.726 vs 0.5/0.55 → ✅
- IC: 0.680 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.336 vs 1.5/1.0 → ❌
- Tradability: 0.595 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json