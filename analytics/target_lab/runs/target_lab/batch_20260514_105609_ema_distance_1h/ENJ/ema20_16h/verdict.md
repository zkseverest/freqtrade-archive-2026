# Target Lab Report: ENJ_ema20_16h

**Pair:** ENJ  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.978 | 1.5/2.5 | |
| default | Win Rate | 97.28% | 0.50/0.55 | |
| default | IC | 0.1721 | 0.02/0.04 | |
| default | Stability σ | 7.449 | 1.5/1.0 | |
| default | Tradability | 1956.99% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.978 vs 1.5/2.5 → ✅
- Win Rate: 0.973 vs 0.5/0.55 → ✅
- IC: 0.172 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.449 vs 1.5/1.0 → ❌
- Tradability: 19.570 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json