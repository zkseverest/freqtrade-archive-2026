# Target Lab Report: NEAR_ema20_16h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 67.645 | 1.5/2.5 | |
| default | Win Rate | 96.79% | 0.50/0.55 | |
| default | IC | 0.1945 | 0.02/0.04 | |
| default | Stability σ | 5.273 | 1.5/1.0 | |
| default | Tradability | 29.95% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 67.645 vs 1.5/2.5 → ✅
- Win Rate: 0.968 vs 0.5/0.55 → ✅
- IC: 0.195 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.273 vs 1.5/1.0 → ❌
- Tradability: 0.299 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json