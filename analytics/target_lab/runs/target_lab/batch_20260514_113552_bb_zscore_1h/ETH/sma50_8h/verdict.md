# Target Lab Report: ETH_sma50_8h

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.932 | 1.5/2.5 | |
| default | Win Rate | 77.27% | 0.50/0.55 | |
| default | IC | 0.6300 | 0.02/0.04 | |
| default | Stability σ | 18.050 | 1.5/1.0 | |
| default | Tradability | 73.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.932 vs 1.5/2.5 → ✅
- Win Rate: 0.773 vs 0.5/0.55 → ✅
- IC: 0.630 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 18.050 vs 1.5/1.0 → ❌
- Tradability: 0.736 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json