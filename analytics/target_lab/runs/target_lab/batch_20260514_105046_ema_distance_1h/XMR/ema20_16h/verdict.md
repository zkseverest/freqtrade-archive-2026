# Target Lab Report: XMR_ema20_16h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.932 | 1.5/2.5 | |
| default | Win Rate | 94.62% | 0.50/0.55 | |
| default | IC | 0.1273 | 0.02/0.04 | |
| default | Stability σ | 5.590 | 1.5/1.0 | |
| default | Tradability | 27.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.932 vs 1.5/2.5 → ✅
- Win Rate: 0.946 vs 0.5/0.55 → ✅
- IC: 0.127 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.590 vs 1.5/1.0 → ❌
- Tradability: 0.273 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json