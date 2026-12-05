# Target Lab Report: triple_barrier_btc_1h_N24_K1_5

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 38.657 | 1.5/2.5 | |
| default | Win Rate | 70.58% | 0.50/0.55 | |
| default | IC | 0.0118 | 0.02/0.04 | |
| default | Stability σ | 2.263 | 1.5/1.0 | |
| default | Tradability | 3643.54% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 38.657 vs 1.5/2.5 → ✅
- Win Rate: 0.706 vs 0.5/0.55 → ✅
- IC: 0.012 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 2.263 vs 1.5/1.0 → ❌
- Tradability: 36.435 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json