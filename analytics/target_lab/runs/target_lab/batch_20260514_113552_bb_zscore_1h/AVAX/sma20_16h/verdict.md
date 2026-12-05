# Target Lab Report: AVAX_sma20_16h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 79.277 | 1.5/2.5 | |
| default | Win Rate | 95.78% | 0.50/0.55 | |
| default | IC | 0.0217 | 0.02/0.04 | |
| default | Stability σ | 5.267 | 1.5/1.0 | |
| default | Tradability | 35.79% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 79.277 vs 1.5/2.5 → ✅
- Win Rate: 0.958 vs 0.5/0.55 → ✅
- IC: 0.022 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 5.267 vs 1.5/1.0 → ❌
- Tradability: 0.358 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json