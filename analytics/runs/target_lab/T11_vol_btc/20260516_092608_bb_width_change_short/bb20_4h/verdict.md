# Target Lab Report: bb_width_change_short_btc_1h_bb20_4h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -2.876 | 1.5/2.5 | |
| default | Win Rate | 46.87% | 0.50/0.55 | |
| default | IC | -0.1441 | 0.02/0.04 | |
| default | Stability σ | 4.288 | 1.5/1.0 | |
| default | Tradability | 1185.55% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -2.876 vs 1.5/2.5 → ❌
- Win Rate: 0.469 vs 0.5/0.55 → ❌
- IC: 0.144 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.288 vs 1.5/1.0 → ❌
- Tradability: 11.855 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json