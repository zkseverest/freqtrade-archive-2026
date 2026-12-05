# Target Lab Report: QTUM_ema100_16h_a30

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.242 | 1.5/2.5 | |
| default | Win Rate | 74.26% | 0.50/0.55 | |
| default | IC | 0.6711 | 0.02/0.04 | |
| default | Stability σ | 3.881 | 1.5/1.0 | |
| default | Tradability | 59.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.242 vs 1.5/2.5 → ✅
- Win Rate: 0.743 vs 0.5/0.55 → ✅
- IC: 0.671 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.881 vs 1.5/1.0 → ❌
- Tradability: 0.597 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json