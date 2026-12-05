# Target Lab Report: AVAX_ema100_8h_a70

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.537 | 1.5/2.5 | |
| default | Win Rate | 65.73% | 0.50/0.55 | |
| default | IC | 0.8402 | 0.02/0.04 | |
| default | Stability σ | 14.499 | 1.5/1.0 | |
| default | Tradability | 59.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.537 vs 1.5/2.5 → ✅
- Win Rate: 0.657 vs 0.5/0.55 → ✅
- IC: 0.840 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.499 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json