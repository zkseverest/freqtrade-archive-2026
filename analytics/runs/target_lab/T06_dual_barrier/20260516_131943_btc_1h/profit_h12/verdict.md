# Target Lab Report: dual_barrier_btc_1h_profit_h12

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 26.887 | 1.5/2.5 | |
| default | Win Rate | 72.06% | 0.50/0.55 | |
| default | IC | 0.2770 | 0.02/0.04 | |
| default | Stability σ | 23.324 | 1.5/1.0 | |
| default | Tradability | 100.00% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 26.887 vs 1.5/2.5 → ✅
- Win Rate: 0.721 vs 0.5/0.55 → ✅
- IC: 0.277 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 23.324 vs 1.5/1.0 → ❌
- Tradability: 1.000 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json