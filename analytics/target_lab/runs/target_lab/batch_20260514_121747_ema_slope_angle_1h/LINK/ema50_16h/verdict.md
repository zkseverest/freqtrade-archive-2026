# Target Lab Report: LINK_ema50_16h

**Pair:** LINK  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.666 | 1.5/2.5 | |
| default | Win Rate | 74.74% | 0.50/0.55 | |
| default | IC | 0.7047 | 0.02/0.04 | |
| default | Stability σ | 4.714 | 1.5/1.0 | |
| default | Tradability | 61.76% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.666 vs 1.5/2.5 → ✅
- Win Rate: 0.747 vs 0.5/0.55 → ✅
- IC: 0.705 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.714 vs 1.5/1.0 → ❌
- Tradability: 0.618 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json