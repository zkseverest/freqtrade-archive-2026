# Target Lab Report: BAND_ema50_36h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.430 | 1.5/2.5 | |
| default | Win Rate | 97.55% | 0.50/0.55 | |
| default | IC | 0.1599 | 0.02/0.04 | |
| default | Stability σ | 10.319 | 1.5/1.0 | |
| default | Tradability | 31.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.430 vs 1.5/2.5 → ✅
- Win Rate: 0.975 vs 0.5/0.55 → ✅
- IC: 0.160 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.319 vs 1.5/1.0 → ❌
- Tradability: 0.320 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json