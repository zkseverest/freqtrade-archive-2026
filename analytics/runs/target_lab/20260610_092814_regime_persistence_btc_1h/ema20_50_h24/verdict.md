# Target Lab Report: regime_persistence_btc_1h_ema20_50_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -2.401 | 1.5/2.5 | |
| default | Win Rate | 49.62% | 0.50/0.55 | |
| default | IC | -0.0091 | 0.02/0.04 | |
| default | Stability σ | 9.141 | 1.5/1.0 | |
| default | Tradability | 3571.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -2.401 vs 1.5/2.5 → ❌
- Win Rate: 0.496 vs 0.5/0.55 → ❌
- IC: 0.009 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 9.141 vs 1.5/1.0 → ❌
- Tradability: 35.713 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json