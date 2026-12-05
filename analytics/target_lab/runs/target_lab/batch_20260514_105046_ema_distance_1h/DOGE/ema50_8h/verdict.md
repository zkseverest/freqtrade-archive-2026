# Target Lab Report: DOGE_ema50_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 42.584 | 1.5/2.5 | |
| default | Win Rate | 79.63% | 0.50/0.55 | |
| default | IC | 0.7114 | 0.02/0.04 | |
| default | Stability σ | 21.313 | 1.5/1.0 | |
| default | Tradability | 66.41% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 42.584 vs 1.5/2.5 → ✅
- Win Rate: 0.796 vs 0.5/0.55 → ✅
- IC: 0.711 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 21.313 vs 1.5/1.0 → ❌
- Tradability: 0.664 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json