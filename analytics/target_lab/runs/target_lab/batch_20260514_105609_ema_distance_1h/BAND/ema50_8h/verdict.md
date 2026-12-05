# Target Lab Report: BAND_ema50_8h

**Pair:** BAND  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.405 | 1.5/2.5 | |
| default | Win Rate | 81.96% | 0.50/0.55 | |
| default | IC | 0.7025 | 0.02/0.04 | |
| default | Stability σ | 33.380 | 1.5/1.0 | |
| default | Tradability | 4868.94% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.405 vs 1.5/2.5 → ✅
- Win Rate: 0.820 vs 0.5/0.55 → ✅
- IC: 0.703 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 33.380 vs 1.5/1.0 → ❌
- Tradability: 48.689 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json