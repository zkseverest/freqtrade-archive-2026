# Target Lab Report: DOGE_ema50_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.096 | 1.5/2.5 | |
| default | Win Rate | 81.05% | 0.50/0.55 | |
| default | IC | 0.6933 | 0.02/0.04 | |
| default | Stability σ | 19.939 | 1.5/1.0 | |
| default | Tradability | 5068.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.096 vs 1.5/2.5 → ✅
- Win Rate: 0.811 vs 0.5/0.55 → ✅
- IC: 0.693 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 19.939 vs 1.5/1.0 → ❌
- Tradability: 50.685 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json