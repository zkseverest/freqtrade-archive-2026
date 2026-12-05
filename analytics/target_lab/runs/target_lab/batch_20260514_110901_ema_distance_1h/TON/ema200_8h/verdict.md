# Target Lab Report: TON_ema200_8h

**Pair:** TON  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 22.200 | 1.5/2.5 | |
| default | Win Rate | 63.13% | 0.50/0.55 | |
| default | IC | 0.8919 | 0.02/0.04 | |
| default | Stability σ | 23.404 | 1.5/1.0 | |
| default | Tradability | 139.26% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 22.200 vs 1.5/2.5 → ✅
- Win Rate: 0.631 vs 0.5/0.55 → ✅
- IC: 0.892 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.404 vs 1.5/1.0 → ❌
- Tradability: 1.393 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json