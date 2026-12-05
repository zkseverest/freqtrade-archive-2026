# Target Lab Report: XLM_sma100_8h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 31.890 | 1.5/2.5 | |
| default | Win Rate | 67.80% | 0.50/0.55 | |
| default | IC | 0.8151 | 0.02/0.04 | |
| default | Stability σ | 54.273 | 1.5/1.0 | |
| default | Tradability | 113.83% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 31.890 vs 1.5/2.5 → ✅
- Win Rate: 0.678 vs 0.5/0.55 → ✅
- IC: 0.815 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 54.273 vs 1.5/1.0 → ❌
- Tradability: 1.138 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json