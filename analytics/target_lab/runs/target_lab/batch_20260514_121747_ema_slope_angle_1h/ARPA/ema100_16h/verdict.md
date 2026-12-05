# Target Lab Report: ARPA_ema100_16h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 25.250 | 1.5/2.5 | |
| default | Win Rate | 65.54% | 0.50/0.55 | |
| default | IC | 0.7575 | 0.02/0.04 | |
| default | Stability σ | 3.611 | 1.5/1.0 | |
| default | Tradability | 54.63% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 25.250 vs 1.5/2.5 → ✅
- Win Rate: 0.655 vs 0.5/0.55 → ✅
- IC: 0.757 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.611 vs 1.5/1.0 → ❌
- Tradability: 0.546 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json