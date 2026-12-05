# Target Lab Report: t4v2_op_exc_mfe_short_h24

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -3.924 | 1.5/2.5 | |
| default | Win Rate | 32.76% | 0.50/0.55 | |
| default | IC | -0.1935 | 0.02/0.04 | |
| default | Stability σ | 3.998 | 1.5/1.0 | |
| default | Tradability | 3245.83% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -3.924 vs 1.5/2.5 → ❌
- Win Rate: 0.328 vs 0.5/0.55 → ❌
- IC: 0.193 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.998 vs 1.5/1.0 → ❌
- Tradability: 32.458 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json