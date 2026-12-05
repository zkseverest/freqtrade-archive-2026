# Target Lab Report: dual_barrier_btc_1h_loss_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 25.166 | 1.5/2.5 | |
| default | Win Rate | 69.57% | 0.50/0.55 | |
| default | IC | -0.2257 | 0.02/0.04 | |
| default | Stability σ | 10.193 | 1.5/1.0 | |
| default | Tradability | 93.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 25.166 vs 1.5/2.5 → ✅
- Win Rate: 0.696 vs 0.5/0.55 → ✅
- IC: 0.226 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.193 vs 1.5/1.0 → ❌
- Tradability: 0.935 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json