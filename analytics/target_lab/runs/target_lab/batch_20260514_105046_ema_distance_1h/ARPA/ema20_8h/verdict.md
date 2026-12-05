# Target Lab Report: ARPA_ema20_8h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.549 | 1.5/2.5 | |
| default | Win Rate | 94.10% | 0.50/0.55 | |
| default | IC | 0.3985 | 0.02/0.04 | |
| default | Stability σ | 43.850 | 1.5/1.0 | |
| default | Tradability | 38.53% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.549 vs 1.5/2.5 → ✅
- Win Rate: 0.941 vs 0.5/0.55 → ✅
- IC: 0.398 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 43.850 vs 1.5/1.0 → ❌
- Tradability: 0.385 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json