# Target Lab Report: ADA_ema20_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.567 | 1.5/2.5 | |
| default | Win Rate | 86.96% | 0.50/0.55 | |
| default | IC | 0.5044 | 0.02/0.04 | |
| default | Stability σ | 8.229 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.567 vs 1.5/2.5 → ✅
- Win Rate: 0.870 vs 0.5/0.55 → ✅
- IC: 0.504 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.229 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json