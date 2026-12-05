# Target Lab Report: BCH_ema200_16h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.650 | 1.5/2.5 | |
| default | Win Rate | 74.24% | 0.50/0.55 | |
| default | IC | 0.7563 | 0.02/0.04 | |
| default | Stability σ | 3.831 | 1.5/1.0 | |
| default | Tradability | 78.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.650 vs 1.5/2.5 → ✅
- Win Rate: 0.742 vs 0.5/0.55 → ✅
- IC: 0.756 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.831 vs 1.5/1.0 → ❌
- Tradability: 0.785 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json