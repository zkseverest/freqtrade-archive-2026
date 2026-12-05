# Target Lab Report: SUSHI_ema50_16h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.125 | 1.5/2.5 | |
| default | Win Rate | 92.49% | 0.50/0.55 | |
| default | IC | 0.4413 | 0.02/0.04 | |
| default | Stability σ | 5.464 | 1.5/1.0 | |
| default | Tradability | 2918.93% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.125 vs 1.5/2.5 → ✅
- Win Rate: 0.925 vs 0.5/0.55 → ✅
- IC: 0.441 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.464 vs 1.5/1.0 → ❌
- Tradability: 29.189 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json