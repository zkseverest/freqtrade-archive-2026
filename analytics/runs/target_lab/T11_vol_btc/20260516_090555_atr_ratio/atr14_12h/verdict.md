# Target Lab Report: atr_ratio_btc_1h_atr14_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -9.213 | 1.5/2.5 | |
| default | Win Rate | 43.63% | 0.50/0.55 | |
| default | IC | -0.4460 | 0.02/0.04 | |
| default | Stability σ | 6.260 | 1.5/1.0 | |
| default | Tradability | 1612.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -9.213 vs 1.5/2.5 → ❌
- Win Rate: 0.436 vs 0.5/0.55 → ❌
- IC: 0.446 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 6.260 vs 1.5/1.0 → ❌
- Tradability: 16.123 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json