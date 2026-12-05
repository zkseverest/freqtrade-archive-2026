# Target Lab Report: BAND_ema50_16h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.598 | 1.5/2.5 | |
| default | Win Rate | 91.49% | 0.50/0.55 | |
| default | IC | 0.5049 | 0.02/0.04 | |
| default | Stability σ | 7.552 | 1.5/1.0 | |
| default | Tradability | 49.09% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.598 vs 1.5/2.5 → ✅
- Win Rate: 0.915 vs 0.5/0.55 → ✅
- IC: 0.505 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.552 vs 1.5/1.0 → ❌
- Tradability: 0.491 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json