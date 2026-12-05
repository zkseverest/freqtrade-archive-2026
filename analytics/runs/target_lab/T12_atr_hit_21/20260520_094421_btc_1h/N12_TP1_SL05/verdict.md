# Target Lab Report: btc_1h_N12_TP1_SL05

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | 28.303 | 1.5/2.5 | |
| default | Win Rate | 69.55% | 0.50/0.55 | |
| default | IC | 0.0130 | 0.02/0.04 | |
| default | Stability σ | 23.137 | 1.5/1.0 | |
| default | Tradability | 3441.95% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: 28.303 vs 1.5/2.5 → ✅
- Win Rate: 0.695 vs 0.5/0.55 → ✅
- IC: 0.013 vs 0.02/0.04 → ❌
- Stability σ(Sharpe): 23.137 vs 1.5/1.0 → ❌
- Tradability: 34.419 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json