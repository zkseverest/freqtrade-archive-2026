# Target Lab Report: sign_flip_rate_btc_1h_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -1.837 | 1.5/2.5 | |
| default | Win Rate | 49.99% | 0.50/0.55 | |
| default | IC | -0.0335 | 0.02/0.04 | |
| default | Stability σ | 8.840 | 1.5/1.0 | |
| default | Tradability | 2300.45% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -1.837 vs 1.5/2.5 → ❌
- Win Rate: 0.500 vs 0.5/0.55 → ❌
- IC: 0.033 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 8.840 vs 1.5/1.0 → ❌
- Tradability: 23.004 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json