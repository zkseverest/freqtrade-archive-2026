# Target Lab Report: XLM_ema100_16h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.397 | 1.5/2.5 | |
| default | Win Rate | 67.14% | 0.50/0.55 | |
| default | IC | 0.7874 | 0.02/0.04 | |
| default | Stability σ | 1.701 | 1.5/1.0 | |
| default | Tradability | 59.13% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.397 vs 1.5/2.5 → ✅
- Win Rate: 0.671 vs 0.5/0.55 → ✅
- IC: 0.787 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.701 vs 1.5/1.0 → ❌
- Tradability: 0.591 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json