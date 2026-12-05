# Target Lab Report: dual_barrier_btc_1h_net_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.842 | 1.5/2.5 | |
| default | Win Rate | 95.48% | 0.50/0.55 | |
| default | IC | 0.0007 | 0.02/0.04 | |
| default | Stability σ | 4.849 | 1.5/1.0 | |
| default | Tradability | 72.15% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.842 vs 1.5/2.5 → ✅
- Win Rate: 0.955 vs 0.5/0.55 → ✅
- IC: 0.001 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 4.849 vs 1.5/1.0 → ❌
- Tradability: 0.721 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json