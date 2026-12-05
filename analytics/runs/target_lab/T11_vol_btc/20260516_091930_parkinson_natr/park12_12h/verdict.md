# Target Lab Report: parkinson_natr_btc_1h_park12_12h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -4.081 | 1.5/2.5 | |
| default | Win Rate | 46.07% | 0.50/0.55 | |
| default | IC | -0.4281 | 0.02/0.04 | |
| default | Stability σ | 8.686 | 1.5/1.0 | |
| default | Tradability | 2531.81% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -4.081 vs 1.5/2.5 → ❌
- Win Rate: 0.461 vs 0.5/0.55 → ❌
- IC: 0.428 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 8.686 vs 1.5/1.0 → ❌
- Tradability: 25.318 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json