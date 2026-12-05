# Target Lab Report: EGLD_ema20_16h

**Pair:** EGLD  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.067 | 1.5/2.5 | |
| default | Win Rate | 97.41% | 0.50/0.55 | |
| default | IC | 0.1762 | 0.02/0.04 | |
| default | Stability σ | 7.302 | 1.5/1.0 | |
| default | Tradability | 2176.15% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.067 vs 1.5/2.5 → ✅
- Win Rate: 0.974 vs 0.5/0.55 → ✅
- IC: 0.176 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.302 vs 1.5/1.0 → ❌
- Tradability: 21.762 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json