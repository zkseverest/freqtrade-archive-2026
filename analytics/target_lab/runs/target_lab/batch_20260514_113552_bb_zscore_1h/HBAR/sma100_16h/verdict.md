# Target Lab Report: HBAR_sma100_16h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.279 | 1.5/2.5 | |
| default | Win Rate | 79.71% | 0.50/0.55 | |
| default | IC | 0.6524 | 0.02/0.04 | |
| default | Stability σ | 1.716 | 1.5/1.0 | |
| default | Tradability | 79.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.279 vs 1.5/2.5 → ✅
- Win Rate: 0.797 vs 0.5/0.55 → ✅
- IC: 0.652 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.716 vs 1.5/1.0 → ❌
- Tradability: 0.790 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json