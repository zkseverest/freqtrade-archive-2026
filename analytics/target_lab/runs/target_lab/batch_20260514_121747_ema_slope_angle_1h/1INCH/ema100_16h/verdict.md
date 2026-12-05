# Target Lab Report: 1INCH_ema100_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 27.088 | 1.5/2.5 | |
| default | Win Rate | 64.50% | 0.50/0.55 | |
| default | IC | 0.7783 | 0.02/0.04 | |
| default | Stability σ | 2.813 | 1.5/1.0 | |
| default | Tradability | 59.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 27.088 vs 1.5/2.5 → ✅
- Win Rate: 0.645 vs 0.5/0.55 → ✅
- IC: 0.778 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.813 vs 1.5/1.0 → ❌
- Tradability: 0.595 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json