# Target Lab Report: POL_ema20_16h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.063 | 1.5/2.5 | |
| default | Win Rate | 96.82% | 0.50/0.55 | |
| default | IC | 0.1678 | 0.02/0.04 | |
| default | Stability σ | 3.946 | 1.5/1.0 | |
| default | Tradability | 2167.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.063 vs 1.5/2.5 → ✅
- Win Rate: 0.968 vs 0.5/0.55 → ✅
- IC: 0.168 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.946 vs 1.5/1.0 → ❌
- Tradability: 21.677 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json