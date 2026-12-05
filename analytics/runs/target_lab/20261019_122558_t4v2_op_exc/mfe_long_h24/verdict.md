# Target Lab Report: t4v2_op_exc_mfe_long_h24

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 4.573 | 1.5/2.5 | |
| default | Win Rate | 62.06% | 0.50/0.55 | |
| default | IC | -0.0359 | 0.02/0.04 | |
| default | Stability σ | 3.201 | 1.5/1.0 | |
| default | Tradability | 2987.81% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 4.573 vs 1.5/2.5 → ✅
- Win Rate: 0.621 vs 0.5/0.55 → ✅
- IC: 0.036 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 3.201 vs 1.5/1.0 → ❌
- Tradability: 29.878 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json