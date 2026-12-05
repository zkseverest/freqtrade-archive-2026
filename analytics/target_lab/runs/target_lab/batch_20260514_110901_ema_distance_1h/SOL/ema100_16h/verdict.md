# Target Lab Report: SOL_ema100_16h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.454 | 1.5/2.5 | |
| default | Win Rate | 83.94% | 0.50/0.55 | |
| default | IC | 0.6685 | 0.02/0.04 | |
| default | Stability σ | 4.420 | 1.5/1.0 | |
| default | Tradability | 68.51% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.454 vs 1.5/2.5 → ✅
- Win Rate: 0.839 vs 0.5/0.55 → ✅
- IC: 0.668 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.420 vs 1.5/1.0 → ❌
- Tradability: 0.685 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json