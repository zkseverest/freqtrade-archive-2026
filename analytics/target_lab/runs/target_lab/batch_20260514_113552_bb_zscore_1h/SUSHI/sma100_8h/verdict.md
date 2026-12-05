# Target Lab Report: SUSHI_sma100_8h

**Pair:** SUSHI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.029 | 1.5/2.5 | |
| default | Win Rate | 67.76% | 0.50/0.55 | |
| default | IC | 0.7953 | 0.02/0.04 | |
| default | Stability σ | 5.001 | 1.5/1.0 | |
| default | Tradability | 109.78% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.029 vs 1.5/2.5 → ✅
- Win Rate: 0.678 vs 0.5/0.55 → ✅
- IC: 0.795 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.001 vs 1.5/1.0 → ❌
- Tradability: 1.098 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json