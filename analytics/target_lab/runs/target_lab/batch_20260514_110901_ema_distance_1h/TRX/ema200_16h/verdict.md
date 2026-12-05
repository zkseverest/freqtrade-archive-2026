# Target Lab Report: TRX_ema200_16h

**Pair:** TRX  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 37.250 | 1.5/2.5 | |
| default | Win Rate | 72.68% | 0.50/0.55 | |
| default | IC | 0.7716 | 0.02/0.04 | |
| default | Stability σ | 2.551 | 1.5/1.0 | |
| default | Tradability | 88.36% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 37.250 vs 1.5/2.5 → ✅
- Win Rate: 0.727 vs 0.5/0.55 → ✅
- IC: 0.772 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 2.551 vs 1.5/1.0 → ❌
- Tradability: 0.884 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json