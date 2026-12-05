# Target Lab Report: QTUM_sma20_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 66.115 | 1.5/2.5 | |
| default | Win Rate | 96.01% | 0.50/0.55 | |
| default | IC | -0.0168 | 0.02/0.04 | |
| default | Stability σ | 8.114 | 1.5/1.0 | |
| default | Tradability | 35.27% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 66.115 vs 1.5/2.5 → ✅
- Win Rate: 0.960 vs 0.5/0.55 → ✅
- IC: 0.017 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 8.114 vs 1.5/1.0 → ❌
- Tradability: 0.353 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json