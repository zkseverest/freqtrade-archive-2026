# Target Lab Report: bb_width_change_btc_1h_bb50_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -1.835 | 1.5/2.5 | |
| default | Win Rate | 48.09% | 0.50/0.55 | |
| default | IC | -0.1172 | 0.02/0.04 | |
| default | Stability σ | 11.747 | 1.5/1.0 | |
| default | Tradability | 657.95% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -1.835 vs 1.5/2.5 → ❌
- Win Rate: 0.481 vs 0.5/0.55 → ❌
- IC: 0.117 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 11.747 vs 1.5/1.0 → ❌
- Tradability: 6.580 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json