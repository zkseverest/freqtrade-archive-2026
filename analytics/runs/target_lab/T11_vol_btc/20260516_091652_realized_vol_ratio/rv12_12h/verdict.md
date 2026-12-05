# Target Lab Report: realized_vol_ratio_btc_1h_rv12_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -6.401 | 1.5/2.5 | |
| default | Win Rate | 44.29% | 0.50/0.55 | |
| default | IC | -0.5335 | 0.02/0.04 | |
| default | Stability σ | 12.244 | 1.5/1.0 | |
| default | Tradability | 2264.48% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -6.401 vs 1.5/2.5 → ❌
- Win Rate: 0.443 vs 0.5/0.55 → ❌
- IC: 0.534 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 12.244 vs 1.5/1.0 → ❌
- Tradability: 22.645 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json