# Target Lab Report: TRX_sma100_8h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 32.494 | 1.5/2.5 | |
| default | Win Rate | 69.51% | 0.50/0.55 | |
| default | IC | 0.8030 | 0.02/0.04 | |
| default | Stability σ | 8.444 | 1.5/1.0 | |
| default | Tradability | 110.20% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 32.494 vs 1.5/2.5 → ✅
- Win Rate: 0.695 vs 0.5/0.55 → ✅
- IC: 0.803 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.444 vs 1.5/1.0 → ❌
- Tradability: 1.102 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json