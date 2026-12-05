# Target Lab Report: ATOM_ema200_16h

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 35.183 | 1.5/2.5 | |
| default | Win Rate | 72.73% | 0.50/0.55 | |
| default | IC | 0.7488 | 0.02/0.04 | |
| default | Stability σ | 7.199 | 1.5/1.0 | |
| default | Tradability | 94.86% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 35.183 vs 1.5/2.5 → ✅
- Win Rate: 0.727 vs 0.5/0.55 → ✅
- IC: 0.749 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.199 vs 1.5/1.0 → ❌
- Tradability: 0.949 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json