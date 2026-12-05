# Target Lab Report: BAND_ema100_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 19.534 | 1.5/2.5 | |
| default | Win Rate | 61.48% | 0.50/0.55 | |
| default | IC | 0.8582 | 0.02/0.04 | |
| default | Stability σ | 27.821 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 19.534 vs 1.5/2.5 → ✅
- Win Rate: 0.615 vs 0.5/0.55 → ✅
- IC: 0.858 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.821 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json