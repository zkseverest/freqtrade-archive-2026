# Target Lab Report: ADA_sma20_16h

**Pair:** ADA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 60.735 | 1.5/2.5 | |
| default | Win Rate | 95.73% | 0.50/0.55 | |
| default | IC | -0.0207 | 0.02/0.04 | |
| default | Stability σ | 11.657 | 1.5/1.0 | |
| default | Tradability | 34.81% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 60.735 vs 1.5/2.5 → ✅
- Win Rate: 0.957 vs 0.5/0.55 → ✅
- IC: 0.021 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 11.657 vs 1.5/1.0 → ❌
- Tradability: 0.348 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json