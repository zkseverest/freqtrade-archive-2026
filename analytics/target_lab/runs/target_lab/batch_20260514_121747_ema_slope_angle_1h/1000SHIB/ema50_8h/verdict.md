# Target Lab Report: 1000SHIB_ema50_8h

**Pair:** 1000SHIB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.240 | 1.5/2.5 | |
| default | Win Rate | 67.03% | 0.50/0.55 | |
| default | IC | 0.8069 | 0.02/0.04 | |
| default | Stability σ | 13.388 | 1.5/1.0 | |
| default | Tradability | 58.92% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.240 vs 1.5/2.5 → ✅
- Win Rate: 0.670 vs 0.5/0.55 → ✅
- IC: 0.807 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 13.388 vs 1.5/1.0 → ❌
- Tradability: 0.589 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json