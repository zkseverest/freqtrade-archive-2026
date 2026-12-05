# Target Lab Report: SOL_ema20_16h

**Pair:** SOL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.133 | 1.5/2.5 | |
| default | Win Rate | 97.48% | 0.50/0.55 | |
| default | IC | 0.1845 | 0.02/0.04 | |
| default | Stability σ | 5.058 | 1.5/1.0 | |
| default | Tradability | 2335.50% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.133 vs 1.5/2.5 → ✅
- Win Rate: 0.975 vs 0.5/0.55 → ✅
- IC: 0.184 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.058 vs 1.5/1.0 → ❌
- Tradability: 23.355 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json