# Target Lab Report: FIL_ema200_8h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 21.019 | 1.5/2.5 | |
| default | Win Rate | 64.54% | 0.50/0.55 | |
| default | IC | 0.8781 | 0.02/0.04 | |
| default | Stability σ | 28.113 | 1.5/1.0 | |
| default | Tradability | 135.40% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 21.019 vs 1.5/2.5 → ✅
- Win Rate: 0.645 vs 0.5/0.55 → ✅
- IC: 0.878 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 28.113 vs 1.5/1.0 → ❌
- Tradability: 1.354 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json