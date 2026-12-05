# Target Lab Report: XRP_ema20_8h

**Pair:** XRP  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.429 | 1.5/2.5 | |
| default | Win Rate | 78.53% | 0.50/0.55 | |
| default | IC | 0.6763 | 0.02/0.04 | |
| default | Stability σ | 24.268 | 1.5/1.0 | |
| default | Tradability | 56.80% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.429 vs 1.5/2.5 → ✅
- Win Rate: 0.785 vs 0.5/0.55 → ✅
- IC: 0.676 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 24.268 vs 1.5/1.0 → ❌
- Tradability: 0.568 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json