# Target Lab Report: ADA_ema100_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 29.264 | 1.5/2.5 | |
| default | Win Rate | 71.29% | 0.50/0.55 | |
| default | IC | 0.8049 | 0.02/0.04 | |
| default | Stability σ | 8.884 | 1.5/1.0 | |
| default | Tradability | 97.17% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 29.264 vs 1.5/2.5 → ✅
- Win Rate: 0.713 vs 0.5/0.55 → ✅
- IC: 0.805 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.884 vs 1.5/1.0 → ❌
- Tradability: 0.972 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json