# Target Lab Report: BCH_ema100_8h_a50

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.268 | 1.5/2.5 | |
| default | Win Rate | 67.22% | 0.50/0.55 | |
| default | IC | 0.8002 | 0.02/0.04 | |
| default | Stability σ | 19.668 | 1.5/1.0 | |
| default | Tradability | 57.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.268 vs 1.5/2.5 → ✅
- Win Rate: 0.672 vs 0.5/0.55 → ✅
- IC: 0.800 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.668 vs 1.5/1.0 → ❌
- Tradability: 0.576 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json