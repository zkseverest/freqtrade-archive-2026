# Target Lab Report: multi_trajectory_btc_1h_h1

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 56.171 | 1.5/2.5 | |
| default | Win Rate | 100.00% | 0.50/0.55 | |
| default | IC | -0.0577 | 0.02/0.04 | |
| default | Stability σ | 9.004 | 1.5/1.0 | |
| default | Tradability | 58.34% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 56.171 vs 1.5/2.5 → ✅
- Win Rate: 1.000 vs 0.5/0.55 → ✅
- IC: 0.058 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.004 vs 1.5/1.0 → ❌
- Tradability: 0.583 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json