# Target Lab Report: AAVE_ema50_36h

**Pair:** AAVE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.568 | 1.5/2.5 | |
| default | Win Rate | 97.29% | 0.50/0.55 | |
| default | IC | 0.1730 | 0.02/0.04 | |
| default | Stability σ | 5.799 | 1.5/1.0 | |
| default | Tradability | 30.18% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.568 vs 1.5/2.5 → ✅
- Win Rate: 0.973 vs 0.5/0.55 → ✅
- IC: 0.173 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.799 vs 1.5/1.0 → ❌
- Tradability: 0.302 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json