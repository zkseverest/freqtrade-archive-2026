# Target Lab Report: t4v2_op_traj_traj_h48

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 10.273 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0271 | 0.02/0.04 | |
| default | Stability σ | 1.582 | 1.5/1.0 | |
| default | Tradability | 2367.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 10.273 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.027 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 1.582 vs 1.5/1.0 → ❌
- Tradability: 23.677 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json