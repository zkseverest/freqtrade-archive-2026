# Target Lab Report: SOL_ema50_8h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.935 | 1.5/2.5 | |
| default | Win Rate | 81.51% | 0.50/0.55 | |
| default | IC | 0.6907 | 0.02/0.04 | |
| default | Stability σ | 7.020 | 1.5/1.0 | |
| default | Tradability | 5838.64% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.935 vs 1.5/2.5 → ✅
- Win Rate: 0.815 vs 0.5/0.55 → ✅
- IC: 0.691 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.020 vs 1.5/1.0 → ❌
- Tradability: 58.386 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json