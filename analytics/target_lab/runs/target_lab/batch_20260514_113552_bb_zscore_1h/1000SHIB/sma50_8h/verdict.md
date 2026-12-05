# Target Lab Report: 1000SHIB_sma50_8h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.717 | 1.5/2.5 | |
| default | Win Rate | 78.64% | 0.50/0.55 | |
| default | IC | 0.6672 | 0.02/0.04 | |
| default | Stability σ | 19.162 | 1.5/1.0 | |
| default | Tradability | 77.90% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.717 vs 1.5/2.5 → ✅
- Win Rate: 0.786 vs 0.5/0.55 → ✅
- IC: 0.667 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.162 vs 1.5/1.0 → ❌
- Tradability: 0.779 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json