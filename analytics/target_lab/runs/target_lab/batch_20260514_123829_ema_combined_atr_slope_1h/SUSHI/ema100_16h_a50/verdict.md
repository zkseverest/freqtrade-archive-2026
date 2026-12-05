# Target Lab Report: SUSHI_ema100_16h_a50

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.416 | 1.5/2.5 | |
| default | Win Rate | 73.08% | 0.50/0.55 | |
| default | IC | 0.6632 | 0.02/0.04 | |
| default | Stability σ | 5.411 | 1.5/1.0 | |
| default | Tradability | 60.68% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.416 vs 1.5/2.5 → ✅
- Win Rate: 0.731 vs 0.5/0.55 → ✅
- IC: 0.663 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.411 vs 1.5/1.0 → ❌
- Tradability: 0.607 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json