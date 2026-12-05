# Target Lab Report: LTC_ema20_8h

**Pair:** LTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.953 | 1.5/2.5 | |
| default | Win Rate | 94.89% | 0.50/0.55 | |
| default | IC | 0.3958 | 0.02/0.04 | |
| default | Stability σ | 32.456 | 1.5/1.0 | |
| default | Tradability | 3419.65% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.953 vs 1.5/2.5 → ✅
- Win Rate: 0.949 vs 0.5/0.55 → ✅
- IC: 0.396 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.456 vs 1.5/1.0 → ❌
- Tradability: 34.197 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json