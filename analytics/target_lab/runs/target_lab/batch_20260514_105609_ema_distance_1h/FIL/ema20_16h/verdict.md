# Target Lab Report: FIL_ema20_16h

**Pair:** FIL  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.510 | 1.5/2.5 | |
| default | Win Rate | 97.24% | 0.50/0.55 | |
| default | IC | 0.1736 | 0.02/0.04 | |
| default | Stability σ | 12.651 | 1.5/1.0 | |
| default | Tradability | 2080.56% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.510 vs 1.5/2.5 → ✅
- Win Rate: 0.972 vs 0.5/0.55 → ✅
- IC: 0.174 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 12.651 vs 1.5/1.0 → ❌
- Tradability: 20.806 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json