# Target Lab Report: DOGE_ema20_16h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 62.281 | 1.5/2.5 | |
| default | Win Rate | 97.13% | 0.50/0.55 | |
| default | IC | 0.1902 | 0.02/0.04 | |
| default | Stability σ | 4.724 | 1.5/1.0 | |
| default | Tradability | 2088.69% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 62.281 vs 1.5/2.5 → ✅
- Win Rate: 0.971 vs 0.5/0.55 → ✅
- IC: 0.190 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.724 vs 1.5/1.0 → ❌
- Tradability: 20.887 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json