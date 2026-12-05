# Target Lab Report: ETH_ema100_8h

**Pair:** ETH  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 34.479 | 1.5/2.5 | |
| default | Win Rate | 70.76% | 0.50/0.55 | |
| default | IC | 0.8056 | 0.02/0.04 | |
| default | Stability σ | 10.164 | 1.5/1.0 | |
| default | Tradability | 92.28% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 34.479 vs 1.5/2.5 → ✅
- Win Rate: 0.708 vs 0.5/0.55 → ✅
- IC: 0.806 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.164 vs 1.5/1.0 → ❌
- Tradability: 0.923 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json