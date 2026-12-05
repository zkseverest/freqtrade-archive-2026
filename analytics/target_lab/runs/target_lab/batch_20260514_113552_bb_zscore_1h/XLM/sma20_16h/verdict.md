# Target Lab Report: XLM_sma20_16h

**Pair:** XLM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 69.870 | 1.5/2.5 | |
| default | Win Rate | 95.30% | 0.50/0.55 | |
| default | IC | 0.0007 | 0.02/0.04 | |
| default | Stability σ | 4.114 | 1.5/1.0 | |
| default | Tradability | 34.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 69.870 vs 1.5/2.5 → ✅
- Win Rate: 0.953 vs 0.5/0.55 → ✅
- IC: 0.001 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 4.114 vs 1.5/1.0 → ❌
- Tradability: 0.344 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json