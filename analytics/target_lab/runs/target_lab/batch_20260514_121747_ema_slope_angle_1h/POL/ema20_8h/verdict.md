# Target Lab Report: POL_ema20_8h

**Pair:** POL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 42.331 | 1.5/2.5 | |
| default | Win Rate | 78.00% | 0.50/0.55 | |
| default | IC | 0.6560 | 0.02/0.04 | |
| default | Stability σ | 14.206 | 1.5/1.0 | |
| default | Tradability | 57.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 42.331 vs 1.5/2.5 → ✅
- Win Rate: 0.780 vs 0.5/0.55 → ✅
- IC: 0.656 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 14.206 vs 1.5/1.0 → ❌
- Tradability: 0.576 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json