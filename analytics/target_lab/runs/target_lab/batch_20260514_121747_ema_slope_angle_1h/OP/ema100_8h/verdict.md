# Target Lab Report: OP_ema100_8h

**Pair:** OP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 20.748 | 1.5/2.5 | |
| default | Win Rate | 60.52% | 0.50/0.55 | |
| default | IC | 0.8580 | 0.02/0.04 | |
| default | Stability σ | 31.786 | 1.5/1.0 | |
| default | Tradability | 59.07% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 20.748 vs 1.5/2.5 → ✅
- Win Rate: 0.605 vs 0.5/0.55 → ✅
- IC: 0.858 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 31.786 vs 1.5/1.0 → ❌
- Tradability: 0.591 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json