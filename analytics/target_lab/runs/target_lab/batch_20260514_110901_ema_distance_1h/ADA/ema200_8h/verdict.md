# Target Lab Report: ADA_ema200_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 21.231 | 1.5/2.5 | |
| default | Win Rate | 63.90% | 0.50/0.55 | |
| default | IC | 0.8852 | 0.02/0.04 | |
| default | Stability σ | 48.119 | 1.5/1.0 | |
| default | Tradability | 141.43% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 21.231 vs 1.5/2.5 → ✅
- Win Rate: 0.639 vs 0.5/0.55 → ✅
- IC: 0.885 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 48.119 vs 1.5/1.0 → ❌
- Tradability: 1.414 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json