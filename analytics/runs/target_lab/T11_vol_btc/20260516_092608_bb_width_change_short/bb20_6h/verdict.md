# Target Lab Report: bb_width_change_short_btc_1h_bb20_6h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -3.047 | 1.5/2.5 | |
| default | Win Rate | 46.96% | 0.50/0.55 | |
| default | IC | -0.2181 | 0.02/0.04 | |
| default | Stability σ | 4.756 | 1.5/1.0 | |
| default | Tradability | 1302.44% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -3.047 vs 1.5/2.5 → ❌
- Win Rate: 0.470 vs 0.5/0.55 → ❌
- IC: 0.218 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 4.756 vs 1.5/1.0 → ❌
- Tradability: 13.024 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json