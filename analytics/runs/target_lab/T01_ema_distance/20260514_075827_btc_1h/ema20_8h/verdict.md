# Target Lab Report: ema_distance_btc_1h_ema20_8h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 54.380 | 1.5/2.5 | |
| default | Win Rate | 91.82% | 0.50/0.55 | |
| default | IC | 0.4277 | 0.02/0.04 | |
| default | Stability σ | 7.593 | 1.5/1.0 | |
| default | Tradability | 39.73% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 54.380 vs 1.5/2.5 → ✅
- Win Rate: 0.918 vs 0.5/0.55 → ✅
- IC: 0.428 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.593 vs 1.5/1.0 → ❌
- Tradability: 0.397 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json