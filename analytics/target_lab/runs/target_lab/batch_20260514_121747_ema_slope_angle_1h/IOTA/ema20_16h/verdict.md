# Target Lab Report: IOTA_ema20_16h

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 55.720 | 1.5/2.5 | |
| default | Win Rate | 86.81% | 0.50/0.55 | |
| default | IC | 0.5405 | 0.02/0.04 | |
| default | Stability σ | 5.041 | 1.5/1.0 | |
| default | Tradability | 59.21% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 55.720 vs 1.5/2.5 → ✅
- Win Rate: 0.868 vs 0.5/0.55 → ✅
- IC: 0.540 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.041 vs 1.5/1.0 → ❌
- Tradability: 0.592 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json