# Target Lab Report: TON_ema20_8h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 50.736 | 1.5/2.5 | |
| default | Win Rate | 95.13% | 0.50/0.55 | |
| default | IC | 0.3870 | 0.02/0.04 | |
| default | Stability σ | 7.192 | 1.5/1.0 | |
| default | Tradability | 3641.07% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 50.736 vs 1.5/2.5 → ✅
- Win Rate: 0.951 vs 0.5/0.55 → ✅
- IC: 0.387 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.192 vs 1.5/1.0 → ❌
- Tradability: 36.411 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json