# Target Lab Report: XRP_ema100_16h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.475 | 1.5/2.5 | |
| default | Win Rate | 82.49% | 0.50/0.55 | |
| default | IC | 0.6574 | 0.02/0.04 | |
| default | Stability σ | 4.151 | 1.5/1.0 | |
| default | Tradability | 62.56% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.475 vs 1.5/2.5 → ✅
- Win Rate: 0.825 vs 0.5/0.55 → ✅
- IC: 0.657 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.151 vs 1.5/1.0 → ❌
- Tradability: 0.626 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json