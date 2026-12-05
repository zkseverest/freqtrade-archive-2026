# Target Lab Report: DOGE_ema20_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.013 | 1.5/2.5 | |
| default | Win Rate | 94.63% | 0.50/0.55 | |
| default | IC | 0.4462 | 0.02/0.04 | |
| default | Stability σ | 62.857 | 1.5/1.0 | |
| default | Tradability | 3072.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.013 vs 1.5/2.5 → ✅
- Win Rate: 0.946 vs 0.5/0.55 → ✅
- IC: 0.446 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 62.857 vs 1.5/1.0 → ❌
- Tradability: 30.720 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json