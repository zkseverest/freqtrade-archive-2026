# Target Lab Report: XLM_ema50_36h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.967 | 1.5/2.5 | |
| default | Win Rate | 97.84% | 0.50/0.55 | |
| default | IC | 0.1997 | 0.02/0.04 | |
| default | Stability σ | 4.685 | 1.5/1.0 | |
| default | Tradability | 29.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.967 vs 1.5/2.5 → ✅
- Win Rate: 0.978 vs 0.5/0.55 → ✅
- IC: 0.200 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.685 vs 1.5/1.0 → ❌
- Tradability: 0.290 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json