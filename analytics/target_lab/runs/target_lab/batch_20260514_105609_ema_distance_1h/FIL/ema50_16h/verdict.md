# Target Lab Report: FIL_ema50_16h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 45.652 | 1.5/2.5 | |
| default | Win Rate | 92.65% | 0.50/0.55 | |
| default | IC | 0.4517 | 0.02/0.04 | |
| default | Stability σ | 12.922 | 1.5/1.0 | |
| default | Tradability | 3415.26% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 45.652 vs 1.5/2.5 → ✅
- Win Rate: 0.926 vs 0.5/0.55 → ✅
- IC: 0.452 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 12.922 vs 1.5/1.0 → ❌
- Tradability: 34.153 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json