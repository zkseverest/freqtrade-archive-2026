# Target Lab Report: POL_sma20_16h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 75.722 | 1.5/2.5 | |
| default | Win Rate | 95.25% | 0.50/0.55 | |
| default | IC | -0.0032 | 0.02/0.04 | |
| default | Stability σ | 4.124 | 1.5/1.0 | |
| default | Tradability | 33.85% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 75.722 vs 1.5/2.5 → ✅
- Win Rate: 0.952 vs 0.5/0.55 → ✅
- IC: 0.003 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 4.124 vs 1.5/1.0 → ❌
- Tradability: 0.338 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json