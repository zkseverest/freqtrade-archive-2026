# Target Lab Report: funding_rate_forecast_btc_1h_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -1.168 | 1.5/2.5 | |
| default | Win Rate | 50.07% | 0.50/0.55 | |
| default | IC | -0.5881 | 0.02/0.04 | |
| default | Stability σ | 3.644 | 1.5/1.0 | |
| default | Tradability | 0.07% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -1.168 vs 1.5/2.5 → ❌
- Win Rate: 0.501 vs 0.5/0.55 → ⚠️
- IC: 0.588 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.644 vs 1.5/1.0 → ❌
- Tradability: 0.001 vs 0.25/0.4 → ❌

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json