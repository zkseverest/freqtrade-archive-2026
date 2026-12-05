# Target Lab Report: sign_flip_rate_btc_1h_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -2.589 | 1.5/2.5 | |
| default | Win Rate | 49.25% | 0.50/0.55 | |
| default | IC | 0.0037 | 0.02/0.04 | |
| default | Stability σ | 49.505 | 1.5/1.0 | |
| default | Tradability | 3365.35% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -2.589 vs 1.5/2.5 → ❌
- Win Rate: 0.492 vs 0.5/0.55 → ❌
- IC: 0.004 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 49.505 vs 1.5/1.0 → ❌
- Tradability: 33.654 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json