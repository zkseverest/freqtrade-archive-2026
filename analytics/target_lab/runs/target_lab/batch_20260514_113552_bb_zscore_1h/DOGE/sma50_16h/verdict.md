# Target Lab Report: DOGE_sma50_16h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 68.888 | 1.5/2.5 | |
| default | Win Rate | 91.42% | 0.50/0.55 | |
| default | IC | 0.4196 | 0.02/0.04 | |
| default | Stability σ | 4.086 | 1.5/1.0 | |
| default | Tradability | 54.62% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 68.888 vs 1.5/2.5 → ✅
- Win Rate: 0.914 vs 0.5/0.55 → ✅
- IC: 0.420 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.086 vs 1.5/1.0 → ❌
- Tradability: 0.546 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json