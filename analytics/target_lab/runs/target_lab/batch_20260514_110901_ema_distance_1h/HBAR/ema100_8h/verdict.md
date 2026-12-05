# Target Lab Report: HBAR_ema100_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.365 | 1.5/2.5 | |
| default | Win Rate | 72.62% | 0.50/0.55 | |
| default | IC | 0.8165 | 0.02/0.04 | |
| default | Stability σ | 7.529 | 1.5/1.0 | |
| default | Tradability | 97.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.365 vs 1.5/2.5 → ✅
- Win Rate: 0.726 vs 0.5/0.55 → ✅
- IC: 0.816 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.529 vs 1.5/1.0 → ❌
- Tradability: 0.973 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json