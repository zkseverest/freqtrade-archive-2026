# Target Lab Report: TON_ema200_16h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 32.292 | 1.5/2.5 | |
| default | Win Rate | 70.51% | 0.50/0.55 | |
| default | IC | 0.8070 | 0.02/0.04 | |
| default | Stability σ | 5.143 | 1.5/1.0 | |
| default | Tradability | 96.24% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 32.292 vs 1.5/2.5 → ✅
- Win Rate: 0.705 vs 0.5/0.55 → ✅
- IC: 0.807 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.143 vs 1.5/1.0 → ❌
- Tradability: 0.962 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json