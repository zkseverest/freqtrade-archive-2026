# Target Lab Report: 1000SHIB_ema100_16h_a70

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.826 | 1.5/2.5 | |
| default | Win Rate | 74.24% | 0.50/0.55 | |
| default | IC | 0.6481 | 0.02/0.04 | |
| default | Stability σ | 5.878 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.826 vs 1.5/2.5 → ✅
- Win Rate: 0.742 vs 0.5/0.55 → ✅
- IC: 0.648 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.878 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json