# Target Lab Report: AVAX_sma50_8h

**Pair:** AVAX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.704 | 1.5/2.5 | |
| default | Win Rate | 79.24% | 0.50/0.55 | |
| default | IC | 0.6751 | 0.02/0.04 | |
| default | Stability σ | 9.906 | 1.5/1.0 | |
| default | Tradability | 81.93% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.704 vs 1.5/2.5 → ✅
- Win Rate: 0.792 vs 0.5/0.55 → ✅
- IC: 0.675 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.906 vs 1.5/1.0 → ❌
- Tradability: 0.819 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json