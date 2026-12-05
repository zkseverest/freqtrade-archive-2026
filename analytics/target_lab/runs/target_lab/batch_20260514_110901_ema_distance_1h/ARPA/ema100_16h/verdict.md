# Target Lab Report: ARPA_ema100_16h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.842 | 1.5/2.5 | |
| default | Win Rate | 83.76% | 0.50/0.55 | |
| default | IC | 0.6110 | 0.02/0.04 | |
| default | Stability σ | 6.165 | 1.5/1.0 | |
| default | Tradability | 59.66% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.842 vs 1.5/2.5 → ✅
- Win Rate: 0.838 vs 0.5/0.55 → ✅
- IC: 0.611 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.165 vs 1.5/1.0 → ❌
- Tradability: 0.597 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json