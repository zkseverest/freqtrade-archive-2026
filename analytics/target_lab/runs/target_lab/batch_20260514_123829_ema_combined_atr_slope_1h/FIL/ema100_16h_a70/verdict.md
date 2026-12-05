# Target Lab Report: FIL_ema100_16h_a70

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 40.004 | 1.5/2.5 | |
| default | Win Rate | 74.13% | 0.50/0.55 | |
| default | IC | 0.6567 | 0.02/0.04 | |
| default | Stability σ | 10.430 | 1.5/1.0 | |
| default | Tradability | 59.87% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 40.004 vs 1.5/2.5 → ✅
- Win Rate: 0.741 vs 0.5/0.55 → ✅
- IC: 0.657 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.430 vs 1.5/1.0 → ❌
- Tradability: 0.599 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json