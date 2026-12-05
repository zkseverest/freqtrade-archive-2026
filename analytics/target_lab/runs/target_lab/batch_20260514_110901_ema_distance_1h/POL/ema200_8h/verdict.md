# Target Lab Report: POL_ema200_8h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.585 | 1.5/2.5 | |
| default | Win Rate | 62.77% | 0.50/0.55 | |
| default | IC | 0.8883 | 0.02/0.04 | |
| default | Stability σ | 11.289 | 1.5/1.0 | |
| default | Tradability | 150.92% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.585 vs 1.5/2.5 → ✅
- Win Rate: 0.628 vs 0.5/0.55 → ✅
- IC: 0.888 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.289 vs 1.5/1.0 → ❌
- Tradability: 1.509 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json