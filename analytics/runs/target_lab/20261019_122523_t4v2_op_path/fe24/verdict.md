# Target Lab Report: t4v2_op_path_fe24

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 0.614 | 1.5/2.5 | |
| default | Win Rate | 48.48% | 0.50/0.55 | |
| default | IC | -0.0651 | 0.02/0.04 | |
| default | Stability σ | 4.129 | 1.5/1.0 | |
| default | Tradability | 234.47% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 0.614 vs 1.5/2.5 → ❌
- Win Rate: 0.485 vs 0.5/0.55 → ❌
- IC: 0.065 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.129 vs 1.5/1.0 → ❌
- Tradability: 2.345 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json