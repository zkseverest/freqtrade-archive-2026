# Target Lab Report: atr_ratio_btc_1h_atr7_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -8.011 | 1.5/2.5 | |
| default | Win Rate | 44.25% | 0.50/0.55 | |
| default | IC | -0.5484 | 0.02/0.04 | |
| default | Stability σ | 9.810 | 1.5/1.0 | |
| default | Tradability | 1795.42% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -8.011 vs 1.5/2.5 → ❌
- Win Rate: 0.443 vs 0.5/0.55 → ❌
- IC: 0.548 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 9.810 vs 1.5/1.0 → ❌
- Tradability: 17.954 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json