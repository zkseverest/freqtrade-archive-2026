# Target Lab Report: ZEC_ema20_16h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.809 | 1.5/2.5 | |
| default | Win Rate | 87.88% | 0.50/0.55 | |
| default | IC | 0.5557 | 0.02/0.04 | |
| default | Stability σ | 2.292 | 1.5/1.0 | |
| default | Tradability | 59.41% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.809 vs 1.5/2.5 → ✅
- Win Rate: 0.879 vs 0.5/0.55 → ✅
- IC: 0.556 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.292 vs 1.5/1.0 → ❌
- Tradability: 0.594 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json