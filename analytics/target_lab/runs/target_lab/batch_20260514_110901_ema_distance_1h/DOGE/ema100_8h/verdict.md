# Target Lab Report: DOGE_ema100_8h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.280 | 1.5/2.5 | |
| default | Win Rate | 70.87% | 0.50/0.55 | |
| default | IC | 0.8058 | 0.02/0.04 | |
| default | Stability σ | 4.841 | 1.5/1.0 | |
| default | Tradability | 96.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.280 vs 1.5/2.5 → ✅
- Win Rate: 0.709 vs 0.5/0.55 → ✅
- IC: 0.806 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.841 vs 1.5/1.0 → ❌
- Tradability: 0.960 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json