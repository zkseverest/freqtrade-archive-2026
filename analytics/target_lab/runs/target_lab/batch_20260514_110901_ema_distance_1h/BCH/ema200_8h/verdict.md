# Target Lab Report: BCH_ema200_8h

**Pair:** BCH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 27.343 | 1.5/2.5 | |
| default | Win Rate | 65.95% | 0.50/0.55 | |
| default | IC | 0.8622 | 0.02/0.04 | |
| default | Stability σ | 15.942 | 1.5/1.0 | |
| default | Tradability | 114.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 27.343 vs 1.5/2.5 → ✅
- Win Rate: 0.660 vs 0.5/0.55 → ✅
- IC: 0.862 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 15.942 vs 1.5/1.0 → ❌
- Tradability: 1.140 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json