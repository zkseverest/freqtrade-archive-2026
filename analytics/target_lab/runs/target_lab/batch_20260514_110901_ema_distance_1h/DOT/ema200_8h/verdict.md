# Target Lab Report: DOT_ema200_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.708 | 1.5/2.5 | |
| default | Win Rate | 63.46% | 0.50/0.55 | |
| default | IC | 0.8908 | 0.02/0.04 | |
| default | Stability σ | 32.918 | 1.5/1.0 | |
| default | Tradability | 147.46% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.708 vs 1.5/2.5 → ✅
- Win Rate: 0.635 vs 0.5/0.55 → ✅
- IC: 0.891 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.918 vs 1.5/1.0 → ❌
- Tradability: 1.475 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json