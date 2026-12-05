# Target Lab Report: LTC_ema200_16h

**Pair:** LTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.037 | 1.5/2.5 | |
| default | Win Rate | 71.16% | 0.50/0.55 | |
| default | IC | 0.7727 | 0.02/0.04 | |
| default | Stability σ | 1.977 | 1.5/1.0 | |
| default | Tradability | 83.83% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.037 vs 1.5/2.5 → ✅
- Win Rate: 0.712 vs 0.5/0.55 → ✅
- IC: 0.773 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.977 vs 1.5/1.0 → ❌
- Tradability: 0.838 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json