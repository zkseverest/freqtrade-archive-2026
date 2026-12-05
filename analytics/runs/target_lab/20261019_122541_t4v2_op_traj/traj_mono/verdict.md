# Target Lab Report: t4v2_op_traj_traj_mono

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 9.750 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0102 | 0.02/0.04 | |
| default | Stability σ | 1.631 | 1.5/1.0 | |
| default | Tradability | 1856.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 9.750 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.010 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 1.631 vs 1.5/1.0 → ❌
- Tradability: 18.565 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json