# Target Lab Report: QTUM_ema100_8h_a30

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 29.880 | 1.5/2.5 | |
| default | Win Rate | 65.98% | 0.50/0.55 | |
| default | IC | 0.8183 | 0.02/0.04 | |
| default | Stability σ | 27.317 | 1.5/1.0 | |
| default | Tradability | 58.62% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 29.880 vs 1.5/2.5 → ✅
- Win Rate: 0.660 vs 0.5/0.55 → ✅
- IC: 0.818 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 27.317 vs 1.5/1.0 → ❌
- Tradability: 0.586 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json