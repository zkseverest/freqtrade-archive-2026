# Target Lab Report: BNB_ema50_8h

**Pair:** BNB  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.005 | 1.5/2.5 | |
| default | Win Rate | 80.37% | 0.50/0.55 | |
| default | IC | 0.6845 | 0.02/0.04 | |
| default | Stability σ | 3.856 | 1.5/1.0 | |
| default | Tradability | 61.98% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.005 vs 1.5/2.5 → ✅
- Win Rate: 0.804 vs 0.5/0.55 → ✅
- IC: 0.685 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.856 vs 1.5/1.0 → ❌
- Tradability: 0.620 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json