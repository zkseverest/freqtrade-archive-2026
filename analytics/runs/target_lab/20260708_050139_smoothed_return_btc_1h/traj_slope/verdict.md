# Target Lab Report: smoothed_return_btc_1h_traj_slope

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20250101-20260705  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 43.508 | 1.5/2.5 | |
| default | Win Rate | 80.48% | 0.50/0.55 | |
| default | IC | -0.0213 | 0.02/0.04 | |
| default | Stability σ | 2.360 | 1.5/1.0 | |
| default | Tradability | 2.42% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 43.508 vs 1.5/2.5 → ✅
- Win Rate: 0.805 vs 0.5/0.55 → ✅
- IC: 0.021 vs 0.02/0.04 → ⚠️
- Stability σ(Sharpe): 2.360 vs 1.5/1.0 → ❌
- Tradability: 0.024 vs 0.25/0.4 → ❌

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json