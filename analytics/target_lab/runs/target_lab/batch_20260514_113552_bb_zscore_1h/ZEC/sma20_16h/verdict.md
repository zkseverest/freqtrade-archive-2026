# Target Lab Report: ZEC_sma20_16h

**Pair:** ZEC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.329 | 1.5/2.5 | |
| default | Win Rate | 95.82% | 0.50/0.55 | |
| default | IC | 0.0647 | 0.02/0.04 | |
| default | Stability σ | 3.035 | 1.5/1.0 | |
| default | Tradability | 34.80% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.329 vs 1.5/2.5 → ✅
- Win Rate: 0.958 vs 0.5/0.55 → ✅
- IC: 0.065 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.035 vs 1.5/1.0 → ❌
- Tradability: 0.348 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json