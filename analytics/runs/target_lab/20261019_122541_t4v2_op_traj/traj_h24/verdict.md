# Target Lab Report: t4v2_op_traj_traj_h24

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 8.402 | 1.5/2.5 | |
| default | Win Rate | 87.05% | 0.50/0.55 | |
| default | IC | 0.0432 | 0.02/0.04 | |
| default | Stability σ | 1.181 | 1.5/1.0 | |
| default | Tradability | 1797.67% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 8.402 vs 1.5/2.5 → ✅
- Win Rate: 0.871 vs 0.5/0.55 → ✅
- IC: 0.043 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 1.181 vs 1.5/1.0 → ⚠️
- Tradability: 17.977 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json