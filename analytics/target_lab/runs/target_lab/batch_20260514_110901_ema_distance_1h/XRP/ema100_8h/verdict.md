# Target Lab Report: XRP_ema100_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.721 | 1.5/2.5 | |
| default | Win Rate | 71.54% | 0.50/0.55 | |
| default | IC | 0.8107 | 0.02/0.04 | |
| default | Stability σ | 2.236 | 1.5/1.0 | |
| default | Tradability | 90.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.721 vs 1.5/2.5 → ✅
- Win Rate: 0.715 vs 0.5/0.55 → ✅
- IC: 0.811 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.236 vs 1.5/1.0 → ❌
- Tradability: 0.906 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json