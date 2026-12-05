# Target Lab Report: BNB_sma20_8h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 64.440 | 1.5/2.5 | |
| default | Win Rate | 93.07% | 0.50/0.55 | |
| default | IC | 0.3015 | 0.02/0.04 | |
| default | Stability σ | 9.404 | 1.5/1.0 | |
| default | Tradability | 48.61% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 64.440 vs 1.5/2.5 → ✅
- Win Rate: 0.931 vs 0.5/0.55 → ✅
- IC: 0.301 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.404 vs 1.5/1.0 → ❌
- Tradability: 0.486 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json