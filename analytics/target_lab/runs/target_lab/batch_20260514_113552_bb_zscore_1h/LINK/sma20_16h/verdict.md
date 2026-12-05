# Target Lab Report: LINK_sma20_16h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 78.043 | 1.5/2.5 | |
| default | Win Rate | 95.86% | 0.50/0.55 | |
| default | IC | -0.0057 | 0.02/0.04 | |
| default | Stability σ | 5.122 | 1.5/1.0 | |
| default | Tradability | 36.16% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 78.043 vs 1.5/2.5 → ✅
- Win Rate: 0.959 vs 0.5/0.55 → ✅
- IC: 0.006 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 5.122 vs 1.5/1.0 → ❌
- Tradability: 0.362 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json