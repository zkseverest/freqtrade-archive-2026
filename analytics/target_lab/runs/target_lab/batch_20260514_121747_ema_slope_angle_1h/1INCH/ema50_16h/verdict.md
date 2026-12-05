# Target Lab Report: 1INCH_ema50_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.455 | 1.5/2.5 | |
| default | Win Rate | 73.31% | 0.50/0.55 | |
| default | IC | 0.7072 | 0.02/0.04 | |
| default | Stability σ | 3.700 | 1.5/1.0 | |
| default | Tradability | 59.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.455 vs 1.5/2.5 → ✅
- Win Rate: 0.733 vs 0.5/0.55 → ✅
- IC: 0.707 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.700 vs 1.5/1.0 → ❌
- Tradability: 0.595 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json