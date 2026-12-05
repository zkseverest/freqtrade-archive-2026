# Target Lab Report: XRP_ema20_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.445 | 1.5/2.5 | |
| default | Win Rate | 95.63% | 0.50/0.55 | |
| default | IC | 0.4330 | 0.02/0.04 | |
| default | Stability σ | 18.828 | 1.5/1.0 | |
| default | Tradability | 3416.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.445 vs 1.5/2.5 → ✅
- Win Rate: 0.956 vs 0.5/0.55 → ✅
- IC: 0.433 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 18.828 vs 1.5/1.0 → ❌
- Tradability: 34.164 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json