# Target Lab Report: FIL_ema20_8h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.349 | 1.5/2.5 | |
| default | Win Rate | 94.40% | 0.50/0.55 | |
| default | IC | 0.4439 | 0.02/0.04 | |
| default | Stability σ | 21.801 | 1.5/1.0 | |
| default | Tradability | 3019.90% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.349 vs 1.5/2.5 → ✅
- Win Rate: 0.944 vs 0.5/0.55 → ✅
- IC: 0.444 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 21.801 vs 1.5/1.0 → ❌
- Tradability: 30.199 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json