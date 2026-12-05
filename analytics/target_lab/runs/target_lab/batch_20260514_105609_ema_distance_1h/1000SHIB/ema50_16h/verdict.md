# Target Lab Report: 1000SHIB_ema50_16h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.070 | 1.5/2.5 | |
| default | Win Rate | 93.27% | 0.50/0.55 | |
| default | IC | 0.4526 | 0.02/0.04 | |
| default | Stability σ | 3.030 | 1.5/1.0 | |
| default | Tradability | 4011.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.070 vs 1.5/2.5 → ✅
- Win Rate: 0.933 vs 0.5/0.55 → ✅
- IC: 0.453 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.030 vs 1.5/1.0 → ❌
- Tradability: 40.117 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json