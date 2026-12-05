# Target Lab Report: funding_rate_forecast_btc_1h_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -3.647 | 1.5/2.5 | |
| default | Win Rate | 47.28% | 0.50/0.55 | |
| default | IC | -0.4878 | 0.02/0.04 | |
| default | Stability σ | 39.584 | 1.5/1.0 | |
| default | Tradability | 0.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -3.647 vs 1.5/2.5 → ❌
- Win Rate: 0.473 vs 0.5/0.55 → ❌
- IC: 0.488 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 39.584 vs 1.5/1.0 → ❌
- Tradability: 0.001 vs 0.25/0.4 → ❌

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json