# Target Lab Report: AVAX_ema50_16h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.019 | 1.5/2.5 | |
| default | Win Rate | 90.05% | 0.50/0.55 | |
| default | IC | 0.5094 | 0.02/0.04 | |
| default | Stability σ | 5.667 | 1.5/1.0 | |
| default | Tradability | 49.27% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.019 vs 1.5/2.5 → ✅
- Win Rate: 0.901 vs 0.5/0.55 → ✅
- IC: 0.509 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.667 vs 1.5/1.0 → ❌
- Tradability: 0.493 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json