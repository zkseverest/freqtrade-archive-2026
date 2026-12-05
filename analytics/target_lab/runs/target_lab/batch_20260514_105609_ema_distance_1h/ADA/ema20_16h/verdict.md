# Target Lab Report: ADA_ema20_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.428 | 1.5/2.5 | |
| default | Win Rate | 97.44% | 0.50/0.55 | |
| default | IC | 0.1543 | 0.02/0.04 | |
| default | Stability σ | 9.047 | 1.5/1.0 | |
| default | Tradability | 2081.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.428 vs 1.5/2.5 → ✅
- Win Rate: 0.974 vs 0.5/0.55 → ✅
- IC: 0.154 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.047 vs 1.5/1.0 → ❌
- Tradability: 20.818 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json