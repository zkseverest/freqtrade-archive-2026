# Target Lab Report: 1INCH_ema100_8h_a50

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.657 | 1.5/2.5 | |
| default | Win Rate | 64.71% | 0.50/0.55 | |
| default | IC | 0.8219 | 0.02/0.04 | |
| default | Stability σ | 15.108 | 1.5/1.0 | |
| default | Tradability | 59.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.657 vs 1.5/2.5 → ✅
- Win Rate: 0.647 vs 0.5/0.55 → ✅
- IC: 0.822 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 15.108 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json