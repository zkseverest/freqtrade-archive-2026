# Target Lab Report: IOTA_ema100_8h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.906 | 1.5/2.5 | |
| default | Win Rate | 72.50% | 0.50/0.55 | |
| default | IC | 0.7973 | 0.02/0.04 | |
| default | Stability σ | 3.984 | 1.5/1.0 | |
| default | Tradability | 93.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.906 vs 1.5/2.5 → ✅
- Win Rate: 0.725 vs 0.5/0.55 → ✅
- IC: 0.797 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.984 vs 1.5/1.0 → ❌
- Tradability: 0.932 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json