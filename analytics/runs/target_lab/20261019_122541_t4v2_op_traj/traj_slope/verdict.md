# Target Lab Report: t4v2_op_traj_traj_slope

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 8.186 | 1.5/2.5 | |
| default | Win Rate | 90.87% | 0.50/0.55 | |
| default | IC | -0.0220 | 0.02/0.04 | |
| default | Stability σ | 2.094 | 1.5/1.0 | |
| default | Tradability | 49.86% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 8.186 vs 1.5/2.5 → ✅
- Win Rate: 0.909 vs 0.5/0.55 → ✅
- IC: 0.022 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 2.094 vs 1.5/1.0 → ❌
- Tradability: 0.499 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json