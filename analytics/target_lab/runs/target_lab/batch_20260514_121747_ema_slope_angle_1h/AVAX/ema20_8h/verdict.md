# Target Lab Report: AVAX_ema20_8h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.699 | 1.5/2.5 | |
| default | Win Rate | 79.14% | 0.50/0.55 | |
| default | IC | 0.6877 | 0.02/0.04 | |
| default | Stability σ | 11.850 | 1.5/1.0 | |
| default | Tradability | 59.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.699 vs 1.5/2.5 → ✅
- Win Rate: 0.791 vs 0.5/0.55 → ✅
- IC: 0.688 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.850 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json