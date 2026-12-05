# Target Lab Report: XRP_ema50_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.025 | 1.5/2.5 | |
| default | Win Rate | 80.64% | 0.50/0.55 | |
| default | IC | 0.6995 | 0.02/0.04 | |
| default | Stability σ | 2.226 | 1.5/1.0 | |
| default | Tradability | 63.55% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.025 vs 1.5/2.5 → ✅
- Win Rate: 0.806 vs 0.5/0.55 → ✅
- IC: 0.700 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.226 vs 1.5/1.0 → ❌
- Tradability: 0.635 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json