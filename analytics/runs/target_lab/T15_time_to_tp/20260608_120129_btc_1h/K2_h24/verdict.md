# Target Lab Report: time_to_tp_btc_1h_K2_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -8.020 | 1.5/2.5 | |
| default | Win Rate | 46.90% | 0.50/0.55 | |
| default | IC | 0.1409 | 0.02/0.04 | |
| default | Stability σ | 7.648 | 1.5/1.0 | |
| default | Tradability | 71157.96% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -8.020 vs 1.5/2.5 → ❌
- Win Rate: 0.469 vs 0.5/0.55 → ❌
- IC: 0.141 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.648 vs 1.5/1.0 → ❌
- Tradability: 711.580 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json