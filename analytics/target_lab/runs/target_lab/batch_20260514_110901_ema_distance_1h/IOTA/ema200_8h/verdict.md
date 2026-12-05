# Target Lab Report: IOTA_ema200_8h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 23.977 | 1.5/2.5 | |
| default | Win Rate | 63.57% | 0.50/0.55 | |
| default | IC | 0.8742 | 0.02/0.04 | |
| default | Stability σ | 38.946 | 1.5/1.0 | |
| default | Tradability | 135.88% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 23.977 vs 1.5/2.5 → ✅
- Win Rate: 0.636 vs 0.5/0.55 → ✅
- IC: 0.874 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 38.946 vs 1.5/1.0 → ❌
- Tradability: 1.359 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json