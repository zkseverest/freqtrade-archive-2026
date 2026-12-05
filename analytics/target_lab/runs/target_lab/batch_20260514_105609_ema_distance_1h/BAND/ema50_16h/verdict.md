# Target Lab Report: BAND_ema50_16h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.726 | 1.5/2.5 | |
| default | Win Rate | 93.10% | 0.50/0.55 | |
| default | IC | 0.4925 | 0.02/0.04 | |
| default | Stability σ | 8.169 | 1.5/1.0 | |
| default | Tradability | 3333.21% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.726 vs 1.5/2.5 → ✅
- Win Rate: 0.931 vs 0.5/0.55 → ✅
- IC: 0.493 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.169 vs 1.5/1.0 → ❌
- Tradability: 33.332 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json