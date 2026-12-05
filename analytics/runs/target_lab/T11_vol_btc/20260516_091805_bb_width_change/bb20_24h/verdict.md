# Target Lab Report: bb_width_change_btc_1h_bb20_24h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -2.001 | 1.5/2.5 | |
| default | Win Rate | 46.13% | 0.50/0.55 | |
| default | IC | -0.5546 | 0.02/0.04 | |
| default | Stability σ | 9.010 | 1.5/1.0 | |
| default | Tradability | 1414.46% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -2.001 vs 1.5/2.5 → ❌
- Win Rate: 0.461 vs 0.5/0.55 → ❌
- IC: 0.555 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.010 vs 1.5/1.0 → ❌
- Tradability: 14.145 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json