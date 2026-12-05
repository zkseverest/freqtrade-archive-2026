# Target Lab Report: HBAR_ema20_8h

**Pair:** HBAR  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.691 | 1.5/2.5 | |
| default | Win Rate | 94.96% | 0.50/0.55 | |
| default | IC | 0.4298 | 0.02/0.04 | |
| default | Stability σ | 13.580 | 1.5/1.0 | |
| default | Tradability | 2963.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.691 vs 1.5/2.5 → ✅
- Win Rate: 0.950 vs 0.5/0.55 → ✅
- IC: 0.430 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.580 vs 1.5/1.0 → ❌
- Tradability: 29.635 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json