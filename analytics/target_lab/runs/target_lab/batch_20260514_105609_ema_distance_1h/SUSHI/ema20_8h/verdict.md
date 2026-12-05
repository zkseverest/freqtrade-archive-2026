# Target Lab Report: SUSHI_ema20_8h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.085 | 1.5/2.5 | |
| default | Win Rate | 94.55% | 0.50/0.55 | |
| default | IC | 0.4113 | 0.02/0.04 | |
| default | Stability σ | 22.681 | 1.5/1.0 | |
| default | Tradability | 2604.78% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.085 vs 1.5/2.5 → ✅
- Win Rate: 0.945 vs 0.5/0.55 → ✅
- IC: 0.411 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 22.681 vs 1.5/1.0 → ❌
- Tradability: 26.048 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json