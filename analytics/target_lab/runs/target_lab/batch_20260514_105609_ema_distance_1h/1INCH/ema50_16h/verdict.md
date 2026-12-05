# Target Lab Report: 1INCH_ema50_16h

**Pair:** 1INCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.356 | 1.5/2.5 | |
| default | Win Rate | 92.57% | 0.50/0.55 | |
| default | IC | 0.4615 | 0.02/0.04 | |
| default | Stability σ | 5.455 | 1.5/1.0 | |
| default | Tradability | 3552.27% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.356 vs 1.5/2.5 → ✅
- Win Rate: 0.926 vs 0.5/0.55 → ✅
- IC: 0.461 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.455 vs 1.5/1.0 → ❌
- Tradability: 35.523 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json