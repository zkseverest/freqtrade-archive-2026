# Target Lab Report: TRX_ema100_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 49.414 | 1.5/2.5 | |
| default | Win Rate | 82.32% | 0.50/0.55 | |
| default | IC | 0.6429 | 0.02/0.04 | |
| default | Stability σ | 2.279 | 1.5/1.0 | |
| default | Tradability | 63.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 49.414 vs 1.5/2.5 → ✅
- Win Rate: 0.823 vs 0.5/0.55 → ✅
- IC: 0.643 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.279 vs 1.5/1.0 → ❌
- Tradability: 0.637 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json