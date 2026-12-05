# Target Lab Report: XMR_ema200_8h

**Pair:** XMR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.798 | 1.5/2.5 | |
| default | Win Rate | 67.90% | 0.50/0.55 | |
| default | IC | 0.8659 | 0.02/0.04 | |
| default | Stability σ | 83.374 | 1.5/1.0 | |
| default | Tradability | 102.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.798 vs 1.5/2.5 → ✅
- Win Rate: 0.679 vs 0.5/0.55 → ✅
- IC: 0.866 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 83.374 vs 1.5/1.0 → ❌
- Tradability: 1.030 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json