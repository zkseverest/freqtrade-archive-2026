# Target Lab Report: OP_ema100_16h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.111 | 1.5/2.5 | |
| default | Win Rate | 82.22% | 0.50/0.55 | |
| default | IC | 0.6622 | 0.02/0.04 | |
| default | Stability σ | 5.298 | 1.5/1.0 | |
| default | Tradability | 68.60% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.111 vs 1.5/2.5 → ✅
- Win Rate: 0.822 vs 0.5/0.55 → ✅
- IC: 0.662 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.298 vs 1.5/1.0 → ❌
- Tradability: 0.686 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json