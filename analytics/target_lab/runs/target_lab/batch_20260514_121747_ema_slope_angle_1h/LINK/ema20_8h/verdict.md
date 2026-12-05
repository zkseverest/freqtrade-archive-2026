# Target Lab Report: LINK_ema20_8h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.372 | 1.5/2.5 | |
| default | Win Rate | 78.77% | 0.50/0.55 | |
| default | IC | 0.6649 | 0.02/0.04 | |
| default | Stability σ | 10.621 | 1.5/1.0 | |
| default | Tradability | 60.16% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.372 vs 1.5/2.5 → ✅
- Win Rate: 0.788 vs 0.5/0.55 → ✅
- IC: 0.665 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.621 vs 1.5/1.0 → ❌
- Tradability: 0.602 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json