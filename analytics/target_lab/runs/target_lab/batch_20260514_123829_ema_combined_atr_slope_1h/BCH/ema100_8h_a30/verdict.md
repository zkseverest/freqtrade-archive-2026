# Target Lab Report: BCH_ema100_8h_a30

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.713 | 1.5/2.5 | |
| default | Win Rate | 67.02% | 0.50/0.55 | |
| default | IC | 0.8105 | 0.02/0.04 | |
| default | Stability σ | 19.882 | 1.5/1.0 | |
| default | Tradability | 57.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.713 vs 1.5/2.5 → ✅
- Win Rate: 0.670 vs 0.5/0.55 → ✅
- IC: 0.810 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.882 vs 1.5/1.0 → ❌
- Tradability: 0.576 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json