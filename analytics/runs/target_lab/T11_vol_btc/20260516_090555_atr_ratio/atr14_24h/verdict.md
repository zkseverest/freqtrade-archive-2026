# Target Lab Report: atr_ratio_btc_1h_atr14_24h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -9.450 | 1.5/2.5 | |
| default | Win Rate | 42.75% | 0.50/0.55 | |
| default | IC | -0.5091 | 0.02/0.04 | |
| default | Stability σ | 10.270 | 1.5/1.0 | |
| default | Tradability | 934.21% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -9.450 vs 1.5/2.5 → ❌
- Win Rate: 0.428 vs 0.5/0.55 → ❌
- IC: 0.509 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.270 vs 1.5/1.0 → ❌
- Tradability: 9.342 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json