# Target Lab Report: IOTA_ema20_16h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.640 | 1.5/2.5 | |
| default | Win Rate | 97.05% | 0.50/0.55 | |
| default | IC | 0.2002 | 0.02/0.04 | |
| default | Stability σ | 5.943 | 1.5/1.0 | |
| default | Tradability | 1923.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.640 vs 1.5/2.5 → ✅
- Win Rate: 0.971 vs 0.5/0.55 → ✅
- IC: 0.200 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.943 vs 1.5/1.0 → ❌
- Tradability: 19.232 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json