# Target Lab Report: dual_barrier_btc_1h_net_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 65.927 | 1.5/2.5 | |
| default | Win Rate | 94.78% | 0.50/0.55 | |
| default | IC | 0.0100 | 0.02/0.04 | |
| default | Stability σ | 5.658 | 1.5/1.0 | |
| default | Tradability | 72.75% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 65.927 vs 1.5/2.5 → ✅
- Win Rate: 0.948 vs 0.5/0.55 → ✅
- IC: 0.010 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 5.658 vs 1.5/1.0 → ❌
- Tradability: 0.728 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json