# Target Lab Report: triple_barrier_btc_1h_N24_K2

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 51.453 | 1.5/2.5 | |
| default | Win Rate | 77.85% | 0.50/0.55 | |
| default | IC | 0.0183 | 0.02/0.04 | |
| default | Stability σ | 4.857 | 1.5/1.0 | |
| default | Tradability | 3192.10% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 51.453 vs 1.5/2.5 → ✅
- Win Rate: 0.779 vs 0.5/0.55 → ✅
- IC: 0.018 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 4.857 vs 1.5/1.0 → ❌
- Tradability: 31.921 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json