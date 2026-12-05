# Target Lab Report: ema_distance_btc_1h_ema50_16h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.057 | 1.5/2.5 | |
| default | Win Rate | 90.04% | 0.50/0.55 | |
| default | IC | 0.4977 | 0.02/0.04 | |
| default | Stability σ | 3.203 | 1.5/1.0 | |
| default | Tradability | 47.89% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.057 vs 1.5/2.5 → ✅
- Win Rate: 0.900 vs 0.5/0.55 → ✅
- IC: 0.498 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 3.203 vs 1.5/1.0 → ❌
- Tradability: 0.479 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json