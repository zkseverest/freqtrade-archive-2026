# Target Lab Report: ARPA_ema20_8h

**Pair:** ARPA  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.864 | 1.5/2.5 | |
| default | Win Rate | 94.88% | 0.50/0.55 | |
| default | IC | 0.4041 | 0.02/0.04 | |
| default | Stability σ | 54.611 | 1.5/1.0 | |
| default | Tradability | 2718.69% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.864 vs 1.5/2.5 → ✅
- Win Rate: 0.949 vs 0.5/0.55 → ✅
- IC: 0.404 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 54.611 vs 1.5/1.0 → ❌
- Tradability: 27.187 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json