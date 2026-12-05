# Target Lab Report: ADA_ema100_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 40.698 | 1.5/2.5 | |
| default | Win Rate | 83.73% | 0.50/0.55 | |
| default | IC | 0.6562 | 0.02/0.04 | |
| default | Stability σ | 8.379 | 1.5/1.0 | |
| default | Tradability | 68.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 40.698 vs 1.5/2.5 → ✅
- Win Rate: 0.837 vs 0.5/0.55 → ✅
- IC: 0.656 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.379 vs 1.5/1.0 → ❌
- Tradability: 0.684 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json