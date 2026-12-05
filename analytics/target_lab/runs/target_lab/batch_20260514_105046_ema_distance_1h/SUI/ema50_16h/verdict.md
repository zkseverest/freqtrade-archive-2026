# Target Lab Report: SUI_ema50_16h

**Pair:** SUI  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.468 | 1.5/2.5 | |
| default | Win Rate | 90.55% | 0.50/0.55 | |
| default | IC | 0.4738 | 0.02/0.04 | |
| default | Stability σ | 5.558 | 1.5/1.0 | |
| default | Tradability | 48.14% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.468 vs 1.5/2.5 → ✅
- Win Rate: 0.906 vs 0.5/0.55 → ✅
- IC: 0.474 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.558 vs 1.5/1.0 → ❌
- Tradability: 0.481 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json