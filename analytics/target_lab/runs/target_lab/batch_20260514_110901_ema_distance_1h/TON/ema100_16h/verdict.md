# Target Lab Report: TON_ema100_16h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.638 | 1.5/2.5 | |
| default | Win Rate | 82.64% | 0.50/0.55 | |
| default | IC | 0.6714 | 0.02/0.04 | |
| default | Stability σ | 5.064 | 1.5/1.0 | |
| default | Tradability | 64.61% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.638 vs 1.5/2.5 → ✅
- Win Rate: 0.826 vs 0.5/0.55 → ✅
- IC: 0.671 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.064 vs 1.5/1.0 → ❌
- Tradability: 0.646 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json