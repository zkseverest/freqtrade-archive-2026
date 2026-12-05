# Target Lab Report: ADA_ema20_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.872 | 1.5/2.5 | |
| default | Win Rate | 95.98% | 0.50/0.55 | |
| default | IC | 0.4042 | 0.02/0.04 | |
| default | Stability σ | 33.428 | 1.5/1.0 | |
| default | Tradability | 3040.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.872 vs 1.5/2.5 → ✅
- Win Rate: 0.960 vs 0.5/0.55 → ✅
- IC: 0.404 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 33.428 vs 1.5/1.0 → ❌
- Tradability: 30.410 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json