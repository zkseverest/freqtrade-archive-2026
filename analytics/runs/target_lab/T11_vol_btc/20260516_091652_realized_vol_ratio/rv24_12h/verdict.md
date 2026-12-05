# Target Lab Report: realized_vol_ratio_btc_1h_rv24_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -7.242 | 1.5/2.5 | |
| default | Win Rate | 43.41% | 0.50/0.55 | |
| default | IC | -0.3826 | 0.02/0.04 | |
| default | Stability σ | 32.640 | 1.5/1.0 | |
| default | Tradability | 2038.55% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -7.242 vs 1.5/2.5 → ❌
- Win Rate: 0.434 vs 0.5/0.55 → ❌
- IC: 0.383 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 32.640 vs 1.5/1.0 → ❌
- Tradability: 20.385 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json