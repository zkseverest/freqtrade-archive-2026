# Target Lab Report: EGLD_sma100_8h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.304 | 1.5/2.5 | |
| default | Win Rate | 68.90% | 0.50/0.55 | |
| default | IC | 0.8012 | 0.02/0.04 | |
| default | Stability σ | 19.992 | 1.5/1.0 | |
| default | Tradability | 114.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.304 vs 1.5/2.5 → ✅
- Win Rate: 0.689 vs 0.5/0.55 → ✅
- IC: 0.801 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.992 vs 1.5/1.0 → ❌
- Tradability: 1.144 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json