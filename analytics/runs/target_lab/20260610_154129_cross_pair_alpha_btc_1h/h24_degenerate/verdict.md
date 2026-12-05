# Target Lab Report: cross_pair_alpha_btc_1h_h24_degenerate

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **ARCHIVE**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | nan | 1.5/2.5 | |
| default | Win Rate | nan | 0.50/0.55 | |
| default | IC | nan | 0.02/0.04 | |
| default | Stability σ | nan | 1.5/1.0 | |
| default | Tradability | 0.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: nan vs 1.5/2.5 → ⚠️
- Win Rate: nan vs 0.5/0.55 → ⚠️
- IC: nan vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): nan vs 1.5/1.0 → ⚠️
- Tradability: 0.000 vs 0.25/0.4 → ❌

## Next Steps
- Сохранить идею в архив, текущая гипотеза не подтверждена
- Поискать альтернативные источники сигнала
- Рассмотреть комбинацию с другими индикаторами

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json