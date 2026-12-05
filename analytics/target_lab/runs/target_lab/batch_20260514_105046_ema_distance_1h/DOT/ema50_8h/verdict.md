# Target Lab Report: DOT_ema50_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 42.507 | 1.5/2.5 | |
| default | Win Rate | 81.32% | 0.50/0.55 | |
| default | IC | 0.7079 | 0.02/0.04 | |
| default | Stability σ | 29.177 | 1.5/1.0 | |
| default | Tradability | 70.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 42.507 vs 1.5/2.5 → ✅
- Win Rate: 0.813 vs 0.5/0.55 → ✅
- IC: 0.708 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 29.177 vs 1.5/1.0 → ❌
- Tradability: 0.703 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json