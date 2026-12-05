# Target Lab Report: DOT_ema100_8h

**Pair:** DOT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 20.249 | 1.5/2.5 | |
| default | Win Rate | 60.78% | 0.50/0.55 | |
| default | IC | 0.8522 | 0.02/0.04 | |
| default | Stability σ | 24.562 | 1.5/1.0 | |
| default | Tradability | 58.25% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 20.249 vs 1.5/2.5 → ✅
- Win Rate: 0.608 vs 0.5/0.55 → ✅
- IC: 0.852 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 24.562 vs 1.5/1.0 → ❌
- Tradability: 0.583 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json