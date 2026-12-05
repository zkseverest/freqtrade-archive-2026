# Target Lab Report: t4v2_op_path_rp48

**Pair:** OP/USDT:USDT  
**Timeframe:** 2h  
**Timerange:** 20230101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 1.175 | 1.5/2.5 | |
| default | Win Rate | 52.45% | 0.50/0.55 | |
| default | IC | -0.0215 | 0.02/0.04 | |
| default | Stability σ | 3.722 | 1.5/1.0 | |
| default | Tradability | 551.46% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 1.175 vs 1.5/2.5 → ❌
- Win Rate: 0.524 vs 0.5/0.55 → ⚠️
- IC: 0.022 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 3.722 vs 1.5/1.0 → ❌
- Tradability: 5.515 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json