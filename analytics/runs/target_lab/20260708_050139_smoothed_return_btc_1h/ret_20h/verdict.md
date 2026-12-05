# Target Lab Report: smoothed_return_btc_1h_ret_20h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260705  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 63.532 | 1.5/2.5 | |
| default | Win Rate | 96.22% | 0.50/0.55 | |
| default | IC | -0.0064 | 0.02/0.04 | |
| default | Stability σ | 3.049 | 1.5/1.0 | |
| default | Tradability | 31.59% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 63.532 vs 1.5/2.5 → ✅
- Win Rate: 0.962 vs 0.5/0.55 → ✅
- IC: 0.006 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 3.049 vs 1.5/1.0 → ❌
- Tradability: 0.316 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json