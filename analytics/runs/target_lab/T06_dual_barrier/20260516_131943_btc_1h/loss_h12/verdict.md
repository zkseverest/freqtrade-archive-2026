# Target Lab Report: dual_barrier_btc_1h_loss_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 24.306 | 1.5/2.5 | |
| default | Win Rate | 69.92% | 0.50/0.55 | |
| default | IC | -0.2628 | 0.02/0.04 | |
| default | Stability σ | 7.329 | 1.5/1.0 | |
| default | Tradability | 97.51% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 24.306 vs 1.5/2.5 → ✅
- Win Rate: 0.699 vs 0.5/0.55 → ✅
- IC: 0.263 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.329 vs 1.5/1.0 → ❌
- Tradability: 0.975 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json