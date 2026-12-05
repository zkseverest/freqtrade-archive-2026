# Target Lab Report: IOTA_ema100_16h_a30

**Pair:** IOTA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.211 | 1.5/2.5 | |
| default | Win Rate | 73.84% | 0.50/0.55 | |
| default | IC | 0.6966 | 0.02/0.04 | |
| default | Stability σ | 5.611 | 1.5/1.0 | |
| default | Tradability | 59.21% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.211 vs 1.5/2.5 → ✅
- Win Rate: 0.738 vs 0.5/0.55 → ✅
- IC: 0.697 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.611 vs 1.5/1.0 → ❌
- Tradability: 0.592 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json