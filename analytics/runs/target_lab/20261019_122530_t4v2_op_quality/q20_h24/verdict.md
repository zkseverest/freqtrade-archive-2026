# Target Lab Report: t4v2_op_quality_q20_h24

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -0.092 | 1.5/2.5 | |
| default | Win Rate | 51.20% | 0.50/0.55 | |
| default | IC | 0.0110 | 0.02/0.04 | |
| default | Stability σ | 2.089 | 1.5/1.0 | |
| default | Tradability | 4167.20% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -0.092 vs 1.5/2.5 → ❌
- Win Rate: 0.512 vs 0.5/0.55 → ⚠️
- IC: 0.011 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 2.089 vs 1.5/1.0 → ❌
- Tradability: 41.672 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json