# Target Lab Report: BAND_ema20_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 53.346 | 1.5/2.5 | |
| default | Win Rate | 94.16% | 0.50/0.55 | |
| default | IC | 0.4508 | 0.02/0.04 | |
| default | Stability σ | 35.673 | 1.5/1.0 | |
| default | Tradability | 43.43% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 53.346 vs 1.5/2.5 → ✅
- Win Rate: 0.942 vs 0.5/0.55 → ✅
- IC: 0.451 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 35.673 vs 1.5/1.0 → ❌
- Tradability: 0.434 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json