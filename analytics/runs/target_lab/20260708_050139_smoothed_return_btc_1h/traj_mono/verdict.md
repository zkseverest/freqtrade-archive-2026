# Target Lab Report: smoothed_return_btc_1h_traj_mono

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260705  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 52.660 | 1.5/2.5 | |
| default | Win Rate | 93.87% | 0.50/0.55 | |
| default | IC | -0.0131 | 0.02/0.04 | |
| default | Stability σ | 1.856 | 1.5/1.0 | |
| default | Tradability | 39.06% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 52.660 vs 1.5/2.5 → ✅
- Win Rate: 0.939 vs 0.5/0.55 → ✅
- IC: 0.013 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 1.856 vs 1.5/1.0 → ❌
- Tradability: 0.391 vs 0.25/0.4 → ⚠️

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json