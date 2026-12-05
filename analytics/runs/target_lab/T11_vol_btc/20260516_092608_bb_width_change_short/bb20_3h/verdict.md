# Target Lab Report: bb_width_change_short_btc_1h_bb20_3h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -3.399 | 1.5/2.5 | |
| default | Win Rate | 46.39% | 0.50/0.55 | |
| default | IC | -0.1038 | 0.02/0.04 | |
| default | Stability σ | 3.962 | 1.5/1.0 | |
| default | Tradability | 1114.77% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -3.399 vs 1.5/2.5 → ❌
- Win Rate: 0.464 vs 0.5/0.55 → ❌
- IC: 0.104 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.962 vs 1.5/1.0 → ❌
- Tradability: 11.148 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json