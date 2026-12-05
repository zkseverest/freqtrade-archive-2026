# Target Lab Report: fwd_sortino_btc_1h_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 61.318 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0549 | 0.02/0.04 | |
| default | Stability σ | 18.464 | 1.5/1.0 | |
| default | Tradability | 5823.37% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 61.318 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.055 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 18.464 vs 1.5/1.0 → ❌
- Tradability: 58.234 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json