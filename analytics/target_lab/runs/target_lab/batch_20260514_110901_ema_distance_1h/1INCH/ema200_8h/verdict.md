# Target Lab Report: 1INCH_ema200_8h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.080 | 1.5/2.5 | |
| default | Win Rate | 62.40% | 0.50/0.55 | |
| default | IC | 0.8815 | 0.02/0.04 | |
| default | Stability σ | 3.669 | 1.5/1.0 | |
| default | Tradability | 145.05% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.080 vs 1.5/2.5 → ✅
- Win Rate: 0.624 vs 0.5/0.55 → ✅
- IC: 0.882 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.669 vs 1.5/1.0 → ❌
- Tradability: 1.451 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json