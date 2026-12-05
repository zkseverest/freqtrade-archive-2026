# Target Lab Report: XRP_sma20_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.159 | 1.5/2.5 | |
| default | Win Rate | 93.06% | 0.50/0.55 | |
| default | IC | 0.3200 | 0.02/0.04 | |
| default | Stability σ | 77.830 | 1.5/1.0 | |
| default | Tradability | 46.88% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.159 vs 1.5/2.5 → ✅
- Win Rate: 0.931 vs 0.5/0.55 → ✅
- IC: 0.320 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 77.830 vs 1.5/1.0 → ❌
- Tradability: 0.469 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json