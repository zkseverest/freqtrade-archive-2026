# Target Lab Report: abs_return_btc_1h_abs8h_atr14

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -0.128 | 1.5/2.5 | |
| default | Win Rate | 51.98% | 0.50/0.55 | |
| default | IC | -0.1527 | 0.02/0.04 | |
| default | Stability σ | 33.374 | 1.5/1.0 | |
| default | Tradability | 7938.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -0.128 vs 1.5/2.5 → ❌
- Win Rate: 0.520 vs 0.5/0.55 → ⚠️
- IC: 0.153 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 33.374 vs 1.5/1.0 → ❌
- Tradability: 79.388 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json