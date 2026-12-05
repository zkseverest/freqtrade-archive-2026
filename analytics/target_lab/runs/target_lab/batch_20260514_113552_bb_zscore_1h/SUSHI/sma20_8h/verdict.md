# Target Lab Report: SUSHI_sma20_8h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.679 | 1.5/2.5 | |
| default | Win Rate | 93.48% | 0.50/0.55 | |
| default | IC | 0.2979 | 0.02/0.04 | |
| default | Stability σ | 28.045 | 1.5/1.0 | |
| default | Tradability | 50.39% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.679 vs 1.5/2.5 → ✅
- Win Rate: 0.935 vs 0.5/0.55 → ✅
- IC: 0.298 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 28.045 vs 1.5/1.0 → ❌
- Tradability: 0.504 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json