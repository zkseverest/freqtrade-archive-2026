# Target Lab Report: ARPA_ema50_16h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.471 | 1.5/2.5 | |
| default | Win Rate | 89.79% | 0.50/0.55 | |
| default | IC | 0.4537 | 0.02/0.04 | |
| default | Stability σ | 8.097 | 1.5/1.0 | |
| default | Tradability | 43.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.471 vs 1.5/2.5 → ✅
- Win Rate: 0.898 vs 0.5/0.55 → ✅
- IC: 0.454 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.097 vs 1.5/1.0 → ❌
- Tradability: 0.430 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json