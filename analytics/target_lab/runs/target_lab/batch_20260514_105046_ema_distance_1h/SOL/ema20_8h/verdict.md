# Target Lab Report: SOL_ema20_8h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 59.881 | 1.5/2.5 | |
| default | Win Rate | 93.08% | 0.50/0.55 | |
| default | IC | 0.4385 | 0.02/0.04 | |
| default | Stability σ | 15.433 | 1.5/1.0 | |
| default | Tradability | 43.19% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 59.881 vs 1.5/2.5 → ✅
- Win Rate: 0.931 vs 0.5/0.55 → ✅
- IC: 0.439 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 15.433 vs 1.5/1.0 → ❌
- Tradability: 0.432 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json