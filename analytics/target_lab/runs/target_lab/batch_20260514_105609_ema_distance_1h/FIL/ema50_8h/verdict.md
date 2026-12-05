# Target Lab Report: FIL_ema50_8h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.685 | 1.5/2.5 | |
| default | Win Rate | 81.19% | 0.50/0.55 | |
| default | IC | 0.6880 | 0.02/0.04 | |
| default | Stability σ | 23.773 | 1.5/1.0 | |
| default | Tradability | 4997.87% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.685 vs 1.5/2.5 → ✅
- Win Rate: 0.812 vs 0.5/0.55 → ✅
- IC: 0.688 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.773 vs 1.5/1.0 → ❌
- Tradability: 49.979 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json