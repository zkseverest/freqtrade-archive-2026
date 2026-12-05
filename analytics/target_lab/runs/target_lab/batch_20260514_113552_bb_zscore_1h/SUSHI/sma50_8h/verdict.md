# Target Lab Report: SUSHI_sma50_8h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.624 | 1.5/2.5 | |
| default | Win Rate | 77.72% | 0.50/0.55 | |
| default | IC | 0.6429 | 0.02/0.04 | |
| default | Stability σ | 8.288 | 1.5/1.0 | |
| default | Tradability | 76.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.624 vs 1.5/2.5 → ✅
- Win Rate: 0.777 vs 0.5/0.55 → ✅
- IC: 0.643 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.288 vs 1.5/1.0 → ❌
- Tradability: 0.768 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json