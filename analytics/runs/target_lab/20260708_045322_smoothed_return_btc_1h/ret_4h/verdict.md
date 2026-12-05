# Target Lab Report: smoothed_return_btc_1h_ret_4h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260705  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 57.841 | 1.5/2.5 | |
| default | Win Rate | 97.62% | 0.50/0.55 | |
| default | IC | -0.0328 | 0.02/0.04 | |
| default | Stability σ | 1.644 | 1.5/1.0 | |
| default | Tradability | 36.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 57.841 vs 1.5/2.5 → ✅
- Win Rate: 0.976 vs 0.5/0.55 → ✅
- IC: 0.033 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 1.644 vs 1.5/1.0 → ❌
- Tradability: 0.363 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json