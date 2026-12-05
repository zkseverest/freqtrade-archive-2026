# Target Lab Report: trailing_stop_2rr_ppr_btc_1h_short_k1_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -4.810 | 1.5/2.5 | |
| default | Win Rate | 34.38% | 0.50/0.55 | |
| default | IC | 0.0225 | 0.02/0.04 | |
| default | Stability σ | 1.312 | 1.5/1.0 | |
| default | Tradability | 2405.01% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -4.810 vs 1.5/2.5 → ❌
- Win Rate: 0.344 vs 0.5/0.55 → ❌
- IC: 0.022 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 1.312 vs 1.5/1.0 → ⚠️
- Tradability: 24.050 vs 0.25/0.4 → ✅

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json