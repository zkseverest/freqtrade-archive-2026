# Target Lab Report: QTUM_ema100_16h

**Pair:** QTUM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 44.848 | 1.5/2.5 | |
| default | Win Rate | 83.30% | 0.50/0.55 | |
| default | IC | 0.6124 | 0.02/0.04 | |
| default | Stability σ | 5.332 | 1.5/1.0 | |
| default | Tradability | 64.41% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 44.848 vs 1.5/2.5 → ✅
- Win Rate: 0.833 vs 0.5/0.55 → ✅
- IC: 0.612 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 5.332 vs 1.5/1.0 → ❌
- Tradability: 0.644 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json