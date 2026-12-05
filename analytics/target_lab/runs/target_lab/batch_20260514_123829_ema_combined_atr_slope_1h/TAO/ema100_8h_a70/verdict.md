# Target Lab Report: TAO_ema100_8h_a70

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.496 | 1.5/2.5 | |
| default | Win Rate | 67.45% | 0.50/0.55 | |
| default | IC | 0.8295 | 0.02/0.04 | |
| default | Stability σ | 89.608 | 1.5/1.0 | |
| default | Tradability | 58.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.496 vs 1.5/2.5 → ✅
- Win Rate: 0.675 vs 0.5/0.55 → ✅
- IC: 0.830 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 89.608 vs 1.5/1.0 → ❌
- Tradability: 0.584 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json