# Target Lab Report: trailing_stop_2rr_ppr_btc_1h_short_k1_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -6.180 | 1.5/2.5 | |
| default | Win Rate | 31.27% | 0.50/0.55 | |
| default | IC | 0.0282 | 0.02/0.04 | |
| default | Stability σ | 8.279 | 1.5/1.0 | |
| default | Tradability | 3426.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -6.180 vs 1.5/2.5 → ❌
- Win Rate: 0.313 vs 0.5/0.55 → ❌
- IC: 0.028 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 8.279 vs 1.5/1.0 → ❌
- Tradability: 34.268 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json