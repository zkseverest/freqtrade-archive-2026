# Target Lab Report: realized_vol_ratio_btc_1h_rv12_24h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -6.570 | 1.5/2.5 | |
| default | Win Rate | 44.61% | 0.50/0.55 | |
| default | IC | -0.6135 | 0.02/0.04 | |
| default | Stability σ | 9.084 | 1.5/1.0 | |
| default | Tradability | 1445.16% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -6.570 vs 1.5/2.5 → ❌
- Win Rate: 0.446 vs 0.5/0.55 → ❌
- IC: 0.613 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.084 vs 1.5/1.0 → ❌
- Tradability: 14.452 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json