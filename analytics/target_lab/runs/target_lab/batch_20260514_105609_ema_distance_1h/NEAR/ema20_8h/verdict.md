# Target Lab Report: NEAR_ema20_8h

**Pair:** NEAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.489 | 1.5/2.5 | |
| default | Win Rate | 94.81% | 0.50/0.55 | |
| default | IC | 0.4453 | 0.02/0.04 | |
| default | Stability σ | 28.772 | 1.5/1.0 | |
| default | Tradability | 2858.20% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.489 vs 1.5/2.5 → ✅
- Win Rate: 0.948 vs 0.5/0.55 → ✅
- IC: 0.445 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 28.772 vs 1.5/1.0 → ❌
- Tradability: 28.582 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json