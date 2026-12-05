# Target Lab Report: ETH_ema200_16h

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.087 | 1.5/2.5 | |
| default | Win Rate | 71.51% | 0.50/0.55 | |
| default | IC | 0.7951 | 0.02/0.04 | |
| default | Stability σ | 3.602 | 1.5/1.0 | |
| default | Tradability | 89.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.087 vs 1.5/2.5 → ✅
- Win Rate: 0.715 vs 0.5/0.55 → ✅
- IC: 0.795 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.602 vs 1.5/1.0 → ❌
- Tradability: 0.894 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json