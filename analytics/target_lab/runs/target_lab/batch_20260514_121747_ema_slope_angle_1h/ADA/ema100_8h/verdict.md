# Target Lab Report: ADA_ema100_8h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 17.405 | 1.5/2.5 | |
| default | Win Rate | 60.21% | 0.50/0.55 | |
| default | IC | 0.8501 | 0.02/0.04 | |
| default | Stability σ | 26.762 | 1.5/1.0 | |
| default | Tradability | 58.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 17.405 vs 1.5/2.5 → ✅
- Win Rate: 0.602 vs 0.5/0.55 → ✅
- IC: 0.850 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 26.762 vs 1.5/1.0 → ❌
- Tradability: 0.588 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json