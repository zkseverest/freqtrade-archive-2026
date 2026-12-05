# Target Lab Report: FIL_ema50_16h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 39.635 | 1.5/2.5 | |
| default | Win Rate | 92.07% | 0.50/0.55 | |
| default | IC | 0.4696 | 0.02/0.04 | |
| default | Stability σ | 8.232 | 1.5/1.0 | |
| default | Tradability | 46.82% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 39.635 vs 1.5/2.5 → ✅
- Win Rate: 0.921 vs 0.5/0.55 → ✅
- IC: 0.470 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.232 vs 1.5/1.0 → ❌
- Tradability: 0.468 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json