# Target Lab Report: TAO_ema20_8h

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.027 | 1.5/2.5 | |
| default | Win Rate | 95.40% | 0.50/0.55 | |
| default | IC | 0.4452 | 0.02/0.04 | |
| default | Stability σ | 41.285 | 1.5/1.0 | |
| default | Tradability | 2415.46% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.027 vs 1.5/2.5 → ✅
- Win Rate: 0.954 vs 0.5/0.55 → ✅
- IC: 0.445 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 41.285 vs 1.5/1.0 → ❌
- Tradability: 24.155 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json