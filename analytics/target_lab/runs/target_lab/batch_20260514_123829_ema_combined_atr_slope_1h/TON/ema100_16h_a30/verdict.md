# Target Lab Report: TON_ema100_16h_a30

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.331 | 1.5/2.5 | |
| default | Win Rate | 72.96% | 0.50/0.55 | |
| default | IC | 0.7269 | 0.02/0.04 | |
| default | Stability σ | 5.511 | 1.5/1.0 | |
| default | Tradability | 57.03% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.331 vs 1.5/2.5 → ✅
- Win Rate: 0.730 vs 0.5/0.55 → ✅
- IC: 0.727 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.511 vs 1.5/1.0 → ❌
- Tradability: 0.570 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json