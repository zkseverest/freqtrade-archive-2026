# Target Lab Report: btc_1h_N12_TP2_SL1

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 46.559 | 1.5/2.5 | |
| default | Win Rate | 84.46% | 0.50/0.55 | |
| default | IC | 0.0607 | 0.02/0.04 | |
| default | Stability σ | 18.590 | 1.5/1.0 | |
| default | Tradability | 1130.56% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 46.559 vs 1.5/2.5 → ✅
- Win Rate: 0.845 vs 0.5/0.55 → ✅
- IC: 0.061 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 18.590 vs 1.5/1.0 → ❌
- Tradability: 11.306 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json