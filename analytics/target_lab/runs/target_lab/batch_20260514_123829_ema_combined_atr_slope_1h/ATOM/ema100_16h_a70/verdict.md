# Target Lab Report: ATOM_ema100_16h_a70

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 48.001 | 1.5/2.5 | |
| default | Win Rate | 75.53% | 0.50/0.55 | |
| default | IC | 0.6303 | 0.02/0.04 | |
| default | Stability σ | 9.090 | 1.5/1.0 | |
| default | Tradability | 60.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 48.001 vs 1.5/2.5 → ✅
- Win Rate: 0.755 vs 0.5/0.55 → ✅
- IC: 0.630 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.090 vs 1.5/1.0 → ❌
- Tradability: 0.606 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json