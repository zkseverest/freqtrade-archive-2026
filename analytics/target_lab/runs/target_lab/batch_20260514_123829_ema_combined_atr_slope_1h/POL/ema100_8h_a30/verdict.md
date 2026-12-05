# Target Lab Report: POL_ema100_8h_a30

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.499 | 1.5/2.5 | |
| default | Win Rate | 64.89% | 0.50/0.55 | |
| default | IC | 0.8280 | 0.02/0.04 | |
| default | Stability σ | 10.449 | 1.5/1.0 | |
| default | Tradability | 57.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.499 vs 1.5/2.5 → ✅
- Win Rate: 0.649 vs 0.5/0.55 → ✅
- IC: 0.828 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.449 vs 1.5/1.0 → ❌
- Tradability: 0.576 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json