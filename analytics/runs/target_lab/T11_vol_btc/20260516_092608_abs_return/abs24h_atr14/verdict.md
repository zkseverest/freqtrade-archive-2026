# Target Lab Report: abs_return_btc_1h_abs24h_atr14

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 2.017 | 1.5/2.5 | |
| default | Win Rate | 51.93% | 0.50/0.55 | |
| default | IC | -0.1978 | 0.02/0.04 | |
| default | Stability σ | 10.716 | 1.5/1.0 | |
| default | Tradability | 8040.49% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 2.017 vs 1.5/2.5 → ⚠️
- Win Rate: 0.519 vs 0.5/0.55 → ⚠️
- IC: 0.198 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.716 vs 1.5/1.0 → ❌
- Tradability: 80.405 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json