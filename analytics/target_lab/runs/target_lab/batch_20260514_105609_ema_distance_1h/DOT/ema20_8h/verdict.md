# Target Lab Report: DOT_ema20_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.074 | 1.5/2.5 | |
| default | Win Rate | 94.91% | 0.50/0.55 | |
| default | IC | 0.4406 | 0.02/0.04 | |
| default | Stability σ | 29.601 | 1.5/1.0 | |
| default | Tradability | 3253.58% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.074 vs 1.5/2.5 → ✅
- Win Rate: 0.949 vs 0.5/0.55 → ✅
- IC: 0.441 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 29.601 vs 1.5/1.0 → ❌
- Tradability: 32.536 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json