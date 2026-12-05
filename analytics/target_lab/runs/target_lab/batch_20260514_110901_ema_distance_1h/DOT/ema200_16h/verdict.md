# Target Lab Report: DOT_ema200_16h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.955 | 1.5/2.5 | |
| default | Win Rate | 71.43% | 0.50/0.55 | |
| default | IC | 0.7963 | 0.02/0.04 | |
| default | Stability σ | 5.165 | 1.5/1.0 | |
| default | Tradability | 101.33% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.955 vs 1.5/2.5 → ✅
- Win Rate: 0.714 vs 0.5/0.55 → ✅
- IC: 0.796 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.165 vs 1.5/1.0 → ❌
- Tradability: 1.013 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json