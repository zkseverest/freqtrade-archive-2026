# Target Lab Report: TRX_ema20_8h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.390 | 1.5/2.5 | |
| default | Win Rate | 94.83% | 0.50/0.55 | |
| default | IC | 0.3979 | 0.02/0.04 | |
| default | Stability σ | 15.730 | 1.5/1.0 | |
| default | Tradability | 43.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.390 vs 1.5/2.5 → ✅
- Win Rate: 0.948 vs 0.5/0.55 → ✅
- IC: 0.398 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 15.730 vs 1.5/1.0 → ❌
- Tradability: 0.435 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json