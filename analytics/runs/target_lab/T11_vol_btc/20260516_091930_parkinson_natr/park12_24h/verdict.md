# Target Lab Report: parkinson_natr_btc_1h_park12_24h

**Pair:** BTC/USDT:USDT  
**Timeframe:** 1h  
**Timerange:** 20240101-20260101  

## Decision: **REWORK**

## Metrics

| Variant | Metric | Value | Threshold | Pass |
|---------|--------|-------|-----------|------|
| default | Oracle Sharpe | -2.633 | 1.5/2.5 | |
| default | Win Rate | 46.58% | 0.50/0.55 | |
| default | IC | -0.5194 | 0.02/0.04 | |
| default | Stability σ | 10.133 | 1.5/1.0 | |
| default | Tradability | 1385.32% | 0.25/0.40 | |

## Reasoning
- Oracle Sharpe: -2.633 vs 1.5/2.5 → ❌
- Win Rate: 0.466 vs 0.5/0.55 → ❌
- IC: 0.519 vs 0.02/0.04 → ✅
- Stability σ(Sharpe): 10.133 vs 1.5/1.0 → ❌
- Tradability: 13.853 vs 0.25/0.4 → ✅

## Next Steps
- Изменить горизонт (±50%)
- Нормализовать таргет на ATR или волатильность
- Рассмотреть переход к классификации (triple-barrier)

## Artifacts
- distribution.png
- oracle_equity.png
- metrics.json