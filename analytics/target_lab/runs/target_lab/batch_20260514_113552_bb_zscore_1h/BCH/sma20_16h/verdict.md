# Target Lab Report: BCH_sma20_16h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 72.901 | 1.5/2.5 | |
| default | Win Rate | 95.83% | 0.50/0.55 | |
| default | IC | -0.0363 | 0.02/0.04 | |
| default | Stability σ | 5.286 | 1.5/1.0 | |
| default | Tradability | 34.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 72.901 vs 1.5/2.5 → ✅
- Win Rate: 0.958 vs 0.5/0.55 → ✅
- IC: 0.036 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 5.286 vs 1.5/1.0 → ❌
- Tradability: 0.345 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json