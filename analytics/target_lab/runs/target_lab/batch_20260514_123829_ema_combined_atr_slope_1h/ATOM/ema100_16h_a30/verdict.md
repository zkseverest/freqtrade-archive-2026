# Target Lab Report: ATOM_ema100_16h_a30

**Pair:** ATOM  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 47.363 | 1.5/2.5 | |
| default | Win Rate | 75.28% | 0.50/0.55 | |
| default | IC | 0.6698 | 0.02/0.04 | |
| default | Stability σ | 8.942 | 1.5/1.0 | |
| default | Tradability | 60.57% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 47.363 vs 1.5/2.5 → ✅
- Win Rate: 0.753 vs 0.5/0.55 → ✅
- IC: 0.670 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.942 vs 1.5/1.0 → ❌
- Tradability: 0.606 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json