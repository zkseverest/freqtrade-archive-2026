# Target Lab Report: ADA_ema200_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 30.423 | 1.5/2.5 | |
| default | Win Rate | 73.04% | 0.50/0.55 | |
| default | IC | 0.7914 | 0.02/0.04 | |
| default | Stability σ | 7.087 | 1.5/1.0 | |
| default | Tradability | 96.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 30.423 vs 1.5/2.5 → ✅
- Win Rate: 0.730 vs 0.5/0.55 → ✅
- IC: 0.791 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.087 vs 1.5/1.0 → ❌
- Tradability: 0.968 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json