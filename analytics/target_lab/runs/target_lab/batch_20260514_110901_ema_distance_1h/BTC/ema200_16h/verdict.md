# Target Lab Report: BTC_ema200_16h

**Pair:** BTC  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 36.716 | 1.5/2.5 | |
| default | Win Rate | 71.57% | 0.50/0.55 | |
| default | IC | 0.7942 | 0.02/0.04 | |
| default | Stability σ | 1.587 | 1.5/1.0 | |
| default | Tradability | 92.38% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 36.716 vs 1.5/2.5 → ✅
- Win Rate: 0.716 vs 0.5/0.55 → ✅
- IC: 0.794 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.587 vs 1.5/1.0 → ❌
- Tradability: 0.924 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json