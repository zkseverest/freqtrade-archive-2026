# Target Lab Report: XMR_ema100_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.268 | 1.5/2.5 | |
| default | Win Rate | 74.46% | 0.50/0.55 | |
| default | IC | 0.7707 | 0.02/0.04 | |
| default | Stability σ | 79.845 | 1.5/1.0 | |
| default | Tradability | 77.45% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.268 vs 1.5/2.5 → ✅
- Win Rate: 0.745 vs 0.5/0.55 → ✅
- IC: 0.771 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 79.845 vs 1.5/1.0 → ❌
- Tradability: 0.774 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json