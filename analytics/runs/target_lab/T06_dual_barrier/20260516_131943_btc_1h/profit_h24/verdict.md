# Target Lab Report: dual_barrier_btc_1h_profit_h24

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 29.996 | 1.5/2.5 | |
| default | Win Rate | 70.96% | 0.50/0.55 | |
| default | IC | 0.2505 | 0.02/0.04 | |
| default | Stability σ | 7.315 | 1.5/1.0 | |
| default | Tradability | 100.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 29.996 vs 1.5/2.5 → ✅
- Win Rate: 0.710 vs 0.5/0.55 → ✅
- IC: 0.250 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 7.315 vs 1.5/1.0 → ❌
- Tradability: 1.000 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json