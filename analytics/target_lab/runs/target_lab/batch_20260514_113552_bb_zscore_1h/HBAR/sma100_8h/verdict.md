# Target Lab Report: HBAR_sma100_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 33.871 | 1.5/2.5 | |
| default | Win Rate | 69.31% | 0.50/0.55 | |
| default | IC | 0.8142 | 0.02/0.04 | |
| default | Stability σ | 6.332 | 1.5/1.0 | |
| default | Tradability | 113.49% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 33.871 vs 1.5/2.5 → ✅
- Win Rate: 0.693 vs 0.5/0.55 → ✅
- IC: 0.814 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.332 vs 1.5/1.0 → ❌
- Tradability: 1.135 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json