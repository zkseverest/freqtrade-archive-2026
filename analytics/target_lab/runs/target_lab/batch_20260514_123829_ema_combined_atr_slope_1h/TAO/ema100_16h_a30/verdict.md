# Target Lab Report: TAO_ema100_16h_a30

**Pair:** TAO  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.862 | 1.5/2.5 | |
| default | Win Rate | 74.32% | 0.50/0.55 | |
| default | IC | 0.7217 | 0.02/0.04 | |
| default | Stability σ | 3.535 | 1.5/1.0 | |
| default | Tradability | 60.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.862 vs 1.5/2.5 → ✅
- Win Rate: 0.743 vs 0.5/0.55 → ✅
- IC: 0.722 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.535 vs 1.5/1.0 → ❌
- Tradability: 0.600 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json