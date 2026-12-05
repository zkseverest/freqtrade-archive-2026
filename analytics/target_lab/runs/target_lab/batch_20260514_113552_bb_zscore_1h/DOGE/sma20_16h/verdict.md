# Target Lab Report: DOGE_sma20_16h

**Pair:** DOGE  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 77.346 | 1.5/2.5 | |
| default | Win Rate | 96.10% | 0.50/0.55 | |
| default | IC | 0.0230 | 0.02/0.04 | |
| default | Stability σ | 4.413 | 1.5/1.0 | |
| default | Tradability | 34.66% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 77.346 vs 1.5/2.5 → ✅
- Win Rate: 0.961 vs 0.5/0.55 → ✅
- IC: 0.023 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 4.413 vs 1.5/1.0 → ❌
- Tradability: 0.347 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json