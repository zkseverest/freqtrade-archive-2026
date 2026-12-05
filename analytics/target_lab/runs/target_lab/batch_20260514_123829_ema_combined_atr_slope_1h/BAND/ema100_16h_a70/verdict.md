# Target Lab Report: BAND_ema100_16h_a70

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.461 | 1.5/2.5 | |
| default | Win Rate | 74.12% | 0.50/0.55 | |
| default | IC | 0.6883 | 0.02/0.04 | |
| default | Stability σ | 5.163 | 1.5/1.0 | |
| default | Tradability | 60.93% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.461 vs 1.5/2.5 → ✅
- Win Rate: 0.741 vs 0.5/0.55 → ✅
- IC: 0.688 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.163 vs 1.5/1.0 → ❌
- Tradability: 0.609 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json