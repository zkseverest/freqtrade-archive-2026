# Target Lab Report: 1000SHIB_sma100_8h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.815 | 1.5/2.5 | |
| default | Win Rate | 68.65% | 0.50/0.55 | |
| default | IC | 0.8120 | 0.02/0.04 | |
| default | Stability σ | 4.542 | 1.5/1.0 | |
| default | Tradability | 109.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.815 vs 1.5/2.5 → ✅
- Win Rate: 0.686 vs 0.5/0.55 → ✅
- IC: 0.812 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.542 vs 1.5/1.0 → ❌
- Tradability: 1.090 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json